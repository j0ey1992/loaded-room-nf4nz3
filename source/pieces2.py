from market import *
want=sys.argv[-1].split(',') if not sys.argv[-1].endswith('.py') else None
P=[]
def piece(f):P.append(f);return f

def till(name,no,seed):
    p=fresh(name,seed);grey=mat('belt','#2b2f38',.6,bump=.6,scale=120)
    slab(2.84,.72,.10,.12,0,0,0,p['ink'],.01);slab(2.92,.80,.56,.2,0,0,.09,p['cream'],.03);slab(2.94,.82,.09,.2,0,0,.09,p['green'],.02)
    for i in range(24):  # upright ribs on the front, the hotel's own trick against bare boxes
        x=-1.2+i*.104
        for s in(-1,1):box(.05,.025,.38,x,s*.402,.22,p['rind'] if i%6==0 else p['green'],.01,seg=1)
    ringline(outline(2.94,.82,.2,8)[::4],.014,p['brass'],0,0,.645);slab(2.96,.84,.06,.21,0,0,.65,p['wood'],.02)
    slab(1.62,.52,.03,.05,-.58,.02,.705,grey,.01)
    for i in range(13):box(.006,.5,.004,-1.34+i*.127,.02,.735,p['rubber'],0)
    for s in(-1,1):tube([(-1.4,.02+s*.28,.735),(.24,.02+s*.28,.735)],.018,p['steel'],res=2)
    slab(.42,.5,.02,.04,.52,.0,.71,p['steel'],.006);slab(.3,.34,.012,.03,.52,0,.73,mat('scan','#12343a',.12),.004);box(.012,.3,.006,.52,0,.741,mat('red','#ff5145',emit=1.6),0)
    # till, screen and card reader
    n=count();box(.05,.05,.26,0,0,0,p['ink'],.01,seg=1);box(.40,.05,.27,0,-.02,.22,p['ink'],.025,seg=2,rx=-.16);box(.34,.01,.21,0,-.052,.25,mat('scr'+name,'#7fe3c0',emit=.9),.004,seg=1,rx=-.16)
    for i in range(3):box(.2-.04*i,.008,.022,-.04,-.062+.008*i,.41-.05*i,p['green'],0,rx=-.16)
    group(n,T(.62,.30,.71,rz=.5))
    n=count();box(.12,.17,.05,0,0,0,p['ink'],.015,seg=1);box(.08,.05,.006,0,.04,.05,p['cool'],.002,seg=1)
    for i in range(6):box(.018,.018,.008,-.028+.028*(i%3),-.02-.03*(i//3),.05,p['cream'],.002,seg=1)
    group(n,T(.5,-.33,.715,rx=.35))
    # what somebody is buying
    if no==1:
        melon(-1.05,.02,.87,.15);bottle(-.75,.12,.738,.05,.30,'#58a55c');carton(-.52,-.02,.738,.2,.11,.27,'#e8503f');loaf(-.18,.02,.738,.34,.16,.13,.7);tin(-.78,-.12,.738,.06,.14,'#f2a63a')
    else:
        leafball(-1.1,.05,.86,.13,GREENS);[orange(-.83+.12*(i%2),-.08+.14*(i//2),.80,.065) for i in range(4)];jar(-.5,.1,.738,.075,.2,'#e09a2c','#2f8f7a');tin(-.5,-.12,.738,.07,.15,'#8a4fa3');carton(-.22,.03,.738,.13,.13,.30,'#fbf3df','#3c6fb4')
    # paper bag at the end
    n=count();bag=mat('bag','#c9985e',.85,bump=.3,scale=50);V=[];w,d,h=.15,.11,.36
    for z,q in((0,1),(h,1.08)):
        for x,y in((-w*q,-d*q),(w*q,-d*q),(w*q,d*q),(-w*q,d*q)):V.append((x,y,z))
    o=add(mesh(V,[(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]),bag,smooth=False);o.modifiers.new('s','SOLIDIFY').thickness=.012;melonslice(.09,.01,FACE(0,-d*1.05,.2));loaf(-.05,.02,.27,.4,.09,.09);Item.cur.objs[-1]
    bottle(.08,.02,.12,.045,.33,'#8a4fa3');leafball(.02,-.02,.38,.08,GREENS,L=(.07,.12));group(n,T(1.12,0,.71,rz=-.2))
    # the number on its pole, lit
    lathe([(.09,0),(.09,.03),(.035,.05),(.028,.07)],-1.33,.33,.705,p['brass'],20);tube([(-1.33,.33,.75),(-1.33,.33,1.5)],.022,p['brass'],res=3)
    n=count();disc(.21,.10,0,0,-.05,p['green'],.02,seg=40);
    for s in(1,-1):
        k=count();disc(.17,.02,0,0,.045,p['glow'],.006,seg=40);text(str(no),.26,.02,p['flesh'],T(0,0,.075));group(k,T() if s>0 else Matrix.Rotation(pi,4,'Y'))
    ring=[(.21*math.cos(a),.21*math.sin(a),0) for a in np.linspace(0,2*pi,40)[:-1]];tube(ring,.018,p['brass'],closed=True,mw=T(0,0,.05),res=2);group(n,T(-1.33,.33,1.68,rx=pi/2,rz=pi/4))
    ship(name,1536)
@piece
def till_1():till('till-1',1,3)
@piece
def till_2():till('till-2',2,5)

@piece
def bakery():
    p=fresh('bakery',4);L=3.92;glass=mat('glass','#d8f1f0',.05,trans=.84)
    slab(L-.08,.72,.10,.06,0,0,0,p['ink'],.01);slab(L,.8,.42,.08,0,0,.09,p['wood'],.02)
    for i in range(20):box(.12,.03,.30,-1.8+i*.1895,-.402,.15,p['flesh'] if i%2 else p['cream'],.01,seg=1)
    for i in range(4):
        box(.03,.12,.30,L/2,-.27+i*.18,.15,p['flesh'] if i%2 else p['cream'],.01,seg=1)
    ringline(outline(L+.01,.81,.08,8)[::6],.016,p['brass'],0,0,.50);slab(L-.04,.76,.03,.06,0,0,.51,p['white'],.01)
    for z in(.54,.80):
        if z>.6:box(L-.2,.40,.015,0,.10,z-.015,mat('gs','#dff3f0',.08,trans=.55),.003,seg=1)
    # goods under the glass
    x=-1.72;k=0
    while x<1.75:
        t=k%6
        if t==0:[loaf(x+.12*j,-.12+.02*j,.545,.36,.13,.12,1.2) for j in range(3)];x+=.5
        elif t==1:  # a cake with cream and berries
            lathe([(.17,0),(.175,.02),(.175,.13),(.16,.15),(0.001,.15)],x+.1,-.12,.56,c_('#f7b9c0'),28);disc(.20,.015,x+.1,-.12,.545,p['white'],.004,seg=28);[sph(.028,.028,.028,x+.1+.125*math.cos(a),-.12+.125*math.sin(a),.725,c_('#c4212f',.2),10,6) for a in np.linspace(0,2*pi,9)[:-1]];x+=.46
        elif t==2:  # rings with icing
            for j in range(4):
                X=x+.18*(j%2);Y=-.24+.19*(j//2);c=('#f08a9c','#7a4326','#f4d35e','#7cc46a')[j]
                tube([(X+.055*math.cos(a),Y+.055*math.sin(a),.575) for a in np.linspace(0,2*pi,18)[:-1]],.035,c_('#d8994e'),closed=True,res=3);tube([(X+.055*math.cos(a),Y+.055*math.sin(a),.589) for a in np.linspace(0,2*pi,18)[:-1]],.031,c_(c,.25),closed=True,res=3)
            x+=.42
        elif t==3:[ [sph(.075,.075,.06,x+.16*a,-.26+.16*b,.585,mat('bun','#dd9544',.4,coat=.3),14,8),sph(.045,.045,.03,x+.16*a,-.26+.16*b,.63,c_('#8fd07a',.3),12,6)] for a in range(3) for b in range(2)];x+=.52
        elif t==4:  # a pie with a lattice
            lathe([(.13,0),(.18,.07),(.185,.08),(.16,.085)],x+.1,-.12,.545,p['pale'],24);disc(.155,.02,x+.1,-.12,.61,c_('#c23b3b',.25),.004,seg=24);[box(.31,.022,.012,x+.1,-.12+j*.07,.628,mat('crust2','#d99a4e',.6),.003,seg=1) for j in(-1,0,1)];[box(.022,.31,.012,x+.1+j*.07,-.12,.632,M['crust2'],.003,seg=1) for j in(-1,0,1)];x+=.44
        else:[loaf(x+.02+.02*j,-.23+.12*j,.545,.34,.1,.1,.1,'#a9602c') for j in range(3)];x+=.42
        k+=1
    x=-1.7
    while x<1.7:
        for j in(0,1):(sph(.07,.07,.055,x,.04+.15*j,.835,mat('bun2',R.choice(('#dd9544',)),.4,coat=.3),14,8) if int(x*3+9)%3 else loaf(x,.04+.15*j,.80,.17,.10,.09,.2))
        x+=.19
    # curved glass: a front pane that leans back and a top
    for i in range(6):
        a0=i/6*pi/2;a1=(i+1)/6*pi/2;q=lambda a:(-.36+.22*(1-math.cos(a)),.80+.22*math.sin(a))
        (y0,z0),(y1,z1)=q(a0),q(a1);add(mesh([(-L/2+.05,y0,z0),(L/2-.05,y0,z0),(L/2-.05,y1,z1),(-L/2+.05,y1,z1)],[(0,1,2,3)]),glass)
    add(mesh([(-L/2+.05,-.36,.54),(L/2-.05,-.36,.54),(L/2-.05,-.36,.80),(-L/2+.05,-.36,.80)],[(0,1,2,3)]),glass)
    for s in(-1,1):
        tube([(s*(L/2-.04),-.36,.52),(s*(L/2-.04),-.36,.80)]+[(s*(L/2-.04),-.36+.22*(1-math.cos(a)),.80+.22*math.sin(a)) for a in np.linspace(0,pi/2,8)]+[(s*(L/2-.04),.36,1.02)],.018,p['brass'],res=3)
    box(L,.46,.045,0,.14,1.02,p['wood'],.015,seg=2);tube([(-L/2+.05,-.13,1.035),(L/2-.05,-.13,1.035)],.016,p['brass'],res=3);tube([(-L/2+.1,-.30,.985),(L/2-.1,-.30,.985)],.0001,p['glow'],res=1)
    # on top: a cake stand with a glass bell, a stack of bread and a little bell
    lathe([(.10,0),(.10,.015),(.025,.03),(.02,.14),(.17,.16),(.175,.175)],-1.2,.14,1.065,p['brass'],28);lathe([(.12,0),(.125,.10),(.001,.11)],-1.2,.14,1.24,c_('#7a4326',.3),24);[sph(.025,.025,.025,-1.2+.08*math.cos(a),.14+.08*math.sin(a),1.365,c_('#f6e7c6'),8,6) for a in np.linspace(0,2*pi,7)[:-1]]
    n=count();lathe([(.13,0),(.2,.1),(.21,.115),(.17,.1)],0,0,0,p['pale'],22);[loaf(-.03+.05*j,-.06+.05*j,.10+.03*(j%2),.38,.1,.1,.6+.35*j) for j in range(4)];group(n,T(1.25,.14,1.065))
    lathe([(.07,0),(.07,.012),(.06,.02),(.055,.05),(.02,.075),(.012,.095)],.35,.1,1.065,p['brass'],22)
    ship('bakery',1536)

@piece
def freezer():
    p=fresh('freezer',9);L=2.9
    slab(L-.1,.76,.08,.1,0,0,0,p['ink'],.01);slab(L,.86,.56,.13,0,0,.07,p['white'],.03);slab(L+.012,.872,.13,.135,0,0,.12,mat('teal','#2f9c97',.3,coat=.5),.02);ringline(outline(L+.012,.872,.135,8)[::4],.012,p['brass'],0,0,.255)
    for i in range(5):  # painted ice lollies on the front
        n=count();c=('#ee5145','#f4d35e','#7cc46a','#8a4fa3','#f58a1f')[i];extrude([(x*.9,z) for x,z in outline(.13,.22,.06,5)[::3]],.03,0,.05,0,c_(c),edge=.006,seg=1);box(.03,.02,.08,0,-.12,.0,p['pale'],.004,seg=1);group(n,FACE(-1.1+i*.55,-.432,.43)@T(0,0,0,rz=.18*(-1)**i))
    slab(L-.02,.84,.07,.13,0,0,.62,p['steel'],.015);box(L-.24,.62,.03,0,0,.665,mat('frost','#d9f4fb',.6),0);
    for i in range(1,4):box(.03,.62,.05,-L/2+.12+i*(L-.24)/4,0,.67,p['white'],.006,seg=1)
    for i in range(4):
        x0=-L/2+.12+(i+.5)*(L-.24)/4
        for a in range(3):
            for b in range(4):
                X=x0-.2+a*.2;Y=-.22+b*.147
                if i==0:lathe([(.06,0),(.075,.075),(.08,.08),(.08,.095)],X,Y,.69,c_(('#ee5145','#7cc46a','#f4d35e')[(a+b)%3]),16)
                elif i==1:box(.15,.10,.06,X,Y,.69,c_(('#8a4fa3','#f08a9c')[(a+b)%2]),.015,seg=1);box(.07,.102,.063,X,Y,.689,c_('#fbf3df'),.005,seg=1)
                elif i==2:lathe([(.012,0),(.05,.10)],X,Y,.68,p['pale'],12);sph(.052,.052,.05,X,Y,.80,c_(('#fbe3b8','#f08a9c','#a7dd8b')[(a*2+b)%3],.4),14,8)
                else:box(.17,.12,.07,X,Y,.69,c_(('#3c6fb4','#2f8f7a','#f2a63a')[(a+2*b)%3]),.02,seg=1);sph(.03,.03,.012,X,Y,.762,c_('#fbf3df'),12,5)
    gl=mat('glass2','#c9eef5',.05,trans=.86)
    for s in(-1,1):n=count();box(L/2-.10,.70,.012,0,0,0,gl,.003,seg=1);[box(L/2-.10,.03,.03,0,q*.34,-.005,p['steel'],.006,seg=1) for q in(-1,1)];tube([(.0,-.28,.03),(.0,-.28,.05),(.22,-.28,.05),(.22,-.28,.03)],.012,p['brass'],res=2);group(n,T(s*(L/4-.02),0,.86 if s<0 else .885))
    slab(L-.0,.86,.02,.13,0,0,.69,p['steel'],.005) if 0 else None
    for s in(-1,1):
        box(L,.05,.21,0,s*.405,.68,p['white'],.02,seg=2);box(.05,.80,.21,s*(L/2-.025),0,.68,p['white'],.02,seg=2);tube([(-L/2+.05,s*.41,.895),(L/2-.05,s*.41,.895)],.014,p['brass'],res=2)
    ship('freezer',1536)
for f in P:
    if want is None or f.__name__.replace('_','-') in want:f()
