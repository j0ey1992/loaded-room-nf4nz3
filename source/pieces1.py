from market import *
want=sys.argv[-1].split(',') if not sys.argv[-1].endswith('.py') else None
P=[]
def piece(f):P.append(f);return f

@piece
def fruit():
    p=fresh('fruit')
    # an eight-sided stand in three steps, each a wooden tray full of one kind of fruit
    def octo(r,h,z,m,e=.02):extrude([(r*math.cos(pi/8+i*pi/4),r*math.sin(pi/8+i*pi/4)) for i in range(8)],h,0,0,z,m,edge=e,seg=2)
    def rail(r,z,m,t=.02):tube([(r*math.cos(pi/8+i*pi/4),r*math.sin(pi/8+i*pi/4),z) for i in range(8)],t,m,closed=True,res=3)
    k=1/math.cos(pi/8)
    octo(1.36*k,.10,0,p['ink']);octo(1.42*k,.30,.08,p['green']);rail(1.43*k,.11,p['brass'],.018);rail(1.43*k,.37,p['brass'],.018)
    for i in range(8):  # melon medallions and slats on the faces
        a=i*pi/4;n=count()
        for j in range(-4,5):
            if abs(j)>1:box(.045,.03,.2,j*.12,-1.425,.14,p['rind'],.01,seg=1)
        melonslice(.15,.03,FACE(0,-1.44,.30));group(n,Matrix.Rotation(a,4,'Z'))
    def tray(r0,r1,z,h):
        octo(r1*k,h,z,p['wood']);octo((r1-.05)*k,.01,z+h-.004,p['ink'],0)
        for i in range(8):
            a=pi/8+i*pi/4;box(.05,.05,h+.12,r1*k*math.cos(a)*.985,r1*k*math.sin(a)*.985,z-.01,p['pale'],.01,rz=a,seg=1)
        rail(r1*k*.985,z+h+.06,p['pale'],.032)
    tray(.9,1.40,.38,.06);octo(.93*k,.34,.42,p['wood']);tray(.5,.93,.72,.06);octo(.5*k,.36,.76,p['wood']);tray(0,.52,1.08,.05)
    # partitions
    def fill(r0,r1,z,kinds,step,rows,slope):
        for s in range(8):
            f,sz=kinds[s%len(kinds)];a0=(s-.5)*pi/4
            for lay in range(rows):
                r=r1-sz-.03
                while r>r0+sz*.6:
                    # a straight row along the face of the eight-sided tray
                    half=r*math.tan(pi/8)-sz*.75;n=max(1,int(half*2/(sz*2.02))+1);am=s*pi/4;u=(r1-r)/(r1-r0)
                    for i in range(n):
                        t=0 if n==1 else -half+2*half*i/(n-1);x=r*math.cos(am)-t*math.sin(am);y=r*math.sin(am)+t*math.cos(am);f(x+R.uniform(-.006,.006),y+R.uniform(-.006,.006),z+sz+slope*u+R.uniform(-.006,.006),sz)
                    r-=sz*1.72
    A=lambda c:lambda x,y,z,r:apple(x,y,z,r,c)
    O=lambda c:lambda x,y,z,r:orange(x,y,z,r,c)
    fill(.95,1.36,.44,[(O('#f58a1f'),.098),(A('#cf2c2c'),.098),(lemon,.078),(A('#8fc63d'),.098)],0,1,.17)
    fill(.53,.89,.78,[(A('#f0c23c'),.09),(O('#5b2a72'),.085),(O('#f7b04a'),.095),(O('#f0566a'),.09)],0,1,.15)
    # melons on the crown, and one cut open like the shop's sign
    for i in range(5):
        a=i*2*pi/5+.45;melon(.29*math.cos(a),.29*math.sin(a),1.29,.19)
    melon(0,0,1.50,.21)
    n=count();melonslice(.46,.13,Matrix());group(n,T(0,0,2.08,rx=pi/2,rz=pi/4))
    tube([(0,0,1.5),(0,0,1.66)],.03,p['brass'],res=3)
    for i in range(8):a=i*pi/4+.2;oleaf((.10*math.cos(a),.10*math.sin(a),1.66),a,.25,.30,.13)
    # price flags
    for i,s in enumerate(('2','3','1','4')):
        a=-pi/2+i*pi/2 if i<2 else -pi/4+(i-2)*pi/2;n=count();tube([(0,0,0),(0,0,.24)],.009,p['brass'],res=2);slab(.22,.15,.018,.03,0,0,0,p['cream'],.005);group(count()-1,T(0,-.012,.28,rx=pi/2));text(s,.13,.012,p['flesh'],FACE(0,-.03,.28));group(n,Matrix.Rotation(a+pi/2,4,'Z')@T(0,-1.30,.56) if i<2 else Matrix.Rotation(a+pi/2,4,'Z')@T(0,-1.30,.56))
    ship('fruit',1536)

def gondola(name,kind,seed):
    p=fresh(name,seed);L=3.8;y0=.42
    box(L-.1,.8,.1,0,0,0,p['ink'],.015,seg=1);box(L,.86,.1,0,0,.09,p['green'],.02,seg=2);box(L-.2,.05,1.2,0,0,.15,p['cream'],.005,seg=1)
    zs=(.20,.58,.93)
    for s in(-1,1):
        for z in zs:
            d=.40 if z<.5 else .33;box(L-.16,d,.035,0,s*(d/2+.02),z,p['pale'],.008,seg=1);box(L-.16,.02,.07,0,s*(d+.025),z-.012,p['flesh'],.006,seg=1)
            for i in range(9):box(.1,.012,.05,-1.65+i*.41+R.uniform(-.04,.04),s*(d+.037),z-.002,p['white'],.003,seg=1)
        for k,z in enumerate(zs):
            d=.40 if z<.5 else .33;zt=z+.036;x=-L/2+.16;h=(.30,.27,.28)[k]
            while x<L/2-.2:
                kk=kind[(k+int((x+2)//.98))%len(kind)] ;col=R.choice(LAB);run=min(R.choice((3,4,4)),6)
                w={'tin':.15,'box':.17,'bottle':.13,'jar':.14,'milk':.14}[kk]
                for i in range(run):
                    if x>L/2-.2:break
                    for yy in((d-.09),(d-.24)):
                        Y=s*yy
                        if kk=='tin':
                            tin(x+.07,Y,zt,.066,.15,col)
                            if yy>d-.1 or k:tin(x+.07,Y,zt+.152,.066,.12,col) if h>.29 else None
                        elif kk=='box':carton(x+.08,Y,zt,.145,.1,h-.02*(i%2),col)
                        elif kk=='bottle':bottle(x+.06,Y,zt,.054,h,col,R.choice(LAB))
                        elif kk=='jar':jar(x+.065,Y,zt,.06,.2,col,R.choice(LAB))
                    x+=w
                x+=.05
    for s in(-1,1):  # the ends: a round-topped board with the sign
        n=count();W=.88;H=1.42;pts=[(-W/2,0),(W/2,0),(W/2,H-.3)]+[(W/2*math.cos(a),H-.3+.3*math.sin(a)) for a in np.linspace(0,pi,20)[1:-1]]+[(-W/2,H-.3)]
        extrude(pts,.06,0,0,0,p['green'],edge=.015,seg=2);extrude([(x*.84,z*.88+.09) for x,z in pts],.02,0,0,.055,p['cream'],edge=.006,seg=1);ringline([(x*.86,z*.9+.075) for x,z in pts],.01,p['brass'],0,0,.078);melonslice(.27,.04,T(0,1.10,.09));text({'gondola-a':'A','gondola-b':'B'}[name],.42,.03,p['green'],T(0,.48,.085))
        group(n,T(s*(L/2-.035),0,0,rx=pi/2,rz=s*pi/2))
    box(L-.12,.2,.05,0,0,1.33,p['wood'],.015,seg=2)
    x=-1.6
    while x<1.65:  # baskets on the top board
        n=count();lathe([(.13,0),(.17,.14),(.185,.15),(.17,.16),(.15,.12)],0,0,0,p['pale'],20)
        for j in range(5):a=j*2*pi/5;(apple if R.random()<.5 else orange)(.075*math.cos(a),.075*math.sin(a),.17,.065)
        orange(0,0,.23,.065);group(n,T(x,0,1.375));x+=1.05
    ship(name,1536)
@piece
def gondola_a():gondola('gondola-a',('box','tin','box','jar'),11)
@piece
def gondola_b():gondola('gondola-b',('bottle','jar','tin','bottle'),23)

@piece
def greens():
    p=fresh('greens');L=3.9
    for x in(-1.88,-.63,.63,1.88):
        extrude([(-.44,0),(.44,0),(.44,1.05),(.36,1.05),(-.44,.5)],.07,x-.035,0,0,p['wood'],edge=.012,seg=2);o=Item.cur.objs[-1];o.matrix_world=Item.cur.m@T(x+.035,0,0,rx=pi/2,rz=pi/2)@T(0,0,-.07)
    box(L-.05,.7,.10,0,.05,0,p['ink'],.01,seg=1);box(L-.05,.05,.32,0,-.40,.10,p['green'],.015,seg=2);box(L-.05,.05,.95,0,.41,.10,p['wood'],.015,seg=2)
    for i in range(13):box(.05,.02,.24,-1.8+i*.3,-.43,.14,p['rind'],.008,seg=1)
    kinds=['tomato','carrot','lettuce','corn','aubergine','pepper'];tilt=math.atan2(.55,.8)
    for i in range(6):
        x=-1.6+i*.64;n=count();box(.6,.84,.03,0,0,0,p['ink'],.005,seg=1)
        for s in(-1,1):box(.028,.86,.13,s*.295,0,0,p['pale'],.008,seg=1);box(.6,.028,.13,0,s*.42,0,p['pale'],.008,seg=1)
        k=kinds[i]
        if k in('tomato','pepper'):
            for a in range(5):
                for b in range(7):
                    X=-.23+a*.115;Y=-.34+b*.113
                    if k=='tomato':apple(X,Y,.11,.062,'#e23a2c')
                    else:apple(X,Y,.11,.062,('#f6c12f','#e2452c','#5da73f')[(a+b//3)%3])
        elif k=='lettuce':
            for a in range(2):
                for b in range(3):leafball(-.14+a*.28,-.27+b*.27,.14,.135,GREENS)
        else:
            for a in range(6 if k!='aubergine' else 5):
                for b in range(2):
                    X=-.23+a*(.092 if k!='aubergine' else .115);Y=-.2+b*.4;m=count()
                    if k=='carrot':lathe([(.004,-.16),(.02,-.09),(.038,.08),(.036,.11),(.01,.125)],0,0,0,c_('#f07a22'),12);[oleaf((0,0,.12),j*2.1,1.2,.13,.05,rib=False) for j in range(3)]
                    if k=='corn':sph(.042,.042,.16,0,0,0,mat('corn','#f8c93a',.4,bump=1,scale=130),12,10);[oleaf((0,0,-.14),j*pi+.5,1.25,.2,.09,'#5e9c3f','#b9dc74',rib=False) for j in range(2)]
                    if k=='aubergine':sph(.052,.052,.13,0,0,0,c_('#4a2160',.2),16,10);lathe([(.05,.09),(.02,.14),(.012,.18)],0,0,0,c_('#5b8c3a'),10)
                    group(m,T(X,Y,.10,rx=pi/2+R.uniform(-.1,.1),rz=R.uniform(-.12,.12)))
        group(n,T(x,.0,.70,rx=tilt))
        n=count();slab(.24,.13,.015,.02,0,0,0,p['cream'],.004);group(n,FACE(x,-.44,.50));text('%d'%(1+(i*3)%5),.11,.01,p['flesh'],FACE(x,-.462,.50))
    ship('greens',1536)
for f in P:
    if want is None or f.__name__.replace('_','-') in want:f()
