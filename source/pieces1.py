from market import *
want=sys.argv[-1].split(',') if not sys.argv[-1].endswith('.py') else None
P=[]
def piece(f):P.append(f);return f

TITLE={'gondola-a':('1',('Cereal','Tins','Jam'),'OFFER'),'gondola-b':('2',('Drinks','Sauces','Oil'),'OFFER'),'gondola-c':('3',('Household','Pet food','Paper'),'2 FOR 1')}
def gondola(name,kind,seed):
    p=fresh(name,seed);L=3.8;y0=.42
    box(L-.1,.8,.1,0,0,0,p['ink'],.015,seg=1);box(L,.86,.1,0,0,.09,p['cream'],.02,seg=2);box(L-.2,.05,1.2,0,0,.15,p['cream'],.005,seg=1)
    zs=(.20,.58,.93)
    for s in(-1,1):
        for z in zs:
            d=.40 if z<.5 else .33;box(L-.16,d,.035,0,s*(d/2+.02),z,p['pale'],.008,seg=1);box(L-.16,.02,.07,0,s*(d+.025),z-.012,p['steel'],.006,seg=1)
            for i in range(9):box(.1,.012,.05,-1.65+i*.41+R.uniform(-.04,.04),s*(d+.037),z-.002,mat('tag','#ffd83a',.5) if i%4==1 else p['white'],.003,seg=1)
        for k,z in enumerate(zs):
            d=.40 if z<.5 else .33;zt=z+.036;x=-L/2+.16;h=(.30,.27,.28)[k]
            while x<L/2-.2:
                kk=kind[(k+int((x+2)//.98))%len(kind)] ;col=R.choice(LAB);run=R.choice((3,4,4))
                w={'tin':.15,'box':.17,'bottle':.13,'jar':.14,'milk':.14,'soap':.17,'roll':.25}[kk]
                for i in range(run):
                    if x>L/2-.2:break
                    for yy in((d-.09),(d-.24)):
                        Y=s*yy
                        if kk=='tin':
                            tin(x+.07,Y,zt,.066,.15,col)
                            if yy>d-.1 or k:tin(x+.07,Y,zt+.152,.066,.12,col) if h>.29 else None
                        elif kk=='box':carton(x+.08,Y,zt,.145,.1,h-.02*(i%2),col)
                        elif kk=='soap':
                            box(.14,.10,.19,x+.07,Y,zt,c_(col),.03,seg=2);lathe([(.03,0),(.03,.05)],x+.045,Y,zt+.19,c_('#fbf3df'),12);box(.085,.004,.09,x+.07,Y+s*.051,zt+.05,c_('#f4d35e'),.001,seg=1)
                        elif kk=='roll':
                            if yy>d-.1:box(.235,.2,h-.03,x+.12,Y-s*.05,zt,c_('#f4f7fa'),.035,seg=2);box(.238,.203,.09,x+.12,Y-s*.05,zt+.08,c_(col),.03,seg=1)
                        elif kk=='bottle':bottle(x+.06,Y,zt,.054,h,col,R.choice(LAB))
                        elif kk=='jar':jar(x+.065,Y,zt,.06,.2,col,R.choice(LAB))
                    x+=w
                x+=.05
    for s in(-1,1):  # steel ends, with a stack of offers on hooks and a yellow price card
        box(.05,.84,1.34,s*(L/2-.03),0,.02,p['cream'],.015,seg=2);box(.02,.80,.16,s*(L/2+.0),0,1.16,p['flesh'],.006,seg=1)
        for k,z in enumerate((.18,.52,.86)):
            box(.05,.74,.03,s*(L/2+.015),0,z,p['steel'],.005,seg=1);col=R.choice(LAB)
            for j in range(6):n=count();carton(0,0,0,.105,.05,.24,col);group(n,T(s*(L/2+.03),-.3+j*.12,z+.03,rz=s*pi/2))
    text(TITLE[name][2],.13,.012,p['white'],T(L/2+.018,0,1.24,rx=pi/2,rz=pi/2))
    box(L-.12,.12,.04,0,0,1.33,p['cream'],.01,seg=1)
    # the aisle sign on two posts, to be read from both sides
    no,words,_=TITLE[name]
    for s in(-1,1):tube([(s*.62,0,1.34),(s*.62,0,1.98)],.018,p['steel'],res=2)
    slab(1.62,.06,.46,.02,0,0,1.72,p['green'],.012)
    for s in(-1,1):
        n=count();box(.36,.012,.36,-.58,-.035,1.77,p['white'],.004,seg=1);text(no,.34,.012,p['green'],FACE(-.58,-.046,1.95))
        for i,w in enumerate(words):text(w,.135,.012,p['white'],FACE(-.32,-.038,2.07-i*.125),align='LEFT')
        group(n,T(rz=0 if s<0 else pi))
    ship(name,1536)
@piece
def gondola_a():gondola('gondola-a',('box','tin','box','jar'),11)
@piece
def gondola_b():gondola('gondola-b',('bottle','jar','tin','bottle'),23)

@piece
def gondola_c():gondola('gondola-c',('roll','soap','tin','soap','box'),31)

def produce(name,kinds):
    p=fresh(name);L=3.9
    for x in(-1.88,-.63,.63,1.88):
        extrude([(-.44,0),(.44,0),(.44,1.05),(.36,1.05),(-.44,.5)],.07,x-.035,0,0,p['ink'],edge=.012,seg=2);o=Item.cur.objs[-1];o.matrix_world=Item.cur.m@T(x+.035,0,0,rx=pi/2,rz=pi/2)@T(0,0,-.07)
    box(L-.05,.7,.10,0,.05,0,p['ink'],.01,seg=1);box(L-.05,.05,.32,0,-.40,.10,p['green'],.015,seg=2);box(L-.05,.05,.95,0,.41,.10,p['ink'],.015,seg=2)
    box(L-.3,.012,.13,0,-.428,.17,p['white'],.004,seg=1);text('FRESH FRUIT' if name=='fruitstand' else 'VEGETABLES',.12,.01,p['green'],FACE(0,-.437,.235))
    tilt=math.atan2(.55,.8)
    for i in range(6):
        x=-1.6+i*.64;n=count();box(.6,.84,.03,0,0,0,p['ink'],.005,seg=1)
        for s in(-1,1):box(.028,.86,.13,s*.295,0,0,p['green'],.008,seg=1);box(.6,.028,.13,0,s*.42,0,p['green'],.008,seg=1)
        k=kinds[i]
        if k in('apple','green','orange','plum','lemon','peach'):
            for a in range(4):
                for b in range(6):
                    X=-.205+a*.137;Y=-.34+b*.136;Z=.12
                    if k=='lemon':lemon(X,Y,Z,.058)
                    elif k in('orange','peach'):orange(X,Y,Z,.068,'#f58a1f' if k=='orange' else '#f7a04a')
                    else:apple(X,Y,Z,.068,{'apple':'#d42a2a','green':'#86c23a','plum':'#5b2a72'}[k])
        elif k in('tomato','pepper'):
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
    ship(name,1536)
@piece
def greens():produce('greens',['tomato','carrot','lettuce','corn','aubergine','pepper'])
@piece
def fruitstand():produce('fruitstand',['apple','orange','green','lemon','plum','peach'])
for f in P:
    if want is None or f.__name__.replace('_','-') in want:f()
