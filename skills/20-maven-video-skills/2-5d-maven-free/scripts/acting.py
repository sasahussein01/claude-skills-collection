"""Reusable hand targets in actor space, blinking, gaze, clothing & prop detail."""
from toon import *
from math import sin, cos, pi, radians as rad
def beat(f,a,b): return smoothstep((f-a)/(b-a))

def reach(actor, side, target, amount=1, pole=None):
    # Analytic two-link IK, target is the palm centre, +Z up and -Y forward.
    upper, lower = getattr(actor,'arm'+side), getattr(actor,'fore'+side)
    sign=1 if side=='R' else -1
    local=lambda o:o.rotation_euler.to_matrix()
    c=local(actor.chest)
    p=c.inverted()@(local(actor.hips).inverted()@(Vector(target)-actor.hips.location)-actor.chest.location)-upper.location
    d=min(.514,max(.05,p.length))
    n=p.normalized()
    pole=Vector(pole or (sign*.62,.45,-1))
    h=(d*d+.27**2-.245**2)/(2*d)
    elbow=n*h+(pole-n*pole.dot(n)).normalized()*math.sqrt(max(0,.27**2-h*h))
    rot=elbow.to_track_quat('-Z','Y')
    wrist=rot.inverted()@(n*d-elbow).to_track_quat('-Z','Y')
    for obj,r in [(upper,rot),(lower,wrist)]:
        obj.rotation_euler=obj.rotation_euler.to_quaternion().slerp(r,amount).to_euler()

def face(a,f,gaze=0,smile=0,lift=0):
    blink=1-.96*max(0,1-abs(((f+len(a.name)*11)%131)-65)/4)
    for tag,x in [('L',-1),('R',1)]:
        for part,scale in [('eyeW',.64),('pupil',.87)]:
            o=bpy.data.objects[f'{a.name}_{part}_{tag}']
            o.scale.z=blink*scale
            if part=='pupil': o.location.x=x*.04+gaze*.008
        brow=bpy.data.objects[f'{a.name}_brow_{tag}']
        brow.location.z=.159+lift*.009
        brow.rotation_euler.y=x*rad(9+lift*10)
        a.corners[tag].location.z=.067+smile*.005
        a.corners[tag].rotation_euler.y=-x*smile*.48
    a.mouth.scale.z=.58+.55*abs(smile)

def detail(w):
    dark=toon_mat('Graphite','#292138',flat_emissive=True)
    white=toon_mat('Ivory','#FFF8E8',flat_emissive=True)
    for a in w.all_actors:
        a.corners={}
        a.head_piv.scale=(1.09,)*3
        a.armL.location.x+=.008
        a.armR.location.x-=.008
        for tag,x in [('L',-1),('R',1)]:
            a.corners[tag]=prim_sphere('smile',.011,(.023*x,-.104,.068),scale=(1.12,.64,.38),mat=a.mouth.data.materials[0],parent=a.head_piv,ink=0)
            if a.cfg.get('glasses'):
                for z in [.11,.146]:
                    prim_box('rim',(.065,.007,.005),(x*.042,-.122,z),mat=dark,parent=a.head_piv)
                prim_box('temple',(.006,.125,.008),(x*.08,-.064,.143),rot=(0,0,x*-.24),mat=dark,parent=a.head_piv)
            fore=getattr(a,'fore'+tag)
            hand=bpy.data.objects[a.name+'_hand_'+tag]
            for j in range(4):
                prim_sphere('digit',.0095,((j-1.5)*.019,0,-.297+.009*abs(j-1.25)),scale=(1,.91,3.8-abs(j-1.25)*.7),mat=hand.data.materials[0],parent=fore,ink=.0012)
            hair=bpy.data.objects.get(a.name+'_hair_short') or bpy.data.objects.get(a.name+'_hair_cap') or bpy.data.objects.get(a.name+'_hair_base') or bpy.data.objects.get(a.name+'_hair_bob')
            tuft=prim_sphere('sweep',.074,(x*.047,-.042,.22+x*.009),scale=(1,.75,.49),mat=hair.data.materials[0],parent=a.head_piv,ink=.002)
            tuft.rotation_euler.y=x*.43
            if a.cfg.get('has_badge'):
                cord=prim_sphere('lanyard',.004,(x*.04,-.125,.215),scale=(1,1,23),mat=dark,parent=a.chest,ink=0)
                cord.rotation_euler.y=x*.44
        if a.cfg.get('has_badge'):
            prim_cyl('stetho',.019,.012,(0,-.13,.126),rot=(pi/2,0,0),mat=dark,parent=a.chest,ink=.002)
