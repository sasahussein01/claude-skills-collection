"""Original monster villains for the Copperwild Blender kit."""

import importlib.util
import math
from pathlib import Path
import random
import sys

import bpy
from mathutils import Vector


ROSTER = (
    ("Ironmaw", "Furnace golem", "e18043", -7.23, -13, .70, 1.51, 4.13),
    ("Bogjaw", "Marsh behemoth", "9ba456", -3.62, -24, 2.20, 1.00, 4.22),
    ("Hollow Antler", "Cursed treant", "c69a70", 0, 12, -.74, 1.99, 4.72),
    ("Shardback", "Crystal crawler", "a694db", 3.64, -19, 2.03, 1.22, 4.55),
    ("Rift Wraith", "Void specter", "86b8d7", 7.28, 12, -.84, 1.56, 4.14),
)


class Creature:
    def __init__(self, api, parent, spec, description):
        self.api = api
        self.name, role, self.accent, self.x, self.yaw, *_ = spec
        self.collection = api.collection(parent, f"{self.name} - {role}", description)
        for tag in ("Villain", "Monster"):
            self.collection.asset_data.tags.new(tag)
        self.parts = {}
        self.bones = []
        self.rng = random.Random(self.name)
        self.joint("Root", (0, 0, .04), (0, 0, .42), None)

    def material(self, label, color, texture=.24, emit=0, rough=.78):
        return self.api.material(f"{self.name} / {label}", color, texture, emit, rough)

    def palette(self, label, colors, texture=.32):
        return [self.material(f"{label} {i+1}", c, texture) for i,c in enumerate(colors.split())]

    def joint(self, name, start, end, parent="Root"):
        self.bones.append((name, start, end, parent))

    def box(self, part, center, size, material, bone):
        if part not in self.parts:
            self.parts[part] = self.api.Blocks()
        self.parts[part].box(center, size, material, bone)

    def stepped(self, part, start, end, count, sizes, stages, bone):
        start,end=Vector(start),Vector(end)
        for i in range(count):
            u=i/max(1,count-1)
            pos=start.lerp(end,u)
            size=Vector(sizes[0]).lerp(Vector(sizes[1]),u)
            self.box(part,pos,size,stages[i%len(stages)],bone)

    def finish(self, rest_pose, pulse):
        name=f"{self.name} | Rig"
        armature=bpy.data.armatures.new(f"{self.name} skeleton")
        rig=bpy.data.objects.new(name,armature)
        self.collection.objects.link(rig)
        bpy.context.view_layer.objects.active=rig
        rig.select_set(True)
        bpy.ops.object.mode_set(mode="EDIT")
        for bone_name,start,end,parent in self.bones:
            bone=armature.edit_bones.new(bone_name)
            bone.head, bone.tail = start,end
            if parent:
                bone.parent=armature.edit_bones[parent]
        bpy.ops.object.mode_set(mode="OBJECT")
        rig.select_set(False)
        armature.display_type="STICK"
        rig.show_in_front=True
        rig.location.x=self.x
        rig.rotation_euler.z=math.radians(self.yaw)
        rig["Rig controls"]=", ".join(bone.name for bone in rig.pose.bones)
        self.collection.instance_offset=(self.x,0,0)
        for part,blocks in self.parts.items():
            blocks.make(f"{self.name} | {part}",self.collection,rig)
        for bone in rig.pose.bones:
            bone.rotation_mode="XYZ"
            bone.rotation_euler=rest_pose.get(bone.name,(0,0,0))
        self.idle(rig,pulse)
        return rig

    def idle(self, rig, pulse):
        action=bpy.data.actions.new(f"{self.name} · Idle")
        slot=action.slots.new("OBJECT",f"{self.name} Rig")
        data=rig.animation_data_create()
        data.action, data.action_slot=action,slot
        rest={bone.name:Vector(bone.rotation_euler) for bone in rig.pose.bones}
        for frame in range(1,62,3):
            phase=math.tau*(frame-1)/60
            lift=.5-.5*math.cos(phase)
            for name,delta in pulse.items():
                bone=rig.pose.bones[name]
                bone.rotation_euler=rest[name]+Vector(delta)*lift
                bone.keyframe_insert("rotation_euler",frame=frame,group=name)
            if self.name=="Rift Wraith":
                root=rig.pose.bones["Root"]
                root.location=(0,.12*lift,0)
                root.keyframe_insert("location",frame=frame,group="Root")
        action.asset_mark()
        action.asset_data.description=f"Loopable 2.5-second creature idle for the {self.name} armature at 24 fps."
        action.asset_data.tags.new("Monster motion")
        action.use_fake_user=True
        rig.animation_data_clear()
        for bone in rig.pose.bones:
            bone.rotation_euler=rest[bone.name]
        rig.pose.bones["Root"].location=(0,0,0)


def ironmaw(c):
    slates=c.palette("charred basalt","414753 505560 5f5f67 383744 69636a")
    braces=c.palette("black iron","342d38 443643 51414a")
    heat=c.material("smoldering seams","e75f38",.28,1.35)
    heart=c.material("furnace core","ffb04f",.17,3.5)
    ash=c.material("orange crust","976047",.38)
    c.joint("Torso",(0,.08,1.20),(0,.05,2.45))
    c.joint("Head",(0,-.32,2.26),(0,-.61,2.88),"Torso")
    for part,center,size,material,bone in (
        ("Basalt frame",(0,.10,1.24),(1.38,.92,.51),slates[1],"Torso"),
        ("Basalt frame",(0,.10,1.94),(1.56,1.03,1.05),slates[0],"Torso"),
        ("Basalt frame",(0,.27,2.42),(1.66,.91,.52),slates[1],"Torso"),
        ("Basalt frame",(0,.36,2.76),(1.33,.77,.28),slates[3],"Torso"),
        ("Furnace chest",(0,-.469,1.87),(1.12,.20,.72),braces[0],"Torso"),
        ("Furnace chest",(0,-.584,1.866),(.88,.053,.477),heat,"Torso"),
        ("Furnace chest",(0,-.620,1.887),(.57,.034,.294),heart,"Torso"),
        ("Cinder mask",(0,-.44,2.452),(1.05,.80,.66),slates[2],"Head"),
        ("Cinder mask",(0,-.59,2.76),(1.14,.64,.21),slates[3],"Head"),
        ("Cinder mask",(0,-.78,2.35),(.76,.32,.20),slates[3],"Head"),
        ("Cinder mask",(0,-.928,2.397),(.65,.043,.094),braces[0],"Head"),
    ):
        c.box(part,center,size,material,bone)
    for i in range(7):
        c.box("Furnace chest",(-.40+i*.134,-.643,1.899),(.056,.072,.57),braces[i%3],"Torso")
    for dx in (-.31,.31):
        c.box("Cinder mask",(dx,-.879,2.516),(.324,.072,.118),heat,"Head")
        c.box("Cinder mask",(dx,-.921,2.516),(.218,.036,.067),heart,"Head")
        c.box("Cinder mask",(dx,-.887,2.606),(.43,.15,.114),braces[1],"Head")
    for sign,side in ((-1,"R"),(1,"L")):
        arm,hand,leg=f"Arm.{side}",f"Forearm.{side}",f"Leg.{side}"
        c.joint(arm,(sign*.80,.11,2.32),(sign*1.10,.03,1.57),"Torso")
        c.joint(hand,(sign*1.10,.03,1.57),(sign*1.190,-.15,.69),arm)
        c.joint(leg,(sign*.46,.10,1.21),(sign*.48,.10,.16))
        c.box("Basalt frame",(sign*.45,.08,.74),(.64,.76,.87),slates[0],leg)
        c.box("Basalt frame",(sign*.46,-.117,.265),(.73,1.02,.53),slates[1],leg)
        c.box("Basalt frame",(sign*.469,-.134,.087),(.753,1.06,.17),braces[0],leg)
        c.box("Basalt frame",(sign*.96,.11,2.182),(.65,.78,.79),slates[3],arm)
        c.box("Basalt frame",(sign*1.04,.10,2.509),(.80,.93,.34),slates[1],arm)
        c.box("Basalt frame",(sign*1.087,.12,2.733),(.61,.69,.15),slates[2],arm)
        c.box("Basalt frame",(sign*1.116,.01,1.567),(.57,.57,.19),heat,arm)
        c.box("Basalt frame",(sign*1.18,-.06,1.179),(.68,.77,.71),slates[0],hand)
        c.box("Basalt frame",(sign*1.21,-.171,.751),(.83,.89,.48),slates[3],hand)
        c.box("Basalt frame",(sign*1.22,-.16,1.437),(.72,.80,.19),slates[2],hand)
        for i in range(3):
            x=sign*(.948+i*.239)
            c.box("Furnace chest",(x,-.628,.771),(.194,.124,.198),ash,hand)
            c.box("Furnace chest",(x,-.702,.684),(.144,.034,.075),heat,hand)
        for i in range(6):
            x=sign*c.rng.uniform(.91,1.23)
            z=c.rng.uniform(2.61,2.85)
            c.box("Basalt frame",(x,c.rng.uniform(-.13,.34),z),(.16,.20,.18),c.rng.choice(slates),arm)
        for i in range(3):
            c.box("Furnace chest",(sign*(.662-.04*i),-.436,2.10-i*.141),(.106,.042,.132),ash,"Torso")
    c.finish({"Arm.L":(-.16,.05,-.05),"Arm.R":(-.34,-.09,.01),"Forearm.R":(-.21,0,0),
              "Head":(.10,-.09,0)},
             {"Torso":(.04,.04,0),"Head":(-.13,.13,0),"Forearm.R":(-.13,0,0),"Arm.L":(.06,0,0)})


def bogjaw(c):
    scales=c.palette("mire scales","485a4f 566653 3a4f49 64785c 354841")
    moss=c.palette("water weeds","7d844f 8a8e53 687846 9ba565")
    belly=c.material("jaw plate","7b6b54",.29)
    teeth=c.material("silt-stained tusks","c8b991",.17)
    eye=c.material("amber iris","edaa42",.10,1.66)
    black=c.material("dark pupil","25272b",.07)
    palate=c.material("dark palate","615053",.18)
    c.joint("Body",(0,.12,.67),(0,-.42,1.01))
    c.joint("Head",(0,-.51,1.00),(0,-1.54,.85),"Body")
    c.joint("Jaw",(0,-.72,.77),(0,-1.58,.62),"Head")
    c.joint("Tail.1",(0,.76,.85),(.18,1.40,.54),"Body")
    c.joint("Tail.2",(.18,1.40,.54),(.64,1.98,.44),"Tail.1")
    for part,center,size,material,bone in (
        ("Scales",(0,.109,.844),(1.31,1.81,1.02),scales[0],"Body"),
        ("Scales",(0,.155,1.304),(1.13,1.56,.39),scales[1],"Body"),
        ("Scales",(0,.109,.443),(1.03,1.28,.32),belly,"Body"),
        ("Skull",(0,-.645,1.012),(1.27,.67,.79),scales[2],"Head"),
        ("Skull",(0,-1.055,.973),(1.142,.85,.43),scales[0],"Head"),
        ("Skull",(0,-1.477,.885),(.94,.34,.273),scales[1],"Head"),
        ("Skull",(0,-.723,.693),(.90,.195,.33),black,"Head"),
        ("Jaw and teeth",(0,-1.125,.548),(1.08,.91,.206),belly,"Jaw"),
        ("Jaw and teeth",(0,-1.574,.598),(.941,.38,.19),scales[2],"Jaw"),
        ("Jaw and teeth",(0,-1.366,.674),(.621,.64,.078),palate,"Jaw"),
    ):
        c.box(part,center,size,material,bone)
    for sign, side in ((-1,"R"),(1,"L")):
        side_x=sign*.497
        c.box("Skull",(side_x,-.848,1.328),(.40,.48,.354),scales[3],"Head")
        c.box("Skull",(side_x,-1.090,1.320),(.288,.095,.204),black,"Head")
        c.box("Skull",(side_x,-1.147,1.32),(.209,.036,.126),eye,"Head")
        c.box("Skull",(side_x+sign*.014,-1.171,1.321),(.065,.024,.139),black,"Head")
        c.box("Skull",(side_x,-1.082,1.433),(.382,.21,.129),moss[0],"Head")
        c.box("Skull",(sign*.406,-1.168,1.399),(.157,.071,.113),scales[2],"Head")
        c.box("Jaw and teeth",(sign*.476,-1.594,.740),(.13,.131,.230),teeth,"Head")
        c.box("Skull",(sign*.289,-1.658,.946),(.124,.057,.084),black,"Head")
        for i in range(4):
            c.box("Jaw and teeth",(sign*(.465-i*.018),-1.493+i*.193,.734),
                  (.092,.103,.18 if i%2==0 else .126),teeth,"Head")
            c.box("Jaw and teeth",(sign*(.435-i*.011),-1.58+i*.185,.669),
                  (.092,.103,.137 if i%2==0 else .106),teeth,"Jaw")
        for j, y in enumerate((-.51,.66)):
            limb=f"{'Fore' if j==0 else 'Hind'} leg.{side}"
            pb=(sign*.49,y,.824)
            c.joint(limb,pb,(sign*.90,y-.12,.20),"Body")
            c.box("Scales",(sign*.671,y,.579),(.552,.61,.67),scales[(j+1)%len(scales)],limb)
            c.box("Scales",(sign*.843,y-.149,.251),(.499,.62,.48),scales[2],limb)
            for i in range(3):
                c.box("Claws",(sign*.841+(i-1)*.139,y-.423,.105),(.092,.185,.131),teeth,limb)
    c.stepped("Scales",(0,.78,.813),(.17,1.39,.61),4,((.84,.48,.52),(.48,.39,.30)),scales,"Tail.1")
    c.stepped("Scales",(.18,1.40,.61),(.64,1.99,.47),4,((.43,.37,.35),(.17,.27,.19)),scales[1:],"Tail.2")
    for i in range(13):
        y=-.39+i*.136
        x=c.rng.uniform(-.44,.42)
        z=1.445+c.rng.uniform(-.07,.08)
        c.box("Moss and dorsal plates",(x,y,z),(.213,.264,.162),c.rng.choice(moss),"Body")
    for i,y in enumerate((-.34,-.03,.29,.60)):
        z=1.54-.034*i
        c.box("Moss and dorsal plates",(0,y,z),(.16,.244,.31),scales[2],"Body")
        c.box("Moss and dorsal plates",(0,y+.033,z+.162),(.09,.157,.10),moss[1],"Body")
    c.finish({"Jaw":(.27,0,0),"Head":(.010,0,0),"Tail.2":(.13,.06,0)},
             {"Body":(.029,0,0),"Head":(.052,0,.025),"Jaw":(-.21,0,0),"Tail.1":(0,.08,.15),"Tail.2":(0,.05,.22)})


def hollow(c):
    bark=c.palette("petrified bark","624b45 745a4b 514341 43383b 8e6c50 695044")
    edge=c.palette("splintered tips","89735a 9d8362 a68b69 796049",.21)
    hole=c.material("hollow face","252631",.15)
    eyes=c.material("ghost amber","e7ae68",.10,2.3)
    fungus=c.palette("old fungus","796858 8a7d61 9a8c6c",.24)
    c.joint("Trunk",(0,.10,1.31),(0,.11,2.53))
    c.joint("Head",(0,-.076,2.49),(0,-.18,3.06),"Trunk")
    c.box("Twisted trunk",(0,.10,1.55),(.65,.52,.72),bark[3],"Trunk")
    c.box("Twisted trunk",(0,.11,2.17),(1.01,.70,1.0),bark[0],"Trunk")
    c.box("Twisted trunk",(.18,.19,2.48),(.57,.62,.41),bark[2],"Trunk")
    for i in range(7):
        x=-.385+i*.122
        z=2.128+c.rng.uniform(-.12,.13)
        c.box("Twisted trunk",(x,-.263,z),(.093,.105,.53+c.rng.uniform(-.18,.25)),bark[i%len(bark)],"Trunk")
    c.box("Hollow crown",(0,-.104,2.87),(.73,.64,.62),bark[2],"Head")
    c.box("Hollow crown",(0,-.432,2.836),(.542,.069,.455),hole,"Head")
    c.box("Hollow crown",(0,-.489,2.696),(.247,.067,.17),hole,"Head")
    c.box("Hollow crown",(0,-.450,3.071),(.65,.109,.13),bark[3],"Head")
    for s in (-1,1):
        c.box("Hollow crown",(s*.161,-.478,2.911),(.159,.043,.076),eyes,"Head")
        c.box("Hollow crown",(s*.303,-.458,2.803),(.201,.13,.456),bark[1],"Head")
        c.box("Hollow crown",(s*.218,-.477,2.569),(.18,.12,.224),bark[2],"Head")
    branches=(
        ((-.265,.04,3.04),(-.75,.15,3.73),5),
        ((-.60,.10,3.49),(-1.00,.07,3.60),4),
        ((-.71,.14,3.68),(-.69,.12,3.93),3),
        ((.20,.10,3.05),(.56,.18,3.81),6),
        ((.39,.13,3.44),(.83,.16,3.57),4),
        ((.58,.17,3.75),(.78,.17,4.06),4),
    )
    for start,end,n in branches:
        c.stepped("Spreading antlers",start,end,n,((.235,.28,.32),(.100,.13,.19)),(bark[1],bark[0],edge[0]),"Head")
    for sign,side in ((-1,"R"),(1,"L")):
        arm,fore,claw,leg=f"Branch.{side}",f"Elbow.{side}",f"Claw.{side}",f"Root leg.{side}"
        start=(sign*.443,.09,2.45)
        mid=(sign*.987,.07,1.64)
        wrist=(sign*1.211,-.105,.96)
        c.joint(arm,start,mid,"Trunk")
        c.joint(fore,mid,wrist,arm)
        c.joint(claw,wrist,(sign*1.27,-.15,.61),fore)
        c.joint(leg,(sign*.23,.09,1.60),(sign*.34,.11,.21))
        c.stepped("Branch arms",start,mid,5,((.38,.43,.46),(.297,.33,.41)),bark,arm)
        c.stepped("Branch arms",mid,wrist,5,((.31,.34,.41),(.225,.30,.34)),bark[1:],fore)
        c.box("Branch arms",(sign*1.21,-.116,.894),(.34,.31,.371),bark[1],claw)
        for i in range(3):
            x=sign*(1.05+i*.148)
            c.stepped("Branch claws",(x,-.16,.777),(x+sign*.041,-.317,.46+.065*i),3,
                      ((.123,.15,.20),(.085,.135,.15)),(bark[1],edge[0],edge[1]),claw)
        c.stepped("Root legs",(sign*.224,.11,1.493),(sign*.345,.09,.367),6,
                  ((.344,.35,.41),(.30,.41,.34)),bark,leg)
        for i in range(3):
            x=sign*(.20+i*.148)
            c.box("Root legs",(x,-.218-.061*i,.168),(.138,.52+.05*i,.328),bark[(i+2)%len(bark)],leg)
    for x,y,z in ((.40,.18,2.26),(-.44,.19,2.31),(-.23,.277,1.89),(.41,.16,2.37)):
        c.box("Shelf fungus",(x,y,z),(.255,.193,.107),c.rng.choice(fungus),"Trunk")
    c.finish({"Branch.R":(-.18,0,.07),"Elbow.R":(-.22,.02,0),"Branch.L":(.03,-.07,-.15),
              "Elbow.L":(-.13,0,0),"Head":(-.038,.13,-.041)},
             {"Trunk":(.043,-.046,0),"Head":(.11,-.24,.095),"Elbow.L":(.15,0,0),"Claw.R":(-.28,0,0)})


def shardback(c):
    shell=c.palette("obsidian shell","3b364b 484257 535066 635b73 343043")
    edge=c.palette("mandibles","5e5369 76677f 8f778c",.24)
    blue=c.material("amethyst crystal","9e77c4",.23,.27,.35)
    pink=c.material("amethyst tips","d6ade4",.16,1.25,.30)
    teal=c.material("aqua crystal","58abb5",.24,.24,.38)
    mint=c.material("aqua tips","a1dece",.14,1.06,.32)
    eye=c.material("amber eyes","f3a75a",.13,2.7)
    blank=c.material("eye cutout","282333",.12)
    c.joint("Carapace",(0,.21,.79),(0,.48,1.39))
    c.joint("Head",(0,-.46,.87),(0,-.97,1.12),"Carapace")
    c.box("Carapace",(0,.25,.88),(1.29,1.58,.62),shell[0],"Carapace")
    for i,(x,y,z,w,d) in enumerate(((0,.25,1.21,1.32,1.39),(0,.34,1.40,1.11,1.23),
                                    (0,.43,1.54,.85,.95),(-.24,.51,1.65,.48,.64))):
        c.box("Carapace",(x,y,z),(w,d,.233),shell[(i+1)%len(shell)],"Carapace")
    c.box("Head and eyes",(0,-.768,.941),(.99,.66,.461),shell[1],"Head")
    c.box("Head and eyes",(0,-.906,1.135),(.84,.46,.224),shell[2],"Head")
    c.box("Head and eyes",(0,-1.112,1.029),(.84,.108,.242),blank,"Head")
    for sign,side in ((-1,"R"),(1,"L")):
        mandible=f"Mandible.{side}"
        c.joint(mandible,(sign*.27,-.92,.84),(sign*.38,-1.30,.67),"Head")
        for i in range(3):
            x=sign*(.121+i*.132)
            c.box("Head and eyes",(x,-1.179,1.096-i*.071),(.115-i*.016,.063,.085-i*.010),eye,"Head")
        c.stepped("Mandibles",(sign*.27,-1.00,.837),(sign*.40,-1.32,.65),4,
                  ((.195,.27,.216),(.122,.16,.14)),edge,mandible)
        c.box("Mandibles",(sign*.49,-1.296,.734),(.142,.11,.090),edge[-1],mandible)
        for i,(y,sweep) in enumerate(((-.57,-.50),(0,-.03),(.56,.50)),1):
            hip=f"Leg {i}.{side}"
            lower=f"Claw {i}.{side}"
            start=(sign*.53,y,.92)
            knee=(sign*(1.25 if i==2 else 1.16),y+sweep*.64,1.17 if i==2 else 1.05)
            foot=(sign*(1.54 if i==2 else 1.47),y+sweep,.12)
            c.joint(hip,start,knee,"Carapace")
            c.joint(lower,knee,foot,hip)
            c.stepped("Articulated legs",start,knee,5,((.37,.31,.32),(.31,.25,.26)),shell,hip)
            c.stepped("Articulated legs",knee,foot,6,((.33,.29,.315),(.183,.22,.17)),shell[1:],lower)
            c.box("Articulated legs",(foot[0],foot[1]-.08,.095),(.164,.32,.189),edge[0],lower)
    for i,(x,y,z,h,w,dx,dy) in enumerate(((-.22,.61,1.52,1.32,.37,-.17,.13),
            (.24,.53,1.43,1.01,.34,.15,.12),(.05,.03,1.38,1.06,.35,.02,-.07),
            (-.48,.22,1.23,.66,.26,-.12,.02),(.48,-.06,1.19,.70,.27,.13,-.03),
            (.06,.93,1.35,.68,.26,.04,.13),(-.30,-.35,1.25,.54,.24,-.08,-.08))):
        body,tip=(blue,pink) if i in (0,2,4,5) else (teal,mint)
        for step,(wide,lower,upper) in enumerate(((1.16,0,.35),(.87,.35,.67),(.65,.67,.89),(.40,.89,1))):
            k=(lower+upper)*.5
            c.box("Crystal carapace",(x+dx*k,y+dy*k,z+h*k),(w*wide,w*.9*wide,h*(upper-lower)+.04),
                    body if step<2 else tip,"Carapace")
        c.box("Crystal carapace",(x-.073,y-w*.48,z+h*.26),(.077,.059,h*.28),tip,"Carapace")
    c.finish({"Head":(.075,.09,0),"Mandible.R":(-.15,-.08,0),"Mandible.L":(.11,.08,0)},
             {"Carapace":(.031,-.033,0),"Head":(.06,.16,0),"Mandible.R":(-.25,0,0),"Mandible.L":(-.23,0,0),
              "Leg 1.L":(.08,.04,0),"Leg 3.R":(.06,0,.044)})


def wraith(c):
    void=c.palette("void obsidian","2d2d45 37334f 484061 534768 282838 494964",.34)
    pale=c.material("rift glass","7eacc7",.19,.47,.36)
    iris=c.material("ice-blue rift","aadbe7",.13,2.5,.37)
    flaw=c.material("deep fissure","252639",.14)
    c.joint("Mantle",(0,.09,1.11),(0,.05,2.43))
    c.joint("Mask",(0,-.075,2.23),(0,-.30,2.95),"Mantle")
    c.joint("Fragments",(0,.30,1.03),(0,.21,.38),"Mantle")
    c.box("Mantle",(0,.05,1.99),(.88,.68,.98),void[0],"Mantle")
    c.box("Mantle",(0,.14,2.41),(1.38,.74,.35),void[1],"Mantle")
    c.box("Mantle",(0,.41,1.60),(1.06,.44,1.38),void[2],"Mantle")
    c.box("Rift sigil",(0,-.317,1.947),(.594,.079,.57),flaw,"Mantle")
    for (x,z,w,h) in ((-.19,2.06,.116,.24),(-.063,1.966,.115,.167),(.058,1.95,.113,.193),
                      (.171,1.829,.112,.139),(.171,1.735,.104,.113)):
        c.box("Rift sigil",(x,-.369,z),(w,.048,h),iris if z>1.8 else pale,"Mantle")
    for i in range(9):
        x=-.65+i*.162
        y=.20+.069*abs(4-i)
        bottom=.94+c.rng.uniform(-.43,.18)
        c.box("Mantle",(x,y,(2.36+bottom)*.5),(.161,.265,2.36-bottom),c.rng.choice(void),"Mantle")
    for x,y,z,w in ((-.41,.289,.54,.17),(.38,.10,.48,.18),(0,.224,.307,.155),
                    (-.53,.347,.274,.119),(.25,.082,.187,.09),(-.078,.03,.147,.10)):
        c.box("Floating fragments",(x,y,z),(w,.89*w,1.24*w),void[2],"Fragments")
        if z>.24:
            c.box("Floating fragments",(x,y-.44*w,z),(.58*w,.23*w,.52*w),pale,"Fragments")
    c.box("Hollow mask",(0,-.126,2.67),(1.00,.73,.672),void[1],"Mask")
    c.box("Hollow mask",(0,-.104,2.973),(1.13,.76,.209),void[2],"Mask")
    c.box("Hollow mask",(0,-.519,2.671),(.838,.12,.538),flaw,"Mask")
    c.box("Hollow mask",(0,-.565,2.44),(.426,.081,.124),void[2],"Mask")
    for sign,side in ((-1,"R"),(1,"L")):
        x=sign*.55
        c.box("Hollow mask",(x,-.29,2.704),(.205,.53,.643),void[2 if sign>0 else 0],"Mask")
        c.box("Hollow mask",(sign*.24,-.585,2.729),(.233,.053,.092),iris,"Mask")
        c.box("Hollow mask",(sign*.33,-.586,2.784),(.102,.054,.092),iris,"Mask")
        c.box("Hollow mask",(sign*.25,-.568,2.585),(.114,.064,.083),void[3],"Mask")
        arm=f"Drift.{side}"
        claw=f"Claw.{side}"
        c.joint(arm,(sign*.625,.06,2.284),(sign*.97,-.12,1.65),"Mantle")
        c.joint(claw,(sign*.99,-.13,1.81),(sign*1.18,-.17,1.30),arm)
        c.box("Detached claws",(sign*.853,.024,2.13),(.43,.436,.40),void[2],arm)
        c.box("Detached claws",(sign*1.022,-.094,1.638),(.388,.422,.37),void[1],claw)
        c.box("Detached claws",(sign*1.063,-.311,1.64),(.297,.066,.106),pale,claw)
        for i in range(3):
            c.box("Detached claws",(sign*(.89+i*.132),-.15,1.40-i*.067),(.12,.259,.267),
                  void[2+i%2],claw)
        c.box("Floating fragments",(sign*1.35,.02,1.135),(.143,.157,.163),pale,claw)
    c.box("Hollow mask",(-.38,-.164,3.174),(.206,.299,.236),void[2],"Mask")
    c.box("Hollow mask",(-.45,-.156,3.303),(.114,.198,.14),pale,"Mask")
    c.box("Hollow mask",(.374,-.01,3.105),(.147,.235,.147),void[3],"Mask")
    c.finish({"Mask":(.04,.10,-.06),"Drift.L":(-.25,0,-.10),"Claw.L":(-.25,0,0),
              "Drift.R":(.10,.09,.09),"Claw.R":(-.17,0,0)},
             {"Mantle":(.067,.11,0),"Mask":(-.14,-.13,.10),"Drift.R":(-.22,0,.18),
              "Drift.L":(.18,0,-.21),"Fragments":(.12,.21,0),"Claw.L":(-.17,0,0)})


DESIGNS = (
    (ironmaw, "Hunched basalt furnace golem with an articulated head and massive ash-streaked fists."),
    (bogjaw, "Low quadruped marsh behemoth with jointed jaws, swamp tusks and a segmented tail."),
    (hollow, "Tall haunted treant with a hollow amber mask, stepped antlers and articulated branch claws."),
    (shardback, "Six-legged obsidian crawler with articulated mandibles and an amethyst–aqua crystal carapace."),
    (wraith, "Floating void specter with a shattered mantle, detached claws and independently moving fragments."),
)


def create_gallery(api):
    scene=bpy.data.scenes.new("04 Monster Villains")
    bpy.context.window.scene=scene
    api.setup_scene(scene,"8d96ba",.45,2000,800)
    monsters=api.collection(scene.collection,"Monster villains")
    studio=api.collection(scene.collection,"Monster lineup studio")
    stands=api.collection(studio,"Display plinths")
    api.stage(studio,"282337",-.255)
    for spec,(build,description) in zip(ROSTER,DESIGNS):
        creature=Creature(api,monsters,spec,description)
        build(creature)
        x=spec[3]
        width=3.35
        base=api.Blocks()
        stone=api.material("Monster studio / slate","423849",.15)
        border=api.material(f"Monster studio / {spec[0]} inlay",spec[2],.18)
        base.box((x,-.007,-.117),(width,3.67,.235),stone)
        base.box((x,-.007,-.211),(width+.071,3.71,.079),border)
        base.make(f"Display | {spec[0]}",stands)
    api.camera(scene,studio,"CAM | Monster lineup",(.25,-28,11.80),(0,0,1.58),ortho=18.85)
    api.light(studio,"Warm front key","AREA",(-7,-7,11),(0,0,1.4),(1,.80,.63),4400,9.5)
    api.light(studio,"Cool front fill","AREA",(8,-7,7),(0,0,1.47),(.67,.79,1),2950,9.5)
    api.light(studio,"Violet back edge","AREA",(1,6,8),(0,0,1.9),(.78,.66,1),4800,10.5)
    return scene


def render_portraits(api, scene, destination):
    monsters=scene.collection.children["Monster villains"]
    studio=scene.collection.children["Monster lineup studio"]
    stands=studio.children["Display plinths"]
    lineup=scene.camera
    portrait=api.camera(scene,studio,"Temporary portrait camera",(0,-7,3),(0,0,1),ortho=4.5)
    scene.camera=portrait
    scene.render.resolution_x,scene.render.resolution_y=950,990
    for name,role,color,x,yaw,angle,z,scale in ROSTER:
        for group in monsters.children:
            group.hide_render=not group.name.startswith(f"{name} - ")
        for stand in stands.objects:
            stand.hide_render=stand.name!=f"Display | {name}"
        portrait.location=(x+angle,-7.7,z+3.01)
        api.aim(portrait,(x,.10,z))
        portrait.data.ortho_scale=scale
        file=name.lower().replace(" ","-")
        scene.render.filepath=str(destination/f"villain-{file}.png")
        bpy.ops.render.render(write_still=True)
    for group in monsters.children:
        group.hide_render=False
    for stand in stands.objects:
        stand.hide_render=False
    scene.camera=lineup
    bpy.data.objects.remove(portrait,do_unlink=True)


def main():
    folder=Path(__file__).resolve().parent
    output=folder/"monster-villains"
    output.mkdir(exist_ok=True)
    previews=output/"previews"
    previews.mkdir(exist_ok=True)
    library=output/"Copperwild - Monster Villains Edition.blend"
    spec=importlib.util.spec_from_file_location("copperwild_expansion",folder/"build_expansion.py")
    module=importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode=True
    spec.loader.exec_module(module)
    api=module.base
    if "--pack-thumbnails" in sys.argv:
        scene=bpy.data.scenes["04 Monster Villains"]
        monsters=scene.collection.children["Monster villains"]
        thumbs=Path(sys.argv[sys.argv.index("--pack-thumbnails")+1])
        for group in monsters.children:
            file=thumbs/f"{group.name.split(' - ',1)[0]}.png"
            with bpy.context.temp_override(id=group):
                bpy.ops.ed.lib_id_load_custom_preview(filepath=str(file))
    else:
        scene=create_gallery(api)
    bpy.context.window.scene=scene
    scene.render.filepath="//previews/monster-villains-lineup.png"
    api.configure_viewport(bpy.data.objects["Ironmaw | Rig"])
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(library),compress=True)
    if "--render" in sys.argv:
        scene.cycles.device=module.select_preview_device()
        scene.cycles.samples=40
        scene.render.filepath=str(previews/"monster-villains-lineup.png")
        bpy.ops.render.render(write_still=True)
        render_portraits(api,scene,previews)


if __name__=="__main__":
    main()
