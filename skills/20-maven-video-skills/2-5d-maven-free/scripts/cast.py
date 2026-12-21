from acting import *
from sets import paint
CAST={
 'lina': ('F2BB98','A74428','459AA3','356073','bun',1.0),
 'omar': ('AB6C4E','261D2A','FAE8C1','473448','short',1.06),
 'sara': ('874E36','201A25','DA6959','293557','bun',1.025),
 'noura': ('E8AE8D','CCD2DF','8260A5','483B68','bob',.93),
 'karim': ('CF8963','44232B','355581','293854','short',1.05),
 'zayd': ('E6A079','322541','F3AE3F','315D74','short',.955)}
def make_cast(w):
    w.cast={}
    for name,(skin,hair,top,pants,style,height) in CAST.items():
        cfg=dict(skin='#'+skin,hair='#'+hair,top='#'+top,pants='#'+pants,hair_style=style,
            has_badge=name=='lina',glasses=name in ['noura','sara'],shoulder_w=.2 if name in ['omar','karim'] else .18)
        a=w.cast[name]=ToonActor(name,cfg)
        a.root.scale=(height,)*3
        head=a.head_piv
        chest=a.chest
        if name=='omar':
            prim_box('apron',(.267,.038,.33),(0,-.122,.102),mat=paint('426961'),parent=chest,ink=.003)
            prim_box('pocket',(.173,.022,.087),(0,-.141,.067),mat=paint('658F7E'),parent=chest,ink=.003)
            for sign in [-1,1]:
                prim_box('strap',(.027,.022,.15),(.089*sign,-.115,.262),(0,-sign*.25,0),paint('426961'),chest)
            for j in range(-2,3):
                prim_sphere('curl',.052,(j*.039,-.041,.239-.01*abs(j)),mat=paint(hair),parent=head,ink=.002)
        if name=='sara':
            prim_sphere('topknot',.096,(0,.055,.292),mat=paint(hair),parent=head,ink=.004)
            prim_cyl('gold band',.078,.022,(0,.046,.245),mat=paint('FAC160'),parent=head,ink=.002)
            for sign in [-1,1]:
                prim_sphere('gold drop',.014,(sign*.112,-.014,.074),scale=(1,1,1.5),mat=paint('FFBF45'),parent=head,ink=.002)
        if name=='noura':
            for j in range(-5,6):
                prim_sphere('pearl',.012,(.019*j,-.135,.205+.003*j*j),mat=paint('FFF2D5'),parent=chest,ink=.001)
            for sign in [-1,1]:
                prim_sphere('silver wave',.046,(sign*.093,.023,.103),scale=(.96,1.73,1.89),mat=paint(hair),parent=head,ink=.002)
        if name=='karim':
            prim_sphere('beard',.101,(0,-.016,.067),scale=(1,.98,.788),mat=paint(hair),parent=head,ink=.002)
            prim_sphere('chin',.039,(0,-.094,.067),scale=(1.03,.34,.58),mat=paint(skin),parent=head,ink=0)
            prim_box('tie',(.042,.018,.202),(0,-.13,.179),mat=paint('C44C39'),parent=chest,ink=.002)
            prim_box('knot',(.04,.023,.04),(0,-.132,.275),(0,.78,0),paint('D85540'),chest,ink=.002)
        if name=='zayd':
            prim_sphere('cap',.124,(0,0,.221),scale=(1.06,1,.72),mat=paint('168C88'),parent=head,ink=.003)
            prim_sphere('visor',.121,(0,-.108,.21),scale=(1,.81,.082),mat=paint('146664'),parent=head,ink=.002)
            prim_sphere('backpack',.169,(0,.154,.11),scale=(1,.74,1.34),mat=paint('396683'),parent=chest,ink=.003)
            for side in [-1,1]:
                prim_box('strap',(.042,.065,.32),(side*.114,-.092,.144),mat=paint('35536C'),parent=chest,ink=.003)
    w.all_actors=list(w.cast.values())
    detail(w)

