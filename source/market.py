"""Shared shop kit of the supermarket: colours, goods for the shelves, lettering, and the export (colours, grain and creases are painted into one picture per piece)."""
import sys,os,math
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HERE,'..','plugins/loaded-creator/skills/furniture/workshop'))
import bpy,random
from mathutils import Matrix,Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
import kit
from kit import *
from parts import *
_box=box
def box(w,d,h,x,y,z,m,r=.03,seg=4,**k):
    if seg==1 and min(w,d,h)<.13:r=0  # small things: a rounded edge could not be seen
    o=_box(w,d,h,x,y,z,m,r,seg,**k)
    if not r:o.data.shade_flat()
    return o
ROOT=os.path.join(HERE,'..');FONT='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
G='#16894a';RIND='#dfe5e6';FLESH='#e23b35';CREAM='#f3f5f4';BRASS='#b4bdc3';WOOD='#8a5a36';INK='#23272e'
def pal():
    return dict(green=mat('green',G,.3,coat=.6),rind=mat('rind',RIND,.4,coat=.3),flesh=mat('flesh',FLESH,.42,coat=.3),cream=mat('cream',CREAM,.38,coat=.3),brass=mat('brass',BRASS,.27,metal=.85),
      wood=mat('wood',WOOD,.45,kind='wood',coat=.2),pale=mat('pale','#eef1f1',.4,metal=.1),ink=mat('ink',INK,.45),steel=mat('steel','#b9c3cc',.3,metal=.8),white=mat('white','#fbf6ea',.4),rubber=mat('rubber','#2a2d35',.7),
      glow=mat('glow','#ffe3a8',emit=1.3),cool=mat('cool','#cdf3ff',emit=1.1))
def text(s,size,depth,m,mw,align='CENTER',font=FONT):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=size;c.extrude=depth/2;c.align_x=align;c.align_y='CENTER';c.resolution_u=3;c.bevel_depth=min(.008,depth/5);c.bevel_resolution=1;c.font=bpy.data.fonts.load(font,check_existing=True)
    o=bpy.data.objects.new('t',c);o.matrix_world=mw;return add(o,m,smooth=False)
FACE=lambda x,y,z:T(x,y,z,rx=pi/2)            # towards -Y
SIDE=lambda x,y,z:T(x,y,z,rx=pi/2,rz=pi/2)    # towards +X
def melonslice(r,th,mw,ps=None,seeds=True,a0=pi,a1=2*pi,mats=None,real=False):
    if not real:return
    """The shop's sign: a slice of melon, round side down. It lies in the plane of mw and looks along its z."""
    p=pal() if mats is None else mats;n=count()
    def sector(r0,r1,h,m):
        N=18 if r<.2 else 28;P=[(r1*math.cos(a0+(a1-a0)*i/N),r1*math.sin(a0+(a1-a0)*i/N)) for i in range(N+1)]
        if r0:P+=[(r0*math.cos(a1-(a1-a0)*i/N),r0*math.sin(a1-(a1-a0)*i/N)) for i in range(N+1)]
        o=extrude(P,h,0,0,-h/2,m,edge=0 if r<.2 else min(.012,h/4),seg=2);r<.2 and o.data.shade_flat()
    sector(0,r*.84,th,p['flesh']);sector(r*.83,r*.91,th*1.04,p['cream']);sector(r*.90,r,th*1.1,p['green'])
    if seeds:
        for q,k in((.62,5),(.34,3)):
            for i in range(k):
                a=a0+(a1-a0)*(i+.5)/k
                o=sph(1,1,1,0,0,0,p['ink'],8,5);o.matrix_world=Item.cur.m@T(r*q*math.cos(a),r*q*math.sin(a),0,rz=a-pi/2)@Matrix.Diagonal((r*.032,r*.055,th*.57,1))
    group(n,mw)
# ---- goods
LAB=('#e8503f','#f2a63a','#2f8f7a','#f4d35e','#3c6fb4','#8a4fa3','#f08a9c','#7cc46a')
def c_(h,r=.45,**k):return mat('c'+h+str(r),h,r,coat=.25,**k)
def tin(x,y,z,r,h,col,seg=10):
    lathe([(r*.96,0),(r,.006),(r,h-.006),(r*.96,h),(r*.86,h-.008)],x,y,z,mat('tinm','#cfd6da',.28,metal=.8),seg);lathe([(r*1.025,h*.13),(r*1.025,h*.87)],x,y,z,c_(col),seg,cap=False);lathe([(r*1.04,h*.36),(r*1.04,h*.62)],x,y,z,c_('#fbf3df'),seg,cap=False)
def carton(x,y,z,w,d,h,col,band='#fbf3df',rz=0):
    n=count();box(w,d,h,0,0,0,c_(col),.008,seg=1);s=-1 if y<=0 else 1
    box(w*.74,.006,h*.34,0,s*(d/2+.001),h*.42,c_(band),.002,seg=1);box(w*.5,.008,h*.1,0,s*(d/2+.002),h*.54,c_(R.choice(LAB)),.002,seg=1);disc(w*.2,.006,0,0,0,c_('#f4d35e'),.001,seg=14);o=Item.cur.objs[-1];o.matrix_world=Item.cur.m@T(0,s*(d/2+.004),h*.22,rx=pi/2);group(n,T(x,y,z,rz=rz))
def bottle(x,y,z,r,h,col,cap='#f4d35e',lab='#fbf3df',seg=10):
    lathe([(r*.9,0),(r,.01),(r,h*.55),(r*.86,h*.65),(r*.38,h*.8),(r*.36,h*.92)],x,y,z,c_(col,.18),seg);lathe([(r*.44,h*.9),(r*.44,h)],x,y,z,c_(cap),seg);lathe([(r*1.03,h*.16),(r*1.03,h*.46)],x,y,z,c_(lab),seg,cap=False)
def jar(x,y,z,r,h,col,lid='#e8503f',seg=10):
    lathe([(r*.88,0),(r,.015),(r,h*.72),(r*.84,h*.82)],x,y,z,c_(col,.15),seg);lathe([(r*.92,h*.8),(r*.94,h*.83),(r*.94,h*.98),(r*.88,h)],x,y,z,c_(lid),seg);lathe([(r*1.03,h*.2),(r*1.03,h*.55)],x,y,z,c_('#fbf3df'),seg,cap=False)
def sph(rx,ry,rz,x,y,z,m,seg=11,k=7,M=Matrix()):
    o=lathe([(max(1e-3,math.cos(t)),math.sin(t)) for t in np.linspace(-pi/2,pi/2,k)],0,0,0,m,seg,cap=False);o.matrix_world=Item.cur.m@Matrix.Translation((x,y,z))@M@Matrix.Diagonal((rx,ry,rz,1));return o
def ball(r,x,y,z,m,**k):return sph(r,r,r,x,y,z,m,18,10)
def rot():return Matrix.Rotation(R.uniform(0,6.3),4,'Z')@Matrix.Rotation(R.uniform(-.5,.5),4,'X')
def orange(x,y,z,r=.085,col='#f58a1f'):
    sph(r,r,r*.95,x,y,z,mat('peel'+col,col,.42,bump=.5,scale=90,coat=.2,vary=.05));sph(.012,.012,.006,x,y,z+r*.94,mat('stalk','#4d6b2c',.6),8,5)
def apple(x,y,z,r=.085,col='#d8322f'):
    n=count();lathe([(r*.25,-r*.78),(r*.6,-r*.8),(r*.93,-r*.3),(r,r*.2),(r*.82,r*.68),(r*.42,r*.86),(r*.12,r*.66),(.001,r*.55)],0,0,0,c_(col,.22),13);tube([(0,0,r*.55),(.008,.004,r*1.1)],.006,mat('stalk2','#5b3a20',.7),res=1);group(n,T(x,y,z,R.uniform(-.35,.35),R.uniform(-.35,.35)))
def lemon(x,y,z,r=.07,col='#fbd136'):
    n=count();lathe([(r*q,h*r) for q,h in((.02,-1.5),(.2,-1.42),(.28,-1.2),(.75,-.8),(1,-.1),(.9,.55),(.5,1.05),(.24,1.25),(.18,1.45),(.02,1.5))],0,0,0,mat('lem'+col,col,.4,bump=.4,scale=90,coat=.2),12,cap=False);group(n,T(x,y,z)@Matrix.Rotation(R.uniform(0,6.3),4,'Z')@Matrix.Rotation(pi/2-.25,4,'X'))
def stripes():
    if 'melonskin' in M:return M['melonskin']
    m=mat('melonskin','#2f7d3d',.3,coat=.4);nt=m.node_tree;n=nt.nodes;l=nt.links;tc=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Object'],s.inputs[0]);a=n.new('ShaderNodeMath');a.operation='ARCTAN2';l.new(s.outputs[1],a.inputs[0]);l.new(s.outputs[0],a.inputs[1])
    no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=5;l.new(tc.outputs['Object'],no.inputs['Vector']);b=n.new('ShaderNodeMath');b.operation='MULTIPLY_ADD';b.inputs[1].default_value=9;l.new(a.outputs[0],b.inputs[0]);q=n.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=3.2;l.new(no.outputs['Fac'],q.inputs[0]);l.new(q.outputs[0],b.inputs[2])
    c=n.new('ShaderNodeMath');c.operation='SINE';l.new(b.outputs[0],c.inputs[0]);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.40;r.color_ramp.elements[0].color=lin('#1c5a34');r.color_ramp.elements[1].position=.62;r.color_ramp.elements[1].color=lin('#93cf63');d=n.new('ShaderNodeMapRange');d.inputs[1].default_value=-1;l.new(c.outputs[0],d.inputs[0]);l.new(d.outputs[0],r.inputs[0])
    b_=n['Principled BSDF'].inputs['Base Color'];mix=b_.links[0].from_node;l.new(r.outputs[0],mix.inputs['A']) if mix.type=='MIX' else l.new(r.outputs[0],b_);return m
def melon(x,y,z,r=.2,lie=True):sph(r,r,r*1.12,x,y,z,stripes(),26,14,Matrix.Rotation(R.uniform(0,6.3),4,'Z')@Matrix.Rotation(1.2 if lie else 0,4,'X'))
def loaf(x,y,z,l,w,h,rz=0,col='#c9803a'):
    n=count();crust=mat('crust'+col,col,.55,vary=.3,scale=40,coat=.15);sph(l/2,w/2,h*.62,0,0,h*.45,crust,24,14)
    for i in range(-1,2):sph(.016,w*.32,.02,i*l*.22,0,h*.98-abs(i)*h*.07,mat('cut','#f3d49a',.8),10,6,Matrix.Rotation(.45,4,'Z'))
    group(n,T(x,y,z,rz=rz))
def leafball(x,y,z,r,cols,n=60,L=(.06,.1)):
    V,F,C=[],[],[];q=random.Random(int(x*91+y*37+z*13+5));cloud(V,F,C,x,y,z,r,r*.8,cols,c_(cols[0][0]),q,L=L,dens=800,wide=.4);coloured(V,F,C,mat('leaf',rough=.55,attr=True),smooth=False)
GREENS=(('#2f7a3c','#63b354'),('#3b8a42','#86c95c'),('#6dbb4d','#c3e67a'))
def oleaf(base,az,el,L,W,c0='#1f7a45',c1='#69c76a',rib=True):
    V,F,C=[],[],[];oval(V,F,C,base,az,el,L,W,c0,c1,mat('rib','#c9eb9a',.6) if rib else None);m=mat('leaf',rough=.45,attr=True);m.use_backface_culling=False;coloured(V,F,C,m)
# ---- export
def ship(name,size=1536,groups=None):
    """groups: name of a seat layer -> the objects in it (an object may be in two)."""
    S=bpy.context.scene;it=Item.cur;dg=bpy.context.evaluated_depsgraph_get();bpy.context.view_layer.update();dg.update();made=[];src={}
    for o in it.objs:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg);me.transform(o.matrix_world)
        n=bpy.data.objects.new(o.name,me);n['c']=[*o.matrix_world.col[0][:],*o.matrix_world.col[1][:]] ;S.collection.objects.link(n);made.append(n);src[o]=n
    # keep each part's own coordinates for grain: bake on the originals' space through a stored attribute
    for o,n in src.items():
        inv=o.matrix_world.inverted();a=n.data.attributes.new('loc','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.array([inv@v.co for v in n.data.vertices],dtype=np.float32).ravel())
    for o in it.objs:bpy.data.objects.remove(o,do_unlink=True)
    order=['']+list(groups or {})
    see=lambda n:n.material_slots and n.material_slots[0].material.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value<.99
    order.append('glass');piles={k:[n for i,n in enumerate(made) if ('glass' if see(n) else LAY.get(i,[''])[0])==k] for k in order}
    for m in list(bpy.data.materials):
        if not m.use_nodes:continue
        nt=m.node_tree
        for t in [q for q in nt.nodes if q.type=='TEX_COORD']:
            a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='loc'
            for l in list(t.outputs['Object'].links):nt.links.new(a.outputs['Vector'],l.to_socket)
    bpy.ops.object.select_all(action='DESELECT')
    # one object per layer, all sharing the picture
    J=[]
    for k in order:
        os_=piles[k]
        if not os_:continue
        bpy.ops.object.select_all(action='DESELECT')
        for o in os_:o.select_set(True)
        bpy.context.view_layer.objects.active=os_[0]
        if len(os_)>1:bpy.ops.object.join()
        j=bpy.context.view_layer.objects.active;j.name=k or 'body';J.append(j)
    cull(J)
    bpy.ops.object.select_all(action='DESELECT')
    for j in J:
        while j.data.uv_layers:j.data.uv_layers.remove(j.data.uv_layers[0])
        j.data.uv_layers.new(name='uv');j.select_set(True)
    bpy.context.view_layer.objects.active=J[0];bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.25,island_margin=.0012,area_weight=0,scale_to_bounds=False);bpy.ops.object.mode_set(mode='OBJECT')
    img=bpy.data.images.new(name,size,size);new={}
    for m in {s.material for j in J for s in j.material_slots}:
        nt=m.node_tree;b=nt.nodes['Principled BSDF'];rough=b.inputs['Roughness'].default_value;met=b.inputs['Metallic'].default_value;em=b.inputs['Emission Strength'].default_value;alpha=b.inputs['Alpha'].default_value;coat=b.inputs['Coat Weight'].default_value
        new[m]=(round(rough*8)/8,round(met*5)/5,round(coat*2)/2,em if em>.5 else 0,alpha,tuple(b.inputs['Emission Color'].default_value) if em>.5 else tuple(b.inputs['Base Color'].default_value))
        if em>.5:col=None
        e=nt.nodes.new('ShaderNodeEmission');k=b.inputs['Base Color']
        if em>.5:e.inputs[0].default_value=b.inputs['Emission Color'].default_value
        elif k.is_linked:nt.links.new(k.links[0].from_socket,e.inputs[0])
        else:e.inputs[0].default_value=k.default_value
        # wider, softer shade in the depths between things
        ao=nt.nodes.new('ShaderNodeAmbientOcclusion');ao.samples=8;ao.inputs['Distance'].default_value=.32;mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.15;mr.inputs[2].default_value=.8;mr.inputs[3].default_value=.78 if m.name.startswith('petal') else .42;nt.links.new(ao.outputs['AO'],mr.inputs[0])
        if em<=.5:nt.links.new(mr.outputs[0],e.inputs[1])
        nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0]);t=nt.nodes.new('ShaderNodeTexImage');t.image=img;nt.nodes.active=t
    S.render.engine='CYCLES';S.cycles.samples=8;S.cycles.device='CPU';S.render.bake.margin=3
    for j in J:j.hide_render=j.name=='glass';j.select_set(j.name!='glass')  # glass throws no shade on what is behind it
    bpy.context.view_layer.objects.active=next(j for j in J if j.name!='glass');bpy.ops.object.bake(type='EMIT');img.filepath_raw='/tmp/%s.png'%name;img.file_format='PNG';img.save()
    keys={}
    def final(k):
        r,me,co,em,al,c=k
        if not em and al>.99:c=None
        kk=(r,me,co,em,al,c)
        if kk not in keys:
            m=bpy.data.materials.new('m%d'%len(keys));m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=me;b.inputs['Roughness'].default_value=r*(1-.35*co)
            if em:b.inputs['Base Color'].default_value=(*[q*.25 for q in c[:3]],1);b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=em
            elif al<=.99:b.inputs['Base Color'].default_value=c;b.inputs['Alpha'].default_value=al;m.surface_render_method='BLENDED'
            else:t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=img;m.node_tree.links.new(t.outputs[0],b.inputs['Base Color'])
            keys[kk]=m
        return keys[kk]
    for j in J:
        for a in [a.name for a in j.data.attributes if a.name in('loc','Col')]:j.data.attributes.remove(j.data.attributes[a])
        old=[s.material for s in j.material_slots];fin=[final(new[m]) for m in old];uni=list(dict.fromkeys(fin));idx=np.zeros(len(j.data.polygons),dtype=np.int32);j.data.polygons.foreach_get('material_index',idx);mp=np.array([uni.index(m) for m in fin],dtype=np.int32);j.data.materials.clear()
        for m in uni:j.data.materials.append(m)
        j.data.polygons.foreach_set('material_index',mp[idx])
    bpy.context.view_layer.update()
    if groups is not None:
        for j in list(J):
            if j.name in('LS_front',):  # the front edge belongs to both sides
                for k in('LS_SeatLeft','LS_SeatRight'):
                    d=j.copy();d.data=j.data;S.collection.objects.link(d);J.append(d);d.name=k+'_front';hold=next((q for q in J if q.name==k),None)
                    if hold is None:hold=bpy.data.objects.new(k,None);S.collection.objects.link(hold);J.append(hold)
                    d.parent=hold
                J.remove(j);bpy.data.objects.remove(j)
    bb=np.array([v.co[:] for j in J if j.type=='MESH' for v in j.data.vertices]);lo,hi=bb.min(0),bb.max(0)
    out=os.path.join(ROOT,'assets',name+'.glb');os.makedirs(os.path.dirname(out),exist_ok=True)
    bpy.ops.object.select_all(action='DESELECT')
    for j in J:j.select_set(True)
    bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',use_selection=True,export_yup=True,export_apply=True,export_animations=False,export_image_format='JPEG',export_jpeg_quality=80,export_extras=False,export_vertex_color='NONE' if 'export_vertex_color' in bpy.ops.export_scene.gltf.get_rna_type().properties else None)
    tri=sum(len(p.vertices)-2 for j in J if j.type=='MESH' for p in j.data.polygons)
    print('SHIPPED %s size %.3f x %.3f, height %.4f levels, off centre %.3f %.3f, floor %.3f, %d triangles, %d KB'%(name,*(hi-lo)[:2],(hi[2])/.8165,(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2],tri,os.path.getsize(out)//1024),flush=True)
def cull(J):
    "The hotel looks from four corners only: what none of them can see is left out."
    from mathutils.bvhtree import BVHTree
    import bmesh
    dirs=[Vector((a*.6124,b*.6124,.5)).normalized() for a in(-1,1) for b in(-1,1)];V=[];F=[];clear=set()
    for j in J:
        o=len(V);see={i for i,s in enumerate(j.material_slots) if s.material.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value<.99};V+=[v.co.copy() for v in j.data.vertices];F+=[tuple(o+v for v in p.vertices) for p in j.data.polygons if p.material_index not in see]
    tree=BVHTree.FromPolygons(V,F);gone=0
    for j in J:
        bm=bmesh.new();bm.from_mesh(j.data);dead=[]
        for f in bm.faces:
            c=f.calc_center_median();n=f.normal;leaf='leaf' in j.material_slots[f.material_index].material.name;ok=False;pts=[c]+[c.lerp(v.co,.85) for v in (f.verts if len(f.verts)<9 else list(f.verts)[::4])]
            for d in dirs:
                if n.dot(d)<=.01 and not leaf:continue
                if f.calc_area()>.02 or any(tree.ray_cast(p+d*.0025+n*.0008,d)[0] is None for p in pts):ok=True;break
            if not ok:dead.append(f)
        gone+=len(dead);bmesh.ops.delete(bm,geom=dead,context='FACES');bm.to_mesh(j.data);bm.free()
    print('left out',gone,'hidden faces')
LAY={}
def layer(n0,name):
    """What was made since count()==n0 belongs to this seat layer."""
    for i in range(n0,count()):LAY[i]=[name]
def fresh(name,seed=7):
    for o in list(bpy.data.objects):bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.materials):bpy.data.materials.remove(m)
    M.clear();LAY.clear();R.seed(seed);bpy.ops.outliner.orphans_purge(do_recursive=True);Item.all.clear();Item(name);return pal()
