"""Six metre-scale sets. Actors stand near local (0,0,0), looking towards -Y."""
from toon import *
from math import pi, sin, cos
LOCS=['clinic','cafe','classroom','home','office','park']
def paint(c):
    return toon_mat('Paint_'+c,'#'+c)
def build(place):
    base=make_empty('SET_'+place,(LOCS.index(place)*22,0,0))
    def box(c,x,y,z,w,d,h,r=0):
        return prim_box(place,(w,d,h),(x,y,z),(0,0,r),paint(c),base,ink=.003)
    def tube(c,x,y,z,r,h,flat=False):
        return prim_cyl(place,r,h,(x,y,z),(pi/2 if flat else 0,0,0),24,paint(c),base,ink=.003)
    def ball(c,x,y,z,w,d,h):
        return prim_sphere(place,1,(x,y,z),(w,d,h),mat=paint(c),parent=base,ink=.003)
    def plant(x,y,z=0,s=1):
        prim_cone('Clay',.13*s,.19*s,.3*s,(x,y,z+.15*s),mat=paint('D67A55'),parent=base)
        tube('E89468',x,y,z+.29*s,.2*s,.06*s)
        for j in range(9):
            a=j*2.4
            leaf=ball(['47896F','85AE61','42775A'][j%3],x+.108*s*cos(a),y+.108*s*sin(a),z+(.53+.06*sin(j))*s,.065*s,.036*s,.32*s)
            leaf.rotation_euler=(0,.17+.1*j,a)
    def table(x,y,w,h=.75):
        box('C4855D',x,y,h,w,.7,.085)
        for side in (-1,1):
            for dy in (-.26,.26):box('53444A',x+side*(w*.5-.09),y+dy,h/2,.06,.06,h)
    def window(x):
        box('435369',x,2.41,1.87,1.61,.09,1.84)
        box('BDE7EF',x,2.35,1.87,1.48,.05,1.71)
        for j in range(5):
            h=.24+(j*7%5)*.105
            box('91BECF',x-.58+j*.29,2.317,1.02+h/2,.28,.02,h)
        for z in [1.02,2.19]:box('FFFFEB',x,2.28,z,1.52,.11,.045)
        box('FFFFEB',x,2.29,1.87,.046,.09,1.76)
    def clock(x,z):
        tube('383E52',x,2.36,z,.25,.07,True)
        tube('FFF5DA',x,2.315,z,.216,.03,True)
        for i in range(12):tube('394661',x+.177*sin(i*pi/6),2.29,z+.177*cos(i*pi/6),.01,.016,True)
        for length,a in [(.12,-1.13),(.165,.42)]:
            box('344054',x+length*sin(a)/2,2.27,z+length*cos(a)/2,.016,.014,length).rotation_euler.y=a
    def books(x,y,z):
        for j,c in enumerate(['C55B50','E6BA66','EAD9A9','49847D','42658A','F28D68']):
            h=.22+.035*(j%3)
            box(c,x+j*.087,y,z+h/2,.08,.18,h)
            box('FFF4D1',x+j*.087,y-.095,z+.06,.065,.012,.018)
    if place=='park':
        box('98BF73',0,1,-.06,18,20,.12)
        box('ECCCA4',0,-.22,.003,14,2.05,.01)
        box('AAD8F0',0,7,4,20,.07,10)
        for j in range(10):
            x=j-4.5
            h=2+(j*5%7)*.27
            box('8EB9CC',x,6,h/2,.96,.8,h)
            for k in range(4):box('D9EAD9',x,5.58,h-.3-.41*k,.63,.025,.18)
        for x,y,s in [(-1.63,1.72,1),(.89,3,.88),(2.58,1.52,1.1),(-.43,4.4,.73)]:
            tube('895137',x,y,1.06*s,.126,2.12*s)
            for j,c in enumerate(['588A53','80B35F','619F56','8FBF59']):
                ball(c,x+.42*cos(j*2),y+.32*sin(j*2),(2.27+.29*(j%2))*s,.66*s,.6*s,.75*s)
        for j in range(24):
            x=(j-12)*.26
            ball(['46805B','76A653'][j%2],x,2.31,.38,.39,.4,.34+.13*sin(j))
            for k in range(3):ball(['FFF1CF','F7A677'][j%2],x+.07*k,1.97,.42+.13*sin(k+j),.046,.041,.049)
        for z in [.49,.64,.79]:box('B96139',.45,1.5,z,1.64,.064,.112)
        for y in [1.16,1.32,1.48]:box('E79652',.45,y,.42,1.64,.149,.068)
        for x in [-.18,1.08]:
            box('37454B',x,1.47,.46,.07,.065,.85)
            box('37454B',x,1.16,.21,.07,.065,.42)
        return base
    color,trim,floor={
        'clinic':('FFF0CC','A6D5CC','E7E3D9'),'cafe':('E8B994','A55740','D9AC85'),
        'classroom':('F7E7C1','88B9B0','E3C197'),'home':('FFE0C6','E8AC8B','D59D75'),
        'office':('BBD3DD','647F9A','C6D1DC')}[place]
    box(floor,0,0,-.066,10,16,.13)
    box(color,0,2.55,2.02,10,.12,4.1)
    box(trim,0,2.47,.55,10,.08,1.1)
    for z in [.08,1.12]:box('FFF2D9',0,2.399,z,10,.08,.062)
    for j in range(-8,5):box('988A83',0,j*.6,-.001,10,.005,.003)
    if place=='clinic':
        window(-1.68)
        box('EFF8F2',1.27,2.28,1.31,1.24,.36,2.48)
        for i in range(3):
            box('92B4BB',1.27,2.08,1.28+i*.399,1.1,.05,.35)
            for j in range(5):
                x=.9+j*.188
                tube('FFFAE6',x,2.02,1.2+i*.4,.055,.163)
                tube(['DF765D','3D8881'][j%2],x,2.02,1.296+i*.4,.055,.032)
        for z in [.32,.62,.92]:
            box('BFD9D7',1.27,2.07,z,1.1,.04,.27)
            box('496C78',1.27,2.04,z,.21,.04,.03)
        tube('F9FAEC',-.51,2.29,2.24,.294,.05,True)
        for w,h in [(.44,.125),(.125,.44)]:box('23968B',-.51,2.24,2.24,w,.06,h)
        table(-.8,1.31,1.76)
        box('7FB0BF',-.8,1.31,.89,1.83,.74,.2)
        ball('FFF5EA',-1.38,1.31,1.04,.32,.28,.09)
        plant(1.24,.57)
    if place=='classroom':
        box('AB693D',0,2.36,1.9,3.63,.15,1.63)
        box('305D57',0,2.26,1.9,3.48,.06,1.5)
        box('D59B62',0,2.15,1.1,3.7,.24,.075)
        clock(0,3.04)
        for j in range(4):
            box('FBE8A8',-.94+.19*j,2.21,1.69+.062*j,.11,.015,.19+.125*j)
        for x in [.58,1.13]:
            for angle in [-.58,.58]:
                box('DBEFE3',x+.135*(1 if angle>0 else -1),2.21,1.91,.022,.02,.5).rotation_euler.y=-angle
            box('DBEFE3',x,2.21,1.7,.53,.02,.022)
        for x in [-1.05,1.05]:
            table(x,1.2,1.21)
            books(x-.3,1.19,.8)
        tube('53444A',1.22,1.05,1.27,.035,.46)
        ball('70BBDB',1.22,1.05,1.42,.235,.235,.235)
        ball('75AD66',1.16,.855,1.43,.12,.05,.106)
    if place=='office':
        window(-1.45);window(.29)
        clock(1.51,2.26)
        table(-.35,1.44,2.62)
        for x in [-.99,.19]:
            box('354356',x,1.46,1.22,1.02,.13,.65)
            box('527D9E',x,1.38,1.22,.939,.04,.565)
            for j in range(4):box('B0DFEB',x-.15,1.348,1.41-j*.066,.32+.105*sin(j),.017,.021)
            box('273747',x,1.48,.882,.12,.16,.21)
            box('37465C',x,1.19,.819,.61,.23,.026)
        plant(1.28,1.23,0,1.52)
    if place=='home':
        window(1.53)
        tube('EBB579',0,.38,.013,1.56,.02)
        box('418C88',-.45,1.53,.6,2.38,.38,.94)
        for x in [-1.46,.54]:box('367D79',x,1.23,.395,.32,.92,.79)
        for x in [-.88,-.02]:
            box('65AAA0',x,1.11,.35,.81,.74,.24)
            box('F5BC61' if x<-.3 else 'F38D68',x,1.17,.753,.45,.25,.45).rotation_euler.y=.27
        for x in [-1.03,-.16]:
            box('814F44',x,2.38,2.02,.76,.12,.94)
            box('FFF4D9',x,2.3,2.02,.68,.07,.86)
            tube('DE7050' if x<-.5 else 'F1BD59',x,2.242,2.08,.222,.04,True)
            box('49857C',x,2.21,1.82,.59,.035,.17)
        plant(1.19,.87,0,1.61)
    if place=='cafe':
        box('6A4436',0,1.54,.48,4,.67,.96)
        for i in range(24):box('B76949',-1.91+i*.166,1.19,.48,.146,.052,.92)
        box('FFDFB3',0,1.55,1,4.14,.86,.08)
        for z in [1.58,2.04]:
            box('694735',0,2.14,z,3.81,.35,.06)
            for j in range(11):
                x=-1.56+j*.312
                tube(['FFE4BC','F1A870','59928C'][j%3],x,2.07,z+.15,.088,.222)
                tube('714033',x,2.07,z+.268,.092,.031)
        box('394551',-.91,1.58,1.32,.87,.55,.54)
        box('C0D2CA',-.91,1.27,1.46,.8,.11,.18)
        for x in [-1.1,-.72]:tube('FFEADB',x,1.174,1.19,.086,.17)
        plant(1.07,1.48,1.05,.74)
        for x in [-1.13,0,1.13]:
            tube('50362F',x,1.41,3.13,.014,1.23)
            prim_cone('shade',.27,.11,.25,(x,1.41,2.54),mat=paint('2F5F60'),parent=base)
            ball('FFF1B1',x,1.41,2.408,.12,.12,.073)
    return base



