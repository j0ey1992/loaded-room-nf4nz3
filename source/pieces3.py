from market import *
import parts
_petal=parts.petal
def _light(*a,**k):
    return _petal(*a[:11],nu=3,nv=2)
parts.petal=_light
want=sys.argv[-1].split(',') if not sys.argv[-1].endswith('.py') else None
P=[]
def piece(f):P.append(f);return f
def melontop(r,z,p,t=.11):
    "A round cushion like half a melon seen from above: coral velvet, a pale ring, a green rind."
    lathe([(r*.9,0),(r,.02),(r*1.02,t*.5),(r*.99,t*.85),(r*.95,t*.95)],0,0,z,mat('rindv','#2f7d4a',.55,sheen=.3,bump=.2),40);lathe([(r*.96,t*.5),(r*.96,t*.93),(r*.9,t*1.02),(r*.86,t*1.02)],0,0,z,mat('creamv','#e9efc0',.6),40,cap=False);lathe([(r*.88,t*.6),(r*.88,t),(r*.8,t*1.13),(r*.4,t*1.2),(.001,t*1.16)],0,0,z,mat('fleshv','#ec5348',.62,sheen=.35,bump=.2,scale=120),40,cap=False)
    for i in range(8):a=i*pi/4;o=sph(.012,.02,.008,r*.58*math.cos(a),r*.58*math.sin(a),z+t*1.18,p['ink'],8,5,Matrix.Rotation(a-pi/2,4,'Z'))
@piece
def stool():
    p=fresh('stool');lathe([(.27,0),(.28,.02),(.27,.045),(.2,.07),(.07,.10),(.045,.14),(.04,.30),(.065,.33),(.04,.36),(.045,.44),(.16,.485)],0,0,0,p['brass'],36);lathe([(.285,0),(.285,.02)],0,0,0,p['ink'],36);loop(.17,.22,p['brass'],.016,n=33);[tube([(0,0,.22),(.17*math.cos(a),.17*math.sin(a),.22)],.012,p['brass'],res=2) for a in(.8,.8+2*pi/3,.8+4*pi/3)];melontop(.33,.47,p)
    ship('stool',768)
@piece
def table():
    p=fresh('table');lathe([(.29,0),(.30,.02),(.28,.05),(.10,.09),(.055,.15),(.05,.50),(.12,.57),(.2,.585)],0,0,0,p['green'],40);loop(.295,.03,p['brass'],.014,n=41);loop(.056,.30,p['brass'],.012,n=25)
    marble=mat('marb','#f5efe2',.16,kind='marble',color2='#b9a893',coat=.5);disc(.44,.05,0,0,.585,marble,.018,seg=56);loop(.442,.61,p['brass'],.014,n=57)
    # two cups, a slice of melon on a plate
    disc(.11,.012,-.14,-.12,.636,p['white'],.004,seg=24);lathe([(.035,0),(.06,.03),(.066,.08),(.06,.08),(.055,.05)],-.14,-.12,.648,p['white'],24,cap=False);disc(.058,.004,-.14,-.12,.715,c_('#6b3a1e',.2),.001,seg=20);tube([(-.075,-.12,.71),(-.045,-.12,.70),(-.05,-.12,.675),(-.08,-.12,.665)],.009,p['white'],res=2)
    disc(.15,.014,.16,.06,.636,c_('#2f8f7a',.25),.005,seg=28);n=count();melonslice(.15,.055,Matrix());group(n,T(.16,.06,.66+.13,rx=pi/2-.35,rz=pi/4))
    lathe([(.03,0),(.045,.03),(.02,.09),(.028,.11)],-.12,.2,.636,c_('#ee5145',.2),18);V,F,C=[],[],[];[blossom(V,F,C,T(-.12+x,.2+y,.82+z,rx=x*6,ry=y*6),.055,'#f4a6b4','#fff0ee') for x,y,z in((-.05,0,0),(.05,.02,.02),(0,-.04,.05))];coloured(V,F,C,mat('leaf',rough=.55,attr=True));[tube([(-.12,.2,.72),(-.12+x,.2+y,.82+z)],.006,p['rind'],res=1) for x,y,z in((-.05,0,0),(.05,.02,.02),(0,-.04,.05))]
    ship('table',768)
@piece
def bench():
    p=fresh('bench');W=2.92;vel=mat('velvet','#ec5348',.62,sheen=.4,bump=.2,scale=130);deep=mat('velvet2','#1f6a4e',.6,sheen=.3,bump=.2,scale=130)
    slab(W-.14,.62,.12,.06,0,.0,0,p['ink'],.01);slab(W-.02,.74,.22,.08,0,-.01,.10,p['wood'],.025);tube([(-W/2+.05,-.385,.21),(W/2-.05,-.385,.21)],.014,p['brass'],res=2)
    for i in range(3):pad(.93,.70,.19,.08,-.955+i*.955,-.05,.415,vel,crown=.03,piping=p['cream'],rings=12)
    n=count();box(W-.02,.13,.78,0,.36,.10,p['green'],.05,seg=3)
    for i in range(3):  # each back is half a melon, standing up
        x=-.955+i*.955;k=count();PP=[(-.45,0),(.45,0)]+[(.45*math.cos(a),.18+.42*math.sin(a)) for a in np.linspace(0,pi,24)]
        extrude(PP,.10,0,0,-.05,deep,edge=.03,seg=3);extrude([(x_*.88,z*.88+.035) for x_,z in PP],.06,0,0,.03,mat('creamv','#e9efc0',.6),edge=.02,seg=2);extrude([(x_*.80,z*.80+.06) for x_,z in PP],.07,0,0,.045,vel,edge=.028,seg=3)
        [sph(.018,.032,.012,.24*math.cos(a),.18+.21*math.sin(a),.117,p['ink'],8,5,Matrix.Rotation(a-pi/2,4,'Z')) for a in np.linspace(.35,pi-.35,5)];group(k,T(x,.27,.50,rx=pi/2-.10))
    layer(n,'LS_SeatBack')
    for s,nm in((-1,'LS_SeatLeft'),(1,'LS_SeatRight')):n=count();slab(.09,.70,.50,.04,s*(W/2-.045),-.01,.14,p['green'],.03);slab(.11,.72,.05,.05,s*(W/2-.05),-.01,.63,p['wood'],.02);layer(n,nm)
    ship('bench',1536,groups=('LS_SeatBack','LS_SeatLeft','LS_SeatRight','LS_front'))
def wheels(p,xs,ys,r=.055):
    for x in xs:
        for y in ys:
            o=lathe([(r*.5,-.022),(r,-.018),(r,.018),(r*.5,.022)],0,0,0,p['rubber'],18);o.matrix_world=Item.cur.m@T(x,y,r,ry=pi/2);box(.05,.05,.05,x,y,r*1.5,p['steel'],.008,seg=1)
def trolley(p,y=0,seat=False,handle='#ee5145'):
    wire=mat('chrome','#cfd8de',.22,metal=.75);t=.0125;z0,z1=.36,.86
    def side(s,a,b):  # one side wall between two corners
        n=9 if abs(b[1]-a[1])+abs(b[0]-a[0])>.6 else 7
        for i in range(n+1):
            u=i/n;x=a[0]+(b[0]-a[0])*u;Y=a[1]+(b[1]-a[1])*u;tube([(x*.88,Y*.90,z0),(x,Y,z1)],t*.8,wire,res=1)
        for v,q in((0,1),(.33,1),(.66,1),(1,1.7)):f=.88+.12*v;g=.9+.1*v;z=z0+(z1-z0)*v;tube([(a[0]*f,a[1]*g,z),(b[0]*f,b[1]*g,z)],t*q,wire,res=2)
    n0=count();X,F_,B=.37,-.42,.36
    for i in range(8):x=-.32+i*.64/7;tube([(x,F_*.9,z0),(x,B*.9,z0)],t*.8,wire,res=1)
    tube([(-.30,F_*.85,.12),(-.30,B*.95,.12),(.30,B*.95,.12),(.30,F_*.85,.12)],.02,p['steel'],closed=True,res=2);[tube([(s*.30,B*.95,.12),(s*.33,B*.95,z1)],.02,p['steel'],res=2) for s in(-1,1)];[tube([(s*.30,F_*.85,.12),(s*.28,-.05,z0)],.016,p['steel'],res=2) for s in(-1,1)]
    wheels(p,(-.29,.29),(F_*.82,B*.9))
    if seat:
        pad(.62,.62,.16,.08,0,-.03,.43,mat('velvet','#1f7a5a',.6,sheen=.4,bump=.2,scale=130),crown=.03,piping=p['cream'],rings=12)
    n=count();side(0,(-X,B),(X,B));tube([(-X-.01,B,z1),(-X-.01,B+.08,z1+.12)],.02,p['steel'],res=2);tube([(X+.01,B,z1),(X+.01,B+.08,z1+.12)],.02,p['steel'],res=2);tube([(-X-.03,B+.08,z1+.12),(X+.03,B+.08,z1+.12)],.034,c_(handle,.35),res=4)
    if seat:pad(.60,.42,.14,.08,0,B-.10,.70,mat('velvet','#1f7a5a'),crown=.03,piping=p['cream'],rings=12,rx=pi/2-.1);layer(n,'LS_SeatBack')
    n=count();side(0,(-X,F_),(-X,B));seat and layer(n,'LS_SeatLeft')
    n=count();side(0,(X,F_),(X,B));seat and layer(n,'LS_SeatRight')
    n=count();side(0,(-X,F_),(X,F_));k=count();slab(.34,.17,.02,.04,0,0,0,p['cream'],.006);melonslice(.08,.02,T(0,.035,.03));group(k,FACE(0,F_*.97-.02,.64));seat and layer(n,'LS_front')
    if y:group(n0,T(0,y,0))
@piece
def cart():
    p=fresh('cart');trolley(p,seat=True);ship('cart',1024,groups=('LS_SeatBack','LS_SeatLeft','LS_SeatRight','LS_front'))
@piece
def trolleys():
    p=fresh('trolleys')
    for i,y in enumerate(np.linspace(-.92,.78,6)):trolley(p,y=y or .001,handle=('#ee5145','#7cc46a','#f4d35e')[i%3])
    for s in(-1,1):tube([(s*.45,-1.3,.03),(s*.45,1.3,.03)],.028,p['brass'],res=3);[tube([(s*.45,q*1.3,0),(s*.45,q*1.3,.55)],.028,p['brass'],res=3) for q in(-1,1)];[ball(.045,s*.45,q*1.3,.58,p['flesh']) for q in(-1,1)]
    ship('trolleys',1536)
@piece
def flowers():
    p=fresh('flowers',6);W=1.9
    for y,z,h in((-.27,0,.16),(.06,0,.38),(.34,0,.60)):box(W,.30,h,0,y,z,p['wood'],.015,seg=2);box(W-.02,.016,.03,0,y-.152,h-.045,p['brass'],.005,seg=1)
    cols=(('#c81f4a','#ff5c80'),('#e88a10','#ffc53a'),('#7a35b8','#b97af2'),('#f3e2cf','#fffaf0'),('#d93226','#ff7a5a'),('#ee5f86','#ffb3c6'),('#f0b91e','#ffe45c'),('#3f57c8','#8ea6ff'))
    V,F,C=[],[],[];i=0
    for y,z in((-.28,.16),(.05,.38),(.34,.60)):
        for j in range(4):
            x=-.69+j*.46+(.0 if i%8<4 else .0);n=count();lathe([(.105,0),(.13,.16),(.142,.24),(.15,.25),(.14,.26),(.12,.2)],x,y,z,c_(('#8fb8b0','#e9d9b8','#2f8f7a','#b9c3cc')[(i*3+j)%4],.35),22);loop(.128,z+.13,p['brass'],.007,x=x,y=y,n=23)
            c=cols[(i*3+1)%8];q=random.Random(i)
            for k in range(9):a=k*2.4+q.random();oleaf((x,y,z+.2),a,.75,.24,.10)
            for k in range(8):
                a=k*2.4;r=.045*math.sqrt(k)*1.05;d=Vector((math.cos(a)*r*5,math.sin(a)*r*5,1.0));M0=upon((x+r*math.cos(a)*1.1,y+r*math.sin(a)*1.1,z+.46-.25*r),d,a)
                if i%3==0:peony(V,F,C,M0,.10,(c,c,(c[1],c[1])),rings=((6,1,.18),(5,.7,.4)),seed=k)
                elif i%3==1:blossom(V,F,C,M0,.10,*c,n=6)
                else:peony(V,F,C,M0,.085,(c,),rings=((5,1,.6),(4,.7,.9)),seed=k)
            i+=1
    coloured(V,F,C,mat('petal',rough=.6,attr=True,ao=.25))
    ship('flowers',1536)
@piece
def gumball():
    p=fresh('gumball',8);red=c_('#ee5145',.25);lathe([(.24,0),(.25,.02),(.23,.06),(.10,.11),(.06,.16),(.055,.52),(.09,.57),(.2,.60),(.235,.64),(.235,.88),(.2,.93),(.17,.95)],0,0,0,red,40);[loop(r,z,p['brass'],.014,n=41) for r,z in((.248,.03),(.236,.65),(.236,.87),(.06,.36))]
    n=count();disc(.075,.03,0,0,0,p['brass'],.008,seg=24);box(.10,.022,.022,0,0,.03,p['steel'],.006,seg=1);group(n,T(0,-.235,.80,rx=pi/2));box(.10,.05,.07,0,-.225,.655,p['ink'],.012,seg=1);box(.09,.05,.012,0,-.25,.655,p['brass'],.004,seg=1)
    q=random.Random(2);cc=[c_(c,.2) for c in LAB+('#fbf3df',)];z0=1.17
    for i in range(260):
        a=i*2.39996;u=1-2*(i+.5)/260;s=math.sqrt(1-u*u);r=.215
        if u<.55:sph(.036,.036,.036,r*s*math.cos(a),r*s*math.sin(a),z0+r*u,q.choice(cc),10,6)
    for i in range(38):a=i*2.4;r=.031*math.sqrt(i);sph(.036,.036,.036,r*math.cos(a),r*math.sin(a),z0+.12+q.uniform(-.01,.012),q.choice(cc),10,6)
    lathe([(.262*math.cos(t),.262*math.sin(t)) for t in np.linspace(-1.0,1.15,18)],0,0,z0,mat('bell','#dff6ff',.04,trans=.86),40,cap=False)
    lathe([(.13,0),(.135,.03),(.09,.07),(.03,.09),(.025,.12),(.001,.135)],0,0,z0+.235,red,30);loop(.134,z0+.25,p['brass'],.012,n=33)
    ship('gumball',1024)
@piece
def tree():
    p=fresh('tree',12);lathe([(.24,0),(.26,.02),(.31,.30),(.335,.36),(.335,.42),(.30,.42),(.28,.36)],0,0,0,mat('pot','#e9dcc0',.25,coat=.5),44);[loop(r,z,p['brass'],.012,n=41) for r,z in((.264,.04),(.337,.39))]
    for i in range(8):n=count();melonslice(.075,.016,FACE(0,-.293,.24));group(n,Matrix.Rotation(i*pi/4,4,'Z'))
    disc(.29,.03,0,0,.36,mat('soil','#3a2618',.95,bump=1),.008,seg=30);bark=mat('bark','#7a5234',.8,bump=.8,scale=40);limb([(0,0,.36),(.03,.01,.65),(-.02,0,.95),(.0,0,1.25)],.045,.03,bark,res=5);limb([(0,0,.8),(.12,.05,1.0),(.2,.1,1.2)],.026,.014,bark,res=4);limb([(0,0,.85),(-.12,-.06,1.05),(-.22,-.08,1.25)],.026,.014,bark,res=4)
    V,F,C=[],[],[];q=random.Random(5);G_=(('#1f6b3a','#4fa352'),('#2a7d43','#74bf5a'),('#5aa648','#b4dd6e'))
    for x,y,z,r in((0,0,1.42,.33),(.24,.12,1.25,.24),(-.25,-.08,1.28,.25),(.06,-.24,1.24,.24),(-.05,.25,1.27,.24)):cloud(V,F,C,x,y,z,r,r*.85,G_,mat('core','#1a4a2b',.9),q,L=(.10,.16),dens=620,wide=.36)
    coloured(V,F,C,mat('leaf',rough=.42,attr=True),smooth=False)
    for x,y,z in((.30,-.18,1.18),(-.02,-.47,1.18),(.40,.05,1.36),(-.2,-.33,1.36),(.2,-.25,1.52),(.43,.24,1.14),(-.42,-.22,1.18),(.12,.1,1.74),(-.4,.12,1.42),(-.1,.47,1.3),(.22,.38,1.40)):lemon(x,y,z,.062)
    ship('tree',1024)
for f in P:
    if want is None or f.__name__.replace('_','-') in want:f()
