"""Build the expanded Blender kit from the standard Copperwild generator."""

import importlib.util
import math
from pathlib import Path
import random
import sys

import bpy
from mathutils import Matrix, Vector


ROOT = Path(__file__).resolve().parent
PREVIEWS = ROOT / "previews"
SPEC = importlib.util.spec_from_file_location("copperwild_base", ROOT.parent / "build_kit.py")
base = importlib.util.module_from_spec(SPEC)
sys.dont_write_bytecode = True
SPEC.loader.exec_module(base)
Blocks = base.Blocks


EXPEDITION = (
    ("Vale", "Ridge scout", "d29774 645052 536174 a4c9ce 485467 5c4b50", (0.91, 1, 1.05)),
    ("Cora", "River pilot", "b56e51 4c3436 336986 f0ad49 394a68 644c45", (1, 1, 0.96)),
    ("Soren", "Bell runner", "754635 352b31 a14c4c e4cfac 53606a 573c3d", (1.02, 1, 1.02)),
    ("Mira", "Cave surveyor", "d59179 4c3447 8b4e69 8dc6bf 514360 583d51", (0.94, 1, 0.96)),
    ("Jun", "Pack fox", "c97952 7e473c 517b68 f0c593 604a50 5b3e43", (0.89, 1, 0.89)),
)
ARTISANS = (
    ("Tavi", "Sun scholar", "986045 523a38 b57945 e9ce9a 733f49 624337", (0.96, 1, 1.04)),
    ("Ada", "Archive diver", "a16853 3b414d 337b7b d9ab5a 36545d 304348", (1.07, 1, 1.00)),
    ("Rumi", "Machinewright", "c5916b 53414c 655466 eba14f 3e3d53 684b41", (0.95, 1, 0.94)),
    ("Fenn", "Orchard keeper", "a5785e a4a395 6a7856 d2b680 5f5747 674b43", (1.13, 1.13, 1.02)),
    ("Luma", "Weather reader", "be826e 393943 965660 a3c4d2 515570 53445a", (0.95, 1, 1.02)),
)
VILLAINS = (
    ("Vesper", "Prism thief", "796c9c 2b263d 45405e ae78bd 3b304c 312b41", (0.96, 1.02, 1.1)),
    ("Cinder Regent", "Ember lord", "66505a 3d303b 69545d d69b50 4d3d4a 3c303a", (1.18, 1.15, 1.06)),
    ("Rime Warden", "Ice sentinel", "9fbed0 566990 4b5c7c 8ab9d7 485679 39465f", (1.1, 1.08, 1.08)),
    ("Mire Broker", "Marsh trickster", "82996d a9bd7a 596a57 b6a662 474e46 383f3d", (1.05, 1.11, 0.94)),
    ("Null", "Clockwork collector", "687a7e 25323c 454f5d b0785d 38434f 313b45", (1.02, 1.04, 1.09)),
)


def mat(name, color, shade=0.20, glow=0, roughness=0.76):
    return base.material(name, color, shade, glow, roughness)


INK = None
IVORY = None
METAL = None


class Character:
    def __init__(self, spec, parent, x, yaw, villain):
        self.name, role, colors, dimensions = spec
        prefix = self.name
        self.skin, self.hair, self.coat, self.accent, self.pants, self.shoes = [
            mat(f"Cast / {prefix} / {label}", color, variation)
            for label, color, variation in zip(
                ("skin", "hair", "jacket", "trim", "trousers", "boots"),
                colors.split(), (.13, .23, .21, .16, .22, .21))]
        self.stretch = tuple(s*base.CAST_SCALE for s in dimensions)
        self.group = base.collection(parent, f"{prefix} - {role}", f"Poseable voxel {'villain' if villain else 'character'} · {role}")
        self.group.asset_data.tags.new("Villain" if villain else "Character")
        self.rig = base.make_rig(self.group, prefix, self.stretch)
        self.rig["Role"] = role
        self.rig["Controls"] = "Pose Mode: Root, Torso, Head, Arm.L/R, Leg.L/R"
        self.rig.location.x = x * base.CAST_SCALE
        self.rig.rotation_euler.z = math.radians(yaw)
        self.group.instance_offset = self.rig.location
        self.body, self.costume, self.prop = (Blocks(self.stretch) for _ in range(3))
        self.prop_name = ""
        self.reach = (-12, -13)

    def shape(self, center, size, material, bone="Torso"):
        self.costume.box(center, size, material, bone)

    def head(self, center, size, material):
        self.shape(center, size, material, "Head")

    def face(self, x, z, w, h, material, depth=0.029, y=-0.536):
        self.head((x, y, z), (w, depth, h), material)

    def uniform(self, *, eyes=None, skin_detail=True, brow=0, mouth=0.13):
        b = self.body
        b.box((0, 0, 2.025), (1.02, .65, 1.075), self.coat, "Torso")
        b.box((0, 0, 1.505), (1.015, .66, .16), self.pants, "Torso")
        b.box((0, 0, 2.555), (.45, .43, .17), self.skin, "Head")
        b.box((0, -.025, 3.085), (1.12, .99, 1.02), self.skin, "Head")
        for sign, side in ((-1, "R"), (1, "L")):
            arm, leg = f"Arm.{side}", f"Leg.{side}"
            b.box((.721*sign, 0, 2.056), (.381, .606, .896), self.coat, arm)
            b.box((.721*sign, 0, 1.70), (.401, .645, .158), self.accent, arm)
            b.box((.721*sign, -.022, 1.489), (.362, .548, .273), self.skin, arm)
            b.box((.254*sign, 0, .865), (.477, .571, 1.17), self.pants, leg)
            b.box((.254*sign, -.095, .214), (.486, .761, .408), self.shoes, leg)
            b.box((.254*sign, -.108, .047), (.504, .801, .092), INK, leg)
            if skin_detail:
                b.box((.57*sign, -.006, 3.02), (.155,.275,.25), self.skin, "Head")
                self.face(.215*sign, 3.16, .208, .122, IVORY, y=-.526)
                self.face(.215*sign + .018, 3.160, .087, .122, INK, y=-.547)
                self.face(.229*sign, 3.294 + brow*sign, .229, .058, self.hair, y=-.526)
            elif eyes:
                self.face(.226*sign, 3.15, .166, .105, eyes, y=-.54)
        if skin_detail:
            self.face(.008, 3.047, .12, .11, self.skin, depth=.100, y=-.557)
        if mouth:
            self.face(.017, 2.938, mouth, .047, INK, y=-.527)

    def hairline(self, bangs, back=True):
        self.head((0,.008,3.56), (1.16,1.044,.223), self.hair)
        if back:
            self.head((0,.447,3.29), (1.12,.244,.69), self.hair)
        for x, z, width in bangs:
            self.head((x,-.455,z), (width,.22,.19), self.hair)

    def collar(self, material, w=.71, z=2.49):
        self.shape((0,0,z), (w,.73,.18), material)

    def belt(self, material, buckle=METAL):
        self.shape((0,0,1.72), (1.033,.696,.153), material)
        self.shape((.08,-.363,1.72), (.216,.055,.193), buckle or METAL)

    def pack(self, material, clasp):
        self.shape((0,.408,2.05), (.69,.327,.77), material)
        self.shape((0,.581,2.20), (.73,.09,.25), clasp)
        for side in (-1,1):
            self.shape((side*.34,0,2.51), (.131,.70,.058), clasp)
            self.shape((side*.34,-.351,2.13), (.13,.065,.75), clasp)

    def held(self, name, side="R"):
        self.prop_name = name
        return ("Arm."+side, -.74 if side=="R" else .74)

    def close(self):
        self.body.make(f"{self.name} | Body", self.group, self.rig)
        self.costume.make(f"{self.name} | Costume", self.group, self.rig)
        if self.prop.faces:
            self.prop.make(f"{self.name} | {self.prop_name}", self.group, self.rig)
        for side, angle in zip(("L","R"),self.reach):
            self.rig.pose.bones[f"Arm.{side}"].rotation_euler.x = math.radians(angle)
            self.rig.pose.bones[f"Arm.{side}"].rotation_euler.z = math.radians(8 if side=="L" else -8)
        self.rig.pose.bones["Head"].rotation_euler.y = math.radians(3)


def vale(c):
    c.uniform(brow=.025)
    fur = mat("Vale / snow fleece","d9d7cf",.19)
    c.head((0,.077,3.58),(1.23,1.10,.27),c.coat)
    c.head((0,.371,3.25),(1.17,.45,.76),c.coat)
    c.face(0,3.455,1.16,.122,fur,y=-.57)
    for sign in (-1,1):
        c.head((sign*.595,-.12,3.287),(.174,.86,.68),c.coat)
        c.face(sign*.578,3.254,.17,.47,fur,y=-.57)
        c.head((sign*.455,.071,3.746),(.24,.46,.18),fur)
    c.collar(fur)
    c.shape((0,-.37,2.116),(.083,.066,.72),fur)
    for dx in (-.23,.23):
        c.shape((dx,-.353,1.958),(.294,.07,.17),c.accent)
    c.pack(c.pants,c.shoes)
    bone,x = c.held("Coiled climbing rope","L")
    for dx, dz, sx, sz in ((0,-.28,.38,.11),(0,.14,.38,.11),(-.17,-.07,.11,.38),(.17,-.07,.11,.38)):
        c.prop.box((x+dx,-.31,1.53+dz),(sx,.144,sz),c.accent,bone)
    c.reach=(-25,-8)


def cora(c):
    c.uniform(mouth=.22)
    c.hairline(((-.42,3.43,.30),(.18,3.47,.41)))
    c.head((0,.01,3.60),(1.20,1.02,.245),c.accent)
    c.head((0,-.07,3.49),(1.32,1.21,.083),c.accent)
    c.head((0,-.498,3.555),(.34,.12,.092),c.shoes)
    c.face(0,3.55,.102,.095,METAL,y=-.573)
    c.collar(c.accent)
    c.shape((-.14,-.374,2.23),(.27,.106,.43),c.accent)
    c.shape((0,-.342,1.785),(.84,.082,.189),c.accent)
    bone,x = c.held("River paddle","L")
    c.prop.box((x,-.27,1.54),(.106,.109,1.56),c.shoes,bone)
    c.prop.box((x,-.27,.86),(.291,.109,.52),c.accent,bone)
    c.prop.box((x,-.27,.586),(.26,.11,.081),IVORY,bone)
    c.reach=(-19,-7)


def soren(c):
    c.uniform(brow=-.012,mouth=.19)
    c.hairline(((-.31,3.47,.36),(.08,3.52,.39),(.39,3.45,.30)))
    c.head((0,.011,3.616),(1.23,1.025,.19),c.coat)
    c.head((0,.022,3.746),(.96,.84,.14),c.coat)
    c.head((.05,-.03,3.875),(.28,.28,.216),c.accent)
    c.face(0,3.566,1.21,.136,c.accent,y=-.526)
    for side in (-1,1):
        c.head((side*.49,.039,3.13),(.20,.32,.46),c.hair)
        c.head((side*.49,.039,2.928),(.20,.33,.10),c.accent)
    c.collar(c.accent)
    c.shape((0,-.355,2.086),(.087,.06,.68),c.accent)
    for side in (-1,1):
        c.shape((side*.305,-.352,2.17),(.178,.056,.28),c.pants)
    bone,x = c.held("Bronze handbell")
    for z,w in ((1.644,.17),(1.523,.249),(1.384,.34),(1.302,.40)):
        c.prop.box((x,-.285,z),(w,w,.107),METAL,bone)
    c.prop.box((x,-.28,1.727),(.093,.121,.221),c.shoes,bone)
    c.reach=(-11,-29)


def mira(c):
    c.uniform(mouth=.106)
    c.hairline(((-.33,3.48,.50),(.07,3.57,.39),(.37,3.49,.30)))
    c.head((.36,.55,3.50),(.42,.46,.40),c.hair)
    c.face(0,3.278,1.139,.124,c.hair,y=-.539)
    for side in (-1,1):
        c.face(side*.253,3.193,.442,.244,c.pants,depth=.088,y=-.564)
    glass=mat("Mira / aurora lenses","75adbd",.17,.22,.28)
    c.face(-.253,3.19,.357,.148,glass,y=-.62)
    c.face(.249,3.193,.35,.151,c.accent,y=-.619)
    c.face(.32,3.218,.08,.069,IVORY,y=-.645)
    c.collar(c.pants)
    c.pack(c.pants,c.accent)
    c.belt(c.hair)
    bone,x=c.held("Survey prism","L")
    c.prop.box((x,-.31,1.537),(.32,.34,.32),c.pants,bone)
    c.prop.box((x,-.484,1.586),(.197,.10,.218),glass,bone)
    for z,w in ((1.745,.25),(1.818,.152)):
        c.prop.box((x,-.32,z),(w,w,.082),c.accent,bone)
    c.reach=(-36,-14)


def jun(c):
    c.uniform(skin_detail=False,mouth=0)
    cream=mat("Jun / pale muzzle","f3d5a7",.15)
    for side in (-1,1):
        c.head((side*.405,.03,3.63),(.286,.39,.37),c.hair)
        c.head((side*.405,.029,3.83),(.183,.28,.12),c.skin)
        c.face(side*.408,3.675,.136,.207,c.accent,y=-.18)
        c.face(side*.33,2.979,.435,.214,cream,y=-.538)
        c.face(side*.225,3.192,.177,.158,INK,y=-.542)
        c.face(side*.253,3.220,.054,.049,IVORY,y=-.562)
    c.face(0,2.998,.36,.246,cream,depth=.24,y=-.586)
    c.face(0,3.057,.162,.104,INK,depth=.065,y=-.73)
    c.face(.036,2.967,.103,.031,INK,y=-.721)
    c.collar(c.accent)
    c.pack(c.pants,c.accent)
    for i in range(6):
        c.shape((-.12-i*.065,.52+i*.142,1.775+i*.032),
                (.33+.038*min(i,5-i),.299,.33),cream if i>3 else c.skin)
    c.reach=(-10,-21)


def tavi(c):
    c.uniform(brow=.020,mouth=.16)
    c.head((0,.007,3.60),(1.21,1.077,.22),c.accent)
    c.head((0,.065,3.754),(.91,.85,.111),c.accent)
    c.head((0,.427,3.262),(1.19,.33,.75),c.accent)
    for sign in (-1,1):
        c.head((sign*.525,-.108,3.283),(.185,.89,.57),c.accent)
    c.face(0,3.457,1.13,.097,c.coat,y=-.566)
    c.face(-.40,3.048,.08,.12,METAL,y=-.541)
    c.collar(c.accent)
    for i in range(6):
        c.shape((-.27+i*.108,-.363,2.427-i*.115),(.163,.07,.174),c.accent)
    c.belt(c.shoes)
    bone,x=c.held("Archive folio")
    c.prop.box((x,-.28,1.473),(.43,.16,.50),c.pants,bone)
    c.prop.box((x+.034,-.375,1.48),(.35,.052,.416),c.accent,bone)
    for i in range(3):
        c.prop.box((x+.028,-.41,1.59-i*.10),(.225-i*.017,.025,.034),c.coat,bone)
    c.reach=(-11,-33)


def ada(c):
    c.uniform(brow=-.018,mouth=.15)
    c.hairline(((-.28,3.44,.42),(.25,3.44,.47)))
    c.head((0,.035,3.598),(1.22,1.07,.29),c.pants)
    c.head((0,.397,3.26),(1.17,.45,.74),c.pants)
    c.face(0,3.53,1.24,.109,c.accent,y=-.575)
    glass=mat("Ada / pale dive glass","8bcacf",.14,.24,.25)
    for side in (-1,1):
        c.head((side*.59,.005,3.175),(.196,.65,.415),c.accent)
        c.face(side*.25,3.19,.42,.245,c.pants,y=-.553)
        c.face(side*.25,3.194,.325,.157,glass,y=-.577)
    c.face(0,2.982,.278,.118,c.pants,y=-.558)
    c.collar(c.accent,.79)
    c.pack(c.pants,c.accent)
    for x in (-.233,.233):
        c.shape((x,.59,2.06),(.29,.31,.79),c.accent)
        c.shape((x,.59,2.43),(.31,.34,.13),c.shoes)
    c.belt(c.pants)
    bone,x=c.held("Dive lantern","L")
    base.lantern(c.prop,(x,-.28,1.246),.31,bone)
    c.reach=(-28,-6)


def rumi(c):
    c.uniform(brow=.027,mouth=.208)
    c.hairline(((-.30,3.46,.47),(.15,3.53,.45),(.45,3.41,.20)))
    for sign in (-1,1):
        c.head((sign*.39,.18,3.703),(.414,.45,.40),c.hair)
        c.head((sign*.407,.178,3.807),(.205,.47,.108),c.accent)
    for x in (-.31,.31):
        c.shape((x,-.352,2.234),(.153,.065,.67),c.accent)
        c.shape((x,-.401,2.065),(.116,.052,.123),METAL)
    c.shape((0,-.36,1.94),(.606,.086,.42),c.coat)
    c.shape((-.088,-.419,1.92),(.313,.031,.188),c.pants)
    c.belt(c.shoes)
    bone,x=c.held("Open-ended spanner","L")
    steel=mat("Rumi / tempered steel","9ab0b6",.18,0,.38)
    c.prop.box((x,-.285,1.388),(.105,.111,.57),steel,bone)
    c.prop.box((x,-.285,1.134),(.274,.119,.12),steel,bone)
    for dx in (-.11,.11):
        c.prop.box((x+dx,-.285,1.061),(.088,.123,.152),steel,bone)
    c.reach=(-18,-12)


def fenn(c):
    c.uniform(brow=-.027,mouth=.12)
    c.hairline(((-.39,3.43,.32),(.41,3.43,.21)))
    c.head((0,.031,3.635),(1.22,1.01,.208),c.shoes)
    c.head((0,.023,3.506),(1.53,1.31,.112),c.accent)
    c.face(0,3.566,.971,.085,c.coat,y=-.509)
    c.face(0,2.846,.71,.235,c.hair,depth=.165,y=-.516)
    for sign in (-1,1):
        c.face(sign*.371,2.969,.238,.29,c.hair,y=-.535)
        c.face(sign*.16,3.001,.24,.081,c.hair,y=-.584)
    c.collar(c.pants)
    c.shape((0,-.365,2.13),(.131,.066,.56),c.accent)
    for x in (-.32,.32):
        c.shape((x,-.372,1.97),(.275,.075,.306),c.accent)
    bone,x=c.held("Orchard produce crate")
    c.prop.box((x,-.377,1.40),(.48,.37,.24),c.shoes,bone)
    for dz in (1.33,1.464):
        c.prop.box((x,-.577,dz),(.49,.07,.086),c.accent,bone)
    red=mat("Fenn / orchard fruit","bc644a",.22)
    for dx,dy in ((-.12,-.1),(.085,.02),(.0,.10)):
        c.prop.box((x+dx,-.375+dy,1.545),(.14,.145,.153),red,bone)
    c.reach=(-12,-32)


def luma(c):
    c.uniform(brow=-.012,mouth=.18)
    c.hairline(((-.43,3.346,.22),(-.20,3.477,.34),(.11,3.55,.36),(.42,3.39,.26)))
    c.head((-.36,.362,3.604),(.44,.48,.31),c.hair)
    for i in range(2):
        c.face(.392,3.471+i*.105,.123,.066,c.accent,y=-.582)
    c.collar(c.accent)
    c.shape((0,.341,2.14),(1.08,.062,.69),c.coat)
    c.shape((.297,-.37,2.216),(.23,.108,.505),c.accent)
    c.shape((.297,-.383,1.936),(.23,.105,.062),IVORY)
    c.belt(c.pants)
    bone,x=c.held("Pocket barometer")
    c.prop.box((x,-.312,1.49),(.334,.24,.337),c.pants,bone)
    c.prop.box((x,-.45,1.491),(.248,.056,.255),METAL,bone)
    c.prop.box((x,-.483,1.491),(.176,.022,.181),c.accent,bone)
    c.prop.box((x+.028,-.499,1.524),(.051,.014,.072),IVORY,bone)
    c.reach=(-11,-31)


def vesper(c):
    star=mat("Vesper / shifting prism","cf9bf0",.12,2.2,.30)
    c.uniform(skin_detail=False,eyes=star,mouth=.09)
    c.head((0,.09,3.63),(1.18,1.12,.28),c.hair)
    c.head((0,.14,3.805),(.923,.97,.118),c.hair)
    c.head((0,.443,3.273),(1.13,.32,.78),c.hair)
    c.face(0,3.19,1.06,.43,c.hair,y=-.516)
    for sign in (-1,1):
        c.head((sign*.574,-.015,3.28),(.187,.966,.745),c.coat)
        c.face(sign*.222,3.18,.216,.069,star,y=-.547)
    c.face(0,3.356,.11,.15,c.accent,y=-.548)
    c.collar(c.accent,.81)
    c.shape((0,.446,1.827),(1.16,.21,1.52),c.pants)
    c.shape((-.45,.384,2.466),(.54,.60,.20),c.accent)
    c.shape((0,-.381,2.407),(.175,.07,.172),star)
    c.belt(c.hair)
    bone,x=c.held("Stolen prism")
    for z,w in ((1.53,.21),(1.622,.295),(1.709,.23),(1.776,.13)):
        c.prop.box((x,-.37,z),(w,.20,.115),star if w < .25 else c.accent,bone)
    c.reach=(-10,-38)


def cinder(c):
    fire=mat("Cinder Regent / ember veins","f68149",.16,1.5)
    c.uniform(skin_detail=False,eyes=fire,mouth=.185)
    c.head((0,.053,3.556),(1.224,1.041,.205),c.hair)
    c.head((0,.053,3.652),(1.26,1.065,.146),c.accent)
    for x,z,h in ((-.49,3.819,.28),(-.24,3.778,.203),(0,3.89,.40),(.24,3.778,.203),(.49,3.819,.28)):
        c.head((x,-.347,z),(.143,.198,h),c.accent)
    for sign in (-1,1):
        c.face(sign*.254,3.278,.285,.105,c.hair,y=-.535)
        c.shape((sign*.735,.03,2.426),(.563,.717,.254),c.hair,"Arm.L" if sign>0 else "Arm.R")
        c.shape((sign*.78,.01,2.568),(.299,.46,.105),c.accent,"Arm.L" if sign>0 else "Arm.R")
    c.shape((0,.451,1.922),(1.176,.20,1.50),c.hair)
    for i in range(5):
        c.shape((-.28+i*.124,-.356,2.244-i*.101),(.133,.064,.117),fire)
    c.belt(c.hair)
    c.reach=(-18,-20)


def rime(c):
    ice=mat("Rime Warden / ice arcs","aeecfa",.16,.92)
    c.uniform(skin_detail=False,eyes=ice,mouth=0)
    c.head((0,.064,3.62),(1.24,1.09,.25),c.coat)
    c.head((0,.394,3.263),(1.217,.42,.80),c.coat)
    for sign in (-1,1):
        c.head((sign*.55,-.097,3.232),(.24,.96,.726),c.coat)
        c.face(sign*.26,3.173,.326,.139,c.pants,y=-.544)
        c.face(sign*.26,3.18,.176,.055,ice,y=-.569)
        for i in range(3):
            c.head((sign*(.49+i*.114),.032,3.717+i*.14),(.146,.48-i*.075,.22),c.accent if i!=2 else ice)
        side="Arm.L" if sign>0 else "Arm.R"
        c.shape((sign*.758,0,2.411),(.585,.73,.287),c.accent,side)
        c.shape((sign*.882,-.05,2.534),(.26,.41,.193),ice,side)
    c.face(0,3.003,.64,.228,c.pants,depth=.148,y=-.559)
    c.face(0,3.008,.31,.041,c.accent,y=-.651)
    c.collar(c.coat,.83)
    c.shape((0,-.376,2.16),(.655,.10,.365),c.pants)
    c.shape((0,-.433,2.182),(.153,.064,.174),ice)
    c.belt(c.pants)
    c.reach=(-17,-12)


def mire(c):
    glow=mat("Mire Broker / chartreuse eyes","c6db79",.11,.56)
    c.uniform(skin_detail=False,mouth=.36)
    c.head((0,.13,3.56),(1.24,1.129,.253),c.coat)
    c.head((0,.43,3.249),(1.19,.32,.656),c.coat)
    for sign in (-1,1):
        c.head((sign*.361,-.325,3.38),(.449,.503,.435),c.hair)
        c.face(sign*.345,3.41,.238,.164,glow,y=-.585)
        c.face(sign*.345,3.41,.075,.169,INK,y=-.608)
        c.head((sign*.571,-.028,3.078),(.195,.632,.428),c.coat)
    c.face(0,2.983,.87,.256,c.skin,depth=.22,y=-.574)
    c.face(0,2.951,.422,.045,INK,y=-.692)
    c.face(-.214,2.974,.068,.077,INK,y=-.690)
    c.collar(c.accent,.81)
    c.shape((0,.38,1.847),(1.084,.154,1.368),c.coat)
    c.shape((-.16,-.364,2.066),(.119,.065,.59),c.accent)
    c.belt(c.pants)
    bone,x=c.held("Bog lockbox","L")
    c.prop.box((x,-.331,1.238),(.527,.32,.453),c.shoes,bone)
    c.prop.box((x,-.504,1.368),(.52,.066,.104),c.accent,bone)
    c.prop.box((x,-.543,1.32),(.144,.065,.148),METAL,bone)
    c.reach=(-19,-17)


def null(c):
    soul=mat("Null / ruby scanner","ee695f",.09,1.70)
    steel=mat("Null / machine steel","9aabbb",.20,0,.45)
    c.uniform(skin_detail=False,mouth=0)
    c.head((0,.039,3.552),(1.22,1.045,.216),c.hair)
    c.head((0,.093,3.678),(1.031,.916,.129),c.hair)
    c.head((0,.422,3.25),(1.18,.338,.71),c.hair)
    c.face(0,3.18,.918,.288,INK,depth=.139,y=-.548)
    c.face(-.172,3.186,.293,.201,c.accent,y=-.631)
    c.face(-.172,3.186,.189,.134,soul,y=-.657)
    for i in range(3):
        c.face(.095+i*.105,3.186,.045,.115,steel,y=-.628)
    for sign in (-1,1):
        c.head((sign*.572,-.002,3.13),(.191,.59,.45),c.coat)
    c.head((.32,.12,3.778),(.134,.134,.302),c.accent)
    c.head((.32,.12,3.951),(.172,.166,.117),soul)
    c.collar(c.pants)
    c.shape((0,-.353,2.117),(.616,.11,.58),c.hair)
    for i in range(4):
        c.shape((0,-.416,1.94+i*.11),(.40,.048,.049),steel if i<3 else c.accent)
    c.shape((.37,.366,2.125),(.39,.15,.69),c.accent)
    c.belt(c.hair)
    c.reach=(-13,-9)


COSTUMES = {
    "Vale": vale, "Cora": cora, "Soren": soren, "Mira": mira, "Jun": jun,
    "Tavi": tavi, "Ada": ada, "Rumi": rumi, "Fenn": fenn, "Luma": luma,
    "Vesper": vesper, "Cinder Regent": cinder, "Rime Warden": rime,
    "Mire Broker": mire, "Null": null,
}


def cast_scene(label, specs, studio_color, world_color, villain=False):
    scene = bpy.data.scenes.new(label)
    bpy.context.window.scene = scene
    base.setup_scene(scene, world_color, .37, 1760, 690)
    subjects = base.collection(scene.collection, "Villain collections" if villain else "Character collections")
    studio = base.collection(scene.collection, "Lineup studio")
    unit = base.CAST_SCALE
    base.stage(studio, studio_color, -.265*unit)
    platforms = Blocks((unit,)*3)
    for spec,x,yaw in zip(specs,(-5.25,-2.65,0,2.65,5.25),(-13,-10,-4,10,12)):
        character = Character(spec, subjects, x, yaw, villain)
        COSTUMES[character.name](character)
        character.close()
        color = spec[2].split()[3 if villain else 2]
        platforms.box((x,0,-.124),(2.21,1.97,.247),mat(f"Studio / {spec[0]} platform",color,0))
        platforms.box((x,0,-.231),(2.29,2.04,.071),mat("Studio / dark platform edge","232335",0))
    platforms.make("Cast platforms",studio)
    scaled = lambda points: tuple(p*unit for p in points)
    base.camera(scene,studio,"CAM | Cast lineup",scaled((.5,-20,7.85)),scaled((0,0,1.91)),ortho=14.45*unit)
    base.light(studio,"Key","AREA",scaled((-6,-8,11)),scaled((0,0,1.8)),(1,.86,.75),2450*unit**2,8*unit)
    base.light(studio,"Fill","AREA",scaled((7,-4,6)),scaled((0,0,1.6)),(.70,.73,1),1100*unit**2,8*unit)
    base.light(studio,"Edge","AREA",scaled((1,6,8)),scaled((0,0,2)),(.84,.76,1),2150*unit**2,8*unit)
    return scene


def snow_pine(blocks, x, y, z, height, leaves, snow, bark, rng):
    blocks.box((x,y,z+height*.40),(.28,.31,height*.80),bark)
    for i in range(5):
        level = z+height*(.32+i*.135)
        width = height*(.72-i*.114)
        blocks.box((x,y,level),(width,width*.86,height*.15),rng.choice(leaves))
        blocks.box((x+.036,y+.03,level+height*.083),(width*.90,width*.779,height*.053),rng.choice(snow))
    blocks.box((x,y,z+height*.986),(.30,.292,height*.10),snow[-1])


def beam(group, name, start, finish, width, material):
    blocks = Blocks()
    delta = Vector(finish)-Vector(start)
    blocks.box((0,0,0),(width,width,delta.length),material)
    obj=blocks.make(name,group)
    obj.location=(Vector(start)+Vector(finish))/2
    obj.rotation_euler=delta.to_track_quat("Z","Y").to_euler()
    return obj


def lift_cabin(asset, name, x, y, z, trim, wood, glass):
    blocks=Blocks()
    blocks.box((x,y,z), (1.54,1.32,.22),wood)
    blocks.box((x,y,z+1.46),(1.75,1.49,.27),trim)
    blocks.box((x,y,z+1.62),(1.46,1.30,.15),trim)
    for side in (-1,1):
        blocks.box((x+side*.708,y,z+.27),(.16,1.27,.44),trim)
        blocks.box((x+side*.72,y,z+.92),(.107,1.24,.66),glass)
        for front in (-1,1):
            blocks.box((x+side*.706,y+front*.591,z+.73),(.15,.16,1.44),wood)
        blocks.box((x,y+side*.614,z+.29),(1.50,.132,.46),trim)
        blocks.box((x,y+side*.631,z+1.195),(1.50,.141,.138),wood)
    blocks.box((x,y,z+2.047),(.31,.28,.84),wood)
    blocks.box((x,y,z+2.47),(.64,.38,.28),trim)
    return blocks.make(name,asset)


def control(asset, name, position, prop, current, lower, upper, description):
    obj=bpy.data.objects.new(name,None)
    asset.objects.link(obj)
    obj.empty_display_type="CUBE"
    obj.empty_display_size=.26
    obj.location=position
    obj[prop]=current
    obj.id_properties_ui(prop).update(min=lower,max=upper,description=description)
    return obj


def driven(obj, path, axis, target, prop, expression):
    driver=obj.driver_add(path,axis).driver
    variable=driver.variables.new()
    variable.name="value"
    variable.type="SINGLE_PROP"
    variable.targets[0].id=target
    variable.targets[0].data_path=f'["{prop}"]'
    driver.expression=expression


def frostbell():
    scene,asset,studio=base.location_scene(
        "14","Frostbell Station","Snowbound mountain railway with a lift cabin and a frozen creek.",
        "c3e5f6",.48,"759ab9",(17,-23,18),(0,.12,2.02),30.4,
        (-5.65,-7.03,2.62),(-1.5,1.85,2.25),31)
    base.light(studio,"Snowfield sun","SUN",(-10,-17,17),(0,0,0),(1,.91,.79),2.4,11)
    base.light(studio,"Ice bounce","AREA",(9,-5,9),(0,0,1),(.62,.86,1),1200,11)
    rng=random.Random(49)
    snow=base.swatch("Frostbell / clean snow","e0e7ea eaf2ed ccdce3 d9e7e9 e3eded",.14)
    packed=base.swatch("Frostbell / packed snow","a8bdcb b9cbd2 b2c6d1 a9b9c5",.18)
    rock=base.swatch("Frostbell / exposed slate","525b72 5c6981 697785 6b7689 555b70",.27)
    shale=base.swatch("Frostbell / blue shale","39485f 455269 4a566a 49506b",.30)
    ice=base.swatch("Frostbell / ice","7bb8cc 8ac5d6 689cb9 78afc7 9dd4de",.20)
    path=base.swatch("Frostbell / plowed trail","a39488 a79e98 b3aba0 9c9798",.24)
    trees=base.swatch("Frostbell / needles","3c6366 4d7070 507c7d 6a8886",.29)
    wood=mat("Frostbell / red cedar","7e5044",.26)
    rail=mat("Frostbell / cable iron","435263",.16,0,.48)
    red=mat("Frostbell / red enamel","b3514d",.22,0,.52)
    brass=mat("Frostbell / aged brass","c39858",.18,0,.40)
    glass=mat("Frostbell / cabin blue glass","9ccfd7",.12,.12,.29)
    terrain, lake, plants=Blocks(),Blocks(),Blocks()
    heights={}
    for x in range(-10,11):
        for y in range(-8,9):
            if abs(x)+abs(y)>16:
                continue
            creek=abs(x-round(1.3*math.sin(y*.45)))<2 and y < 4
            road=-3<=y<=-1 and abs(x)<9
            depot = -8<=x<=-3 and 0<=y<=5
            platform = 4<=x<=7 and 1<=y<=5
            if creek:
                top=-.46
            elif platform:
                top=.64
            elif road or depot:
                top=0
            else:
                top=.28*rng.choice((0,0,1,1,2))
                if y>3:
                    top+=(y-3)*(.40 if abs(x)<4 else .74)
                if abs(x)>7:
                    top+=(abs(x)-7)*.27
            heights[x,y]=top
            base.earth_column(terrain,x,y,top,rng.choice(path if road else packed if creek else snow),
                              ((.50,rng.choice(packed)),(.87,rng.choice(rock)),(7,rng.choice(shale))))
            if creek:
                lake.span(x-.5,x+.5,y-.5,y+.5,-.445,-.245,rng.choice(ice))
                for _ in range(rng.choice((0,1,2))):
                    lake.box((x+rng.uniform(-.31,.31),y+rng.uniform(-.34,.34),-.241),
                             (rng.uniform(.12,.44),.052,.013),rng.choice(snow))
            elif not road and not depot and not platform and rng.random()<.25:
                d=rng.uniform(.14,.41)
                plants.box((x+rng.uniform(-.34,.34),y+rng.uniform(-.34,.34),top+d/2),
                           (d*1.03,d*.97,d),rng.choice(rock))
    for x,y,z,height in ((-5,7,2.95,4.6),(-4,7.1,2.82,3.40),(-2.65,7.42,2.4,3.01),
                         (1.0,7.65,2.31,3.80),(2.35,7.73,2.59,3.10),(5.24,7.2,3.27,4.27)):
        for i in range(6):
            step=height/6
            w=2.10-i*.28
            terrain.box((x+i*.105,y+i*.055,z+(i+.5)*step),(w,w*.82,step+.02),
                        rng.choice(snow if i>=4 else rock))
    terrain.make("Snow-covered cutaway and stepped mountains",asset)
    lake.make("Frozen creek and frost streaks",asset)
    for x,y,h in ((-9,2,4.2),(-9,-4,3.64),(-7,-6,3.26),(8,-4,3.65),(8,2,4.0),
                  (8,5,4.1),(5,-6,2.80),(3,5,3.65),(-2,5,3.48)):
        snow_pine(plants,x,y,heights[x,y],h,trees,snow,wood,rng)
    plants.make("Snow pines and rock outcrops",asset)
    roof=base.swatch("Frostbell / depot roof","4f687d 59758b 628194 537283 6a8896",.23)
    base.cottage(asset,"Lift station chalet",-5.65,2.63,0,4.40,4.0,roof,rng)
    walk=Blocks()
    planks=base.swatch("Frostbell / lift-deck planks","9a745d a38064 af8b71 9e7c65",.21)
    base.boardwalk(walk,(-3.67,-2.04,.115),(3.54,-2.04,.115),1.86,planks,wood,rng,12)
    for i in range(4):
        walk.box((5.38,-.96+.43*i,.008+.157*i),(2.0,.434,.23),planks[i])
    walk.box((5.38,2.03,.72),(3.72,4.10,.17),planks[1])
    for x,y in ((3.67,.16),(7.06,.16),(3.67,3.84),(7.06,3.84)):
        walk.box((x,y,1.19),(.23,.23,1.01),wood)
        base.lantern(walk,(x,y,1.78),.295)
    for x in (3.67,7.06):
        walk.box((x,2.02,1.35),(.136,3.55,.114),wood)
    walk.make("Creek bridge and lift-platform stairs",asset)
    lift=Blocks()
    for x,y,z in ((-5.58,4.31,5.60),(5.39,2.42,6.15)):
        ground=0 if x<0 else .72
        lift.span(x-.23,x+.23,y-.24,y+.24,ground,z,rail)
        lift.box((x,y,ground+.21),(.79,.75,.42),rock[0])
        lift.box((x,y,z-.13),(1.16,.66,.28),red)
        lift.box((x,y,z+.07),(.62,.46,.22),brass)
        lift.box((x+.155,y,z-.78),(.34,.43,.57),red)
    lift.make("Aerial lift towers and pulley blocks",asset)
    for dy in (-.115,.115):
        beam(asset,"Lift cable",(-5.58,4.31+dy,5.70),(5.39,2.42+dy,6.25),.054,rail)
    cabin=lift_cabin(asset,"Suspended passenger car",.15,3.32,3.52,red,rail,glass)
    pivot=Vector((.15,3.32,3.52))
    cabin.data.transform(Matrix.Translation(-pivot))
    cabin.location=pivot
    car=control(asset,"CTRL | Cable car",(-5.58,4.31,5.71),"Travel",.5,0.0,1.0,
                "0 is the station end and 1 is the far platform. Keyframe to move the cabin along the cable.")
    for axis, expression in enumerate(("-4.7 + 9.7 * value","4.16 - 1.68 * value","3.277 + .486 * value")):
        driven(cabin,"location",axis,car,"Travel",expression)
    accents=Blocks()
    for x,y in ((-6.87,.02),(4.03,-1.30),(7.17,3.71)):
        z=heights.get((round(x),round(y)),0)
        accents.box((x,y,z+.66),(.15,.16,1.32),rail)
        accents.box((x+.21,y,z+1.19),(.53,.082,.19),red)
        accents.box((x+.28,y-.059,z+1.187),(.26,.035,.057),snow[0])
    accents.make("Trail markers and station pennants",asset)
    return scene


def archive_column(blocks,x,y,z,height,stone,trim,light,lintel=True):
    blocks.box((x,y,z+.126),(.92,.91,.25),stone[1])
    blocks.box((x,y,z+.325),(.67,.68,.15),stone[2])
    n=round((height-.60)/.449)
    for i in range(n):
        blocks.box((x,y,z+.44+(i+.5)*.449),(.53,.53,.448),stone[i%len(stone)])
    blocks.box((x,y,z+height-.237),(.66,.65,.15),trim)
    blocks.box((x,y,z+height-.086),(.94,.94,.159),stone[0])
    if light:
        blocks.box((x,y-.29,z+height*.62),(.18,.07,.46),light)
    if not lintel:
        blocks.box((x,y,z+height+.103),(.59,.59,.20),trim)


def archive():
    scene,asset,studio=base.location_scene(
        "15","Sunken Archive","An excavated sandstone archive with flooded galleries and a luminous index chamber.",
        "eed4bd",.46,"b99382",(16,-25,17),(0,.5,2.02),30.5,
        (-1.9,-8.45,2.5),(0,3.3,2.55),33)
    base.light(studio,"Desert sunlight","SUN",(-10,-14,15),(0,0,1),(1,.83,.62),2.35,10)
    base.light(studio,"Basin bounce","AREA",(8,-5,8),(0,.5,1),(.66,.90,1),1100,10)
    rng=random.Random(426)
    stone=base.swatch("Archive / sandstone","d0aa77 c49968 d9b483 b68e64 cca073 e0ba87",.26)
    clay=base.swatch("Archive / excavated strata","a8745b 91634e b28263 9d6955",.30)
    lower=base.swatch("Archive / deep cut","644d50 715756 795a57 68514f",.25)
    dust=base.swatch("Archive / dry silt","cc9b73 d3aa7c c49a73 dfb282",.22)
    pools=base.swatch("Archive / flooded jade","54a795 5ab29e 47958a 62b8a4 51a18f",.17)
    ripple=mat("Archive / caustic streaks","a6cfac",.18,0,.38)
    copper=mat("Archive / verdigris","679e89",.27,0,.56)
    amber=mat("Archive / index amber","ffd28a",.10,2.2)
    teal=mat("Archive / index aqua","77d4bd",.14,1.24)
    timber=mat("Archive / fossil wood","694a42",.23)
    terrain,water,small=Blocks(),Blocks(),Blocks()
    height={}
    for x in range(-10,11):
        for y in range(-8,9):
            if abs(x)+abs(y)>16:
                continue
            basin=(2<=abs(x)<=6 and -4<=y<=4) or (abs(x)<=1 and 1<=y<=3)
            safe_route=abs(x)<=1 or y in (4,5)
            if basin:
                top=-.66
            elif safe_route:
                top=0
            else:
                top=.27*rng.choice((0,0,1,1,2))
                if abs(x)>=8 or y>=6:
                    top+=(max(0,abs(x)-7)+max(0,y-5))*.39
            height[x,y]=top
            base.earth_column(terrain,x,y,top,rng.choice(stone if safe_route else dust),
                              ((.58,rng.choice(stone)),(.80,rng.choice(clay)),(8,rng.choice(lower))))
            if basin:
                water.span(x-.5,x+.5,y-.5,y+.5,-.65,-.345,rng.choice(pools))
                for _ in range(rng.choice((0,1,1,2))):
                    water.box((x+rng.uniform(-.31,.31),y+rng.uniform(-.30,.30),-.339),
                              (rng.uniform(.10,.45),.063,.012),ripple)
            elif not safe_route and rng.random()<.35:
                delta=rng.uniform(.12,.29)
                small.box((x+rng.uniform(-.36,.36),y+rng.uniform(-.30,.30),top+delta/2),
                          (delta*1.17,delta,delta),rng.choice(clay))
    terrain.make("Sandstone excavation and stepped terrain",asset)
    water.make("Jade pools and mineral streaks",asset)
    structure=Blocks()
    pathmat=base.swatch("Archive / paved causeway","bc925e d1ad76 bda274 c6a27a",.22)
    for y in range(-7,6):
        for x in (-1,0,1):
            z=height[x,y]
            if z<0:
                structure.box((x,y,-.10),(.996,1.002,.79),stone[1])
            structure.box((x,y,.348 if z<0 else .118),(.961,.967,.15 if z<0 else .20),rng.choice(pathmat))
    for y,z in ((2.33,.447),(2.70,.564),(3.07,.681),(3.44,.798),(3.81,.915),(4.18,1.012)):
        structure.box((0,y,z),(2.43,.35,.20),pathmat[0])
    for x in (-6.77,6.77):
        for y in (-3.75,.52,4.08):
            structure.box((x,y,.47),(1.12,1.09,.33),stone[0])
            tall=3.45 if y>0 else 2.28
            archive_column(structure,x,y,.61,tall,stone,copper,teal,False)
        structure.box((x,2.38,4.04),(.83,4.68,.22),copper)
    structure.make("Raised causeway and half-buried column galleries",asset)
    temple=Blocks()
    temple.box((0,5.72,.48),(9.12,2.96,.94),stone[1])
    temple.box((0,5.72,1.00),(8.72,2.96,.23),stone[2])
    for x in (-3.72,-1.96,1.96,3.72):
        archive_column(temple,x,4.41,1.11,3.27,stone,copper,amber)
        archive_column(temple,x,6.34,1.11,3.27,stone,copper,None)
    for h,w,d,m in ((4.45,8.7,3.23,copper),(4.71,8.29,3.01,stone[2]),(4.97,7.84,2.73,stone[1]),
                    (5.23,6.72,2.45,stone[0]),(5.47,4.89,2.16,copper)):
        temple.box((0,5.49,h),(w,d,.267),m)
    for sign in (-1,1):
        temple.box((sign*4.11,5.60,2.66),(.48,2.95,2.88),stone[1])
        temple.box((sign*2.92,6.89,2.58),(2.46,.39,2.96),stone[4])
    temple.box((0,6.89,2.58),(3.78,.44,2.97),timber)
    temple.box((0,5.86,2.65),(1.44,.86,.825),timber)
    temple.box((0,5.76,3.15),(1.37,.80,.193),copper)
    for x,z,w in ((0,3.53,.45),(.0,3.78,.62),(.0,4.01,.42)):
        temple.box((x,5.77,z),(w,.52,.26),teal)
    temple.box((0,4.04,4.79),(.97,.16,.63),copper)
    for i in range(3):
        temple.box((-.21+i*.21,3.946,4.79),(.104,.022,.271 if i==1 else .135),amber)
    temple.make("Index hall and layered copper cornice",asset)
    for x,y in ((-7.9,-5),(8.1,-5),(7.1,4.1),(-7.0,3.02),(-7.9,2.8)):
        z=height.get((round(x),round(y)),0)
        for i in range(3):
            h=.5+i*.23
            gx=x+i*.22
            small.box((gx,y,z+h*.46),(.12,.15,h),copper)
            small.box((gx+.13,y,z+.21),(.26,.15,.10),copper)
    for x,y in ((-1.63,-4.85),(1.63,-4.85),(-1.72,2.81),(1.72,2.81)):
        small.box((x,y,.62),(.29,.292,1.22),stone[0])
        base.lantern(small,(x,y,1.31),.31)
    small.make("Excavation rubble, reeds and guide lamps",asset)
    return scene


def waterworks(scene):
    asset=scene.collection.children["Copperbank Village"]
    oak=mat("Waterworks / dark oak","6b4c3c",.25)
    slat=mat("Waterworks / golden oak","9b6a4c",.25)
    belt=mat("Waterworks / copper bands","ae7654",.19)
    wood=Blocks()
    pivot=Vector((2.41,.55,.76))
    for x in (-.18,.18):
        for dy,dz,width,height in ((0,-.81,1.02,.14),(0,.81,1.02,.14),
                                    (-.80,0,.14,1.06),(.80,0,.14,1.06),
                                    (-.60,-.605,.29,.29),(.60,-.605,.29,.29),
                                    (-.60,.605,.29,.29),(.60,.605,.29,.29)):
            wood.box((x,dy,dz),(.145,width,height),oak)
        wood.box((x,0,0),(.146,1.63,.13),slat)
        wood.box((x,0,0),(.145,.13,1.62),slat)
    for y,z in ((0,-.82),(0,.82),(-.82,0),(.82,0),(-.60,-.61),(.60,-.61),(-.60,.61),(.60,.61)):
        wood.box((0,y,z),(.39,.194,.191),slat)
    wood.box((0,0,0),(.57,.31,.31),belt)
    wheel=wood.make("Turning river mill wheel",asset)
    wheel.location=pivot
    axle=Blocks()
    axle.box((2.87,.55,.76),(.93,.20,.218),oak)
    for y in (.28,.81):
        axle.box((3.27,y,.42),(.25,.24,.84),oak)
    axle.box((3.27,.55,.78),(.36,.84,.199),oak)
    axle.box((3.23,.55,.177),(.67,1.05,.33),slat)
    axle.box((3.63,.94,.31),(.34,.34,.59),oak)
    axle.box((3.63,.94,.591),(.407,.395,.109),belt)
    axle.make("Mill-wheel axle, platform and water barrel",asset)
    ctrl=control(asset,"CTRL | Mill wheel",(3.55,.56,1.24),"Rotation",0.0,-3600,3600,
                 "Wheel rotation in degrees. Animate this property for running water.")
    driven(wheel,"rotation_euler",0,ctrl,"Rotation","value * 0.017453292519943295")


def cavern_dressing(scene):
    asset=scene.collection.children["Glassroot Cavern"]
    rng=random.Random(213)
    woods=base.swatch("Cavern / cache boards","987758 876449 775a49 916e55",.26)
    support=mat("Cavern / cache braces","594a43",.26)
    metal=mat("Cavern / mine fittings","8f929c",.18,0,.48)
    dock=Blocks()
    base.boardwalk(dock,(-5.48,3.02,-.02),(-3.46,3.02,-.02),1.54,woods,support,rng)
    dock.box((-5.30,3.0,.053),(1.15,1.69,.30),woods[1])
    for x,y in ((-5.63,2.62),(-5.28,3.34)):
        dock.box((x,y,.34),(.48,.48,.39),woods[2])
        for dy in (-.18,.18):
            dock.box((x,y+dy,.538),(.49,.062,.052),woods[0])
    dock.box((-4.70,3.57,.53),(.18,.18,1.12),support)
    dock.box((-4.70,3.57,1.10),(.47,.45,.19),metal)
    base.lantern(dock,(-4.7,3.57,1.36),.32)
    dock.make("Prospector's side dock and specimen crates",asset)


def ridge_dressing(scene):
    asset=scene.collection.children["Cinderwatch Ridge"]
    stand=Blocks()
    dark=mat("Ridge / waystation basalt","5d4f59",.23)
    copper=mat("Ridge / waystation bronze","986d57",.19)
    red=mat("Ridge / warm felt","93514e",.19)
    for x in (-5.82,-3.77):
        stand.box((x,-1.00,.091),(.48,.43,.182),dark)
        stand.box((x,-1.00,1.01),(.162,.16,1.82),copper)
        base.lantern(stand,(x,-1.00,1.94),.25)
    stand.box((-4.79,-1.00,1.65),(2.18,.123,.112),copper)
    for i in range(3):
        stand.box((-4.8,-1.052,1.485-i*.15),(.84-i*.15,.055,.157),red)
    stand.box((-5.03,-.99,.31),(.87,.44,.62),dark)
    stand.box((-5.03,-.99,.625),(.93,.48,.109),copper)
    stand.make("Watchtower checkpoint and draped waymark",asset)


STAGING = {
    "Copperbank Village": ((-3.7,-1.92,.185),(3.85,-1.92,0)),
    "Glassroot Cavern": ((.6,-6.49,.23),(.6,4.6,.44)),
    "Cinderwatch Ridge": ((-3.5,-2.08,.27),(5.05,-1.0,0)),
    "Frostbell Station": ((-3.6,-2.04,.20),(5.39,1.22,.805)),
    "Sunken Archive": ((0,-4.4,.22),(0,4.91,1.119)),
}

PORTRAITS = {
    "Glassroot Cavern": ((.68,-9.10,2.16),(.6,3.85,1.33),42),
    "Cinderwatch Ridge": ((-5.9,-6.8,2.35),(2.04,3.1,3.54),42),
    "Frostbell Station": ((-5.65,-7.03,2.62),(-2.2,.75,2.13),37),
    "Sunken Archive": ((-1.02,-8.45,2.50),(.16,3.6,2.55),42),
}


def locations():
    sets=(base.village(),base.cavern(),base.ridge(),frostbell(),archive())
    for number,scene in zip(range(11,16),sets):
        title=scene.name.split(" ",1)[1]
        scene.name=f"{number} {title}"
        scene.render.filepath=f"//previews/{number}-{title.lower().replace(' ','-')}.png"
        asset=scene.collection.children[title]
        staging=base.collection(asset,"Actor marks")
        for name,pos in zip(("Entry","Destination"),STAGING[title]):
            mark=bpy.data.objects.new(f"MARK | {title} | {name}",None)
            staging.objects.link(mark)
            mark.location=pos
            mark.empty_display_type="ARROWS"
            mark.empty_display_size=.43
            mark.hide_render=True
        studio=scene.collection.children[f"{title} | Cameras and lights"]
        story=next(obj for obj in studio.objects if obj.type=="CAMERA" and obj.name.endswith("story"))
        cam=story.copy()
        cam.data=story.data.copy()
        cam.data.sensor_fit="HORIZONTAL"
        if title in PORTRAITS:
            position,target,lens=PORTRAITS[title]
            cam.location=position
            base.aim(cam,target)
            cam.data.lens=lens
        else:
            cam.data.lens=46
        cam.name=f"CAM | {title} portrait"
        studio.objects.link(cam)
    waterworks(sets[0])
    cavern_dressing(sets[1])
    ridge_dressing(sets[2])
    return sets


def motion_bank(rig):
    bones=rig.pose.bones
    starting_pose={bone.name: tuple(bone.rotation_euler) for bone in bones}
    starting_root=tuple(bones["Root"].location)
    strips=(
        ("Idle",73,0.0,.026,.0,"A three-second breathing loop with gentle head and arm motion."),
        ("Walk",29,.42,.039,.047,"An in-place walking loop. Animate the Armature object's position to move across a scene."),
        ("Run",17,.77,.078,.15,"An in-place sprint loop. Animate the Armature object's position for travel."),
        ("Jump",25,.0,.61,-.20,"A one-second anticipation, lift and landing. Keep the Armature object at the takeoff position."),
    )
    rig.animation_data_create()
    for label,length,amplitude,bob,lean,details in strips:
        action=bpy.data.actions.new(f"Copperwild · {label}")
        slot=action.slots.new("OBJECT","Copperwild Rig")
        rig.animation_data.action=action
        rig.animation_data.action_slot=slot
        for frame in range(1,length+1):
            u=(frame-1)/(length-1)
            phase=math.tau*u
            gait=amplitude*math.sin(phase)
            vertical=bob*(1-math.cos(2*phase))*.5
            jump=0
            if label=="Jump":
                t=max(0,min(1,(u-.18)/.60))
                jump=4*t*(1-t)
                vertical=bob*jump - .088*math.sin(math.pi*min(1,u/.18)) - .067*math.sin(math.pi*max(0,(u-.78)/.22))
            if label=="Idle":
                vertical=bob*(1-math.cos(phase))*.5
            bones["Root"].location=(0,vertical,0)
            bones["Root"].keyframe_insert("location",frame=frame,group="Root")
            pose={"Torso":(lean if label!="Jump" else .14*(1-jump),gait*.15,0),
                  "Head":(-lean*.72+jump*.07, .10*math.sin(phase) if label=="Idle" else gait*.09,0),
                  "Arm.L":(-gait*.91-.77*jump,0,.12+.25*jump),
                  "Arm.R":(gait*.91-.68*jump,0,-.12-.25*jump),
                  "Leg.L":(gait+.34*jump,0,.014),
                  "Leg.R":(-gait-.47*jump,0,-.014)}
            for name,angles in pose.items():
                bones[name].rotation_euler=angles
                bones[name].keyframe_insert("rotation_euler",frame=frame,group=name)
        action.asset_mark()
        action.asset_data.description=details
        action.asset_data.tags.new("Motion")
        action.use_fake_user=True
    rig.animation_data_clear()
    for name,angles in starting_pose.items():
        bones[name].rotation_euler=angles
    bones["Root"].location=starting_root


def select_preview_device():
    prefs=bpy.context.preferences.addons["cycles"].preferences
    for backend in ("OPTIX","CUDA"):
        try:
            prefs.compute_device_type=backend
            prefs.refresh_devices()
        except (RuntimeError,TypeError):
            continue
        supported=[device for device in prefs.devices if device.type==backend]
        if supported:
            for device in prefs.devices:
                device.use=device in supported
            return "GPU"
    return "CPU"


def bake():
    global INK, IVORY, METAL
    bpy.ops.wm.read_factory_settings(use_empty=True)
    INK=mat("Cast / soot ink","282635",.08)
    IVORY=mat("Cast / clean highlights","eee9d7",.03)
    METAL=mat("Cast / forged brass","bc8b52",.18,0,.46)
    founders=base.cast_scene()
    founders.name="00 Cast - Founders"
    expedition=cast_scene("01 Cast - Expedition",EXPEDITION,"253949","c0d8e9")
    artisans=cast_scene("02 Cast - Artisans",ARTISANS,"3d343d","f1dbd1")
    villains=cast_scene("03 Villains",VILLAINS,"302638","b0afd5",villain=True)
    sets=locations()
    bpy.context.window.scene=founders
    rig=bpy.data.objects["Nori | Rig"]
    motion_bank(rig)
    base.configure_viewport(rig)
    if "--thumbnail-dir" in sys.argv:
        path=Path(sys.argv[sys.argv.index("--thumbnail-dir")+1])
        for group in bpy.data.collections:
            if group.asset_data:
                thumb=path/f"{group.name.split(' - ',1)[0]}.png"
                with bpy.context.temp_override(id=group):
                    bpy.ops.ed.lib_id_load_custom_preview(filepath=str(thumb))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/"Copperwild - Expanded Kit.blend"),compress=True)
    if "--render" in sys.argv:
        PREVIEWS.mkdir(exist_ok=True)
        device=select_preview_device()
        for scene in (founders,expedition,artisans,villains,*sets):
            name=scene.name.lower().replace(" - ","-").replace(" ","-")
            scene.render.filepath=str(PREVIEWS/f"{name}.png")
            scene.cycles.device=device
            scene.cycles.samples=40
            bpy.context.window.scene=scene
            bpy.ops.render.render(write_still=True)


if __name__=="__main__":
    bake()
