"""Blender entry point. Use a fresh background process."""
import sys, json, argparse
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cast import *
from sets import LOCS,build

ap=argparse.ArgumentParser()
ap.add_argument('story',type=Path)
ap.add_argument('output',type=Path)
ap.add_argument('--mode',choices=['proof','frames','blend'],default='proof')
ap.add_argument('--scale',type=int,choices=[25,50,100],default=100)
args=ap.parse_args(sys.argv[sys.argv.index('--')+1:])
out=args.output.resolve()
out.mkdir(exist_ok=True,parents=True)
data=json.loads(args.story.read_text(encoding='utf-8-sig'))
fps=data.get('fps',60)
assert fps in [24,30,60]
shots=data['shots']
assert shots
actions=['wave','present','think','point','walk','nod','idle','surprise']
cameras=['wide','push','pull','slide','close','high']
total=0
for i,s in enumerate(shots):
    assert s['set'] in LOCS and s['camera'] in cameras, f'Unknown set/camera in shot {i+1}'
    ids=[a['id'] for a in s['actors']]
    assert 1<=len(ids)<=3 and len(set(ids))==len(ids) and all(k in CAST for k in ids),f'Check cast in shot {i+1}'
    assert all(a['action'] in actions for a in s['actors']),f'Check action in shot {i+1}'
    s['start']=total
    s['n']=round(s['seconds']*fps)
    assert s['n']>=2
    total+=s['n']
dest=out/'Maven.blend'
if args.mode=='blend' and dest.exists():raise FileExistsError(dest)
folder=out/args.mode
if args.mode!='blend':folder.mkdir()
w=Stage()
w.setup_render_settings()
sc=bpy.context.scene
sc.render.fps=fps
sc.frame_start=1
sc.frame_end=total
sc.render.resolution_percentage=args.scale
sc.render.image_settings.quality=97
sc.render.filepath='//frames/'
for name in LOCS:
    if any(s['set']==name for s in shots):build(name)
make_cast(w)
for root in [o for o in bpy.data.objects if o.name.startswith('SET_')]+[a.root for a in w.all_actors]:
    col=bpy.data.collections.new(root.name)
    sc.collection.children.link(col)
    for o in [root,*root.children_recursive]:
        for old in list(o.users_collection):old.objects.unlink(o)
        col.objects.link(o)

def pose(a,role,t,seconds,base,x):
    a.reset_pose()
    action=role['action']
    a.root.location=(base+x,role.get('y',0),0)
    a.root.rotation_euler.z=rad(role.get('turn',-x*21))

    k=beat(t,.08,.36)*(1-.82*beat(t,.74,.98))
    a.chest.rotation_euler.z=.054*sin(t*pi*2)
    a.head_piv.rotation_euler=(.04*sin(t*pi*2),-.063*k,.112*sin(t*pi))
    a.foreL.rotation_euler.x=a.foreR.rotation_euler.x=-.34
    mood=role.get('mood','curious' if action=='think' else 'happy')
    assert mood in ['happy','curious','worried','neutral']
    face(a,int(seconds*60*t),sin(2*pi*t)*.45,dict(happy=.89,curious=.12,worried=-.94,neutral=0)[mood],k)
    if action=='wave':
        reach(a,'R',(.34+.07*sin(t*5*pi),-.198,1.61),k)

    if action=='present':
        for side,sign in [('L',-1),('R',1)]:
            reach(a,side,(sign*.41,-.32,1.19+.064*sin(5*t+sign)),k)
    if action=='point':
        a.head_piv.rotation_euler.z=.42*k
        reach(a,'R',(.56,-.21,1.61),k)
    if action=='think':
        a.head_piv.rotation_euler.x=.18*k
        reach(a,'R',(.094,-.177,1.481),k)
        reach(a,'L',(.099,-.167,1.156),k)
    if action=='nod':a.head_piv.rotation_euler.x=.21*sin(4*pi*t)*k
    if action=='surprise':
        a.mouth.scale.z=1.9*k+.43
        for side,sign in [('L',-1),('R',1)]:reach(a,side,(sign*.163,-.17,1.587),k)
    if action=='walk':
        a.root.location.y+=.64-1.14*t
        a.walk_pose(2*pi*t*1.3,14)
        a.hips.location.z=.9-.022*abs(sin(2*pi*t*1.3))

def direct(s,j):
    t=j/(s['n']-1)
    u=smoothstep(t)
    base=LOCS.index(s['set'])*22
    for i,a in enumerate(w.all_actors):a.root.location=(i,-20,0)
    n=len(s['actors'])
    for i,role in enumerate(s['actors']):
        pose(w.cast[role['id']],role,t,s['seconds'],base,role.get('x',(i-(n-1)*.5)*(.9 if n==2 else .82)))
    cam=s['camera']
    d={'wide':3.06,'push':3.12-1.55*u,'pull':1.57+1.55*u,'slide':2.57,'close':1.48,'high':3.45}[cam]
    d=max(d,[0,0,4.22,5.48][n])
    h=0.93+max(0,2.95-d)*.325
    x=.68*(2*u-1) if cam=='slide' else .16*(u-.5)
    w.cam.location=(base+x,-d,3.05 if cam=='high' else 1.51)
    w.cam_target.location=(base,0,h)
    w.cam.data.lens=39
    if 'from' in s:
        def view(key):
            p=s[key]
            assert len(p)==7
            return [p[0]+base,*p[1:3],p[3]+base,*p[4:]]
        v=[lerp(a,b,u) for a,b in zip(view('from'),view('to'))]
        w.cam.location=v[:3]
        w.cam_target.location=v[3:6]
        w.cam.data.lens=v[6]

def key(o,p,v,f):
    prev=last.get((o,p))
    if prev!=v:
        o.keyframe_insert(data_path=p,frame=f)
        last[o,p]=v

last={}
animated=[o for o in bpy.data.objects if o.type in ('EMPTY','CAMERA') or any(k in o.name for k in ['smile','_eyeW','_pupil','_mouth','_brow'])]
for i,s in enumerate(shots):
    sc.timeline_markers.new(f"{i+1:02} {s['set']}",frame=s['start']+1)
    for j in ([s['n']//2] if args.mode=='proof' else range(s['n'])):
        f=s['start']+j+1
        direct(s,j)
        if args.mode=='blend':
            for o in animated:
                for p in ['location','rotation_euler','scale']:key(o,p,tuple(getattr(o,p)),f)
            key(w.cam.data,'lens',w.cam.data.lens,f)
        else:
            sc.render.filepath=str(folder/f'{(i+1 if args.mode=="proof" else f):06}.jpg')
            bpy.ops.render.render(write_still=True)
if args.mode=='blend':
    for action in bpy.data.actions:
        for layer in action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    for curve in bag.fcurves:
                        for k in curve.keyframe_points:k.interpolation='CONSTANT'
                        curve.update()
    sc.frame_set(1)
    for area in bpy.context.screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.region_3d.view_perspective='CAMERA'
            space.overlay.show_overlays=False
            space.shading.color_type='MATERIAL'
    bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
else:
    (folder/'story.json').write_text(json.dumps(data,ensure_ascii=False),encoding='utf8')
print('Maven complete',args.mode,total,flush=True)



