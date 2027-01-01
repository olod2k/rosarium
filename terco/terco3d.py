import bpy,math,sys,random,os
from mathutils import Vector
what=sys.argv[1]; OUT=sys.argv[2]; S=int(sys.argv[3]) if len(sys.argv)>3 else 96
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=S; sc.cycles.use_denoising=True
sc.cycles.max_bounces=10; sc.render.film_transparent=True
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
col=sc.collection
def link(o): col.objects.link(o); return o
# luz: janela grande no alto à esquerda, preenchimento fraco, mundo em degradê
def area(loc,size,power,c=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.size=size; l.color=c
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=link(bpy.data.objects.new('a',l)); o.location=loc; o.visible_glossy=power>100
    o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
area((-3.2,3.6,4.2),1.7,330,(1,.96,.9),2.4)
area((4,-1.5,3),2.5,55,(.85,.92,1))
area((1.5,-4,1.5),2,30,(1,.9,.8))
area((-.8,1.2,10),7,330,(1,.97,.93))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree
bg=nt.nodes['Background'] if 'Background' in nt.nodes else nt.nodes.new('ShaderNodeBackground')
tc=nt.nodes.new('ShaderNodeTexCoord'); gr=nt.nodes.new('ShaderNodeValToRGB'); sp=nt.nodes.new('ShaderNodeSeparateXYZ')
nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs['Y'],gr.inputs[0]); nt.links.new(gr.outputs[0],bg.inputs[0])
gr.color_ramp.elements[0].color=(.05,.045,.04,1); gr.color_ramp.elements[1].color=(.55,.55,.58,1); bg.inputs[1].default_value=.8
out=next((n for n in nt.nodes if n.type=='OUTPUT_WORLD'),None) or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],out.inputs[0])
def mat(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree
    b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); return m,n,b
def node(n,t,**k):
    x=n.nodes.new(t)
    for a,v in k.items(): setattr(x,a,v)
    return x
def silver(hi=(.8,.77,.71,1),lo=(.045,.036,.028,1)):
    m,n,b=mat('silver'); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.27
    ao=node(n,'ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value=.09; ao.samples=8
    r=node(n,'ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[0].color=lo; r.color_ramp.elements[1].position=.85; r.color_ramp.elements[1].color=hi
    n.links.new(ao.outputs['AO'],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color'])
    ns=node(n,'ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=38; bp=node(n,'ShaderNodeBump'); bp.inputs['Strength'].default_value=.06
    n.links.new(ns.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],b.inputs['Normal']); return m
OURO=((.86,.58,.24,1),(.075,.036,.012,1))
def wood(seed=0,dark=1,stretch=(.55,2.6,2.6)):
    m,n,b=mat('wood'); t=node(n,'ShaderNodeTexCoord'); mp=node(n,'ShaderNodeMapping')
    mp.inputs['Scale'].default_value=stretch; mp.inputs['Location'].default_value=(seed*3.7,seed*1.9,seed*2.3); mp.inputs['Rotation'].default_value=(.12*(seed-2),.1,.22*(seed-2))
    n.links.new(t.outputs['Object'],mp.inputs[0])
    si=node(n,'ShaderNodeTexWave',wave_type='BANDS',bands_direction='Y'); si.inputs['Scale'].default_value=.62; si.inputs['Distortion'].default_value=2.2; si.inputs['Detail'].default_value=3; si.inputs['Detail Scale'].default_value=.7
    n.links.new(mp.outputs[0],si.inputs[0])
    f=node(n,'ShaderNodeTexNoise'); f.inputs['Scale'].default_value=14; f.inputs['Detail'].default_value=8; n.links.new(mp.outputs[0],f.inputs[0])
    ad=node(n,'ShaderNodeMath',operation='MULTIPLY_ADD'); ad.inputs[1].default_value=.42; n.links.new(si.outputs['Fac'],ad.inputs[0]); n.links.new(f.outputs[0],ad.inputs[2])
    r=node(n,'ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.38; e[1].position=1
    e[0].color=(.085*dark,.024*dark,.008*dark,1); e[1].color=(.31*dark,.10*dark,.03*dark,1); k=r.color_ramp.elements.new(.66); k.color=(.19*dark,.052*dark,.015*dark,1)
    n.links.new(ad.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.42; b.inputs['Coat Weight'].default_value=.45; b.inputs['Coat Roughness'].default_value=.16
    bp=node(n,'ShaderNodeBump'); bp.inputs['Strength'].default_value=.1; bp.inputs['Distance'].default_value=.02; n.links.new(f.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],b.inputs['Normal']); return m
def pearl(seed=0):
    m,n,b=mat('pearl'); t=node(n,'ShaderNodeTexCoord'); ns=node(n,'ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=1.1; ns.inputs['Distortion'].default_value=2.4
    mp=node(n,'ShaderNodeMapping'); mp.inputs['Location'].default_value=(seed*5,seed,0); n.links.new(t.outputs['Object'],mp.inputs[0]); n.links.new(mp.outputs[0],ns.inputs[0])
    r=node(n,'ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.33; e[1].position=.7; e[0].color=(.93,.70,.58,1); e[1].color=(.72,.82,.76,1); k=e.new(.5); k.color=(.97,.89,.74,1)
    n.links.new(ns.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.24
    b.inputs['Subsurface Weight'].default_value=.08; b.inputs['Subsurface Radius'].default_value=(.3,.2,.15); b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.04; b.inputs['Metallic'].default_value=.15; b.inputs['Emission Color'].default_value=(1,.84,.66,1); b.inputs['Emission Strength'].default_value=.02; return m
def garnet(seed=0):
    m,n,b=mat('garnet'); b.inputs['Base Color'].default_value=(.62,.012,.022,1); b.inputs['Transmission Weight'].default_value=.55; b.inputs['IOR'].default_value=1.62; b.inputs['Roughness'].default_value=.03
    b.inputs['Coat Weight'].default_value=.6; b.inputs['Coat Roughness'].default_value=.02
    g=node(n,'ShaderNodeNewGeometry'); d=node(n,'ShaderNodeVectorMath',operation='DOT_PRODUCT'); d.inputs[1].default_value=(.52,-.66,.54)
    r=node(n,'ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.35; e[0].color=(.03,0,.002,1); e[1].position=1; e[1].color=(.8,.035,.03,1); k=e.new(.72); k.color=(.27,.004,.010,1)
    n.links.new(g.outputs['Normal'],d.inputs[0]); n.links.new(d.outputs['Value'],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.9; b.inputs['Base Color'].default_value=(.34,.005,.014,1); return m
def setm(o,m): o.data.materials.clear(); o.data.materials.append(m); return o
def act(): return bpy.context.object
def smooth(o):
    for p in o.data.polygons: p.use_smooth=True
    return o
def torus(R,r,loc=(0,0,0),rot=(0,0,0),m=None,sc_=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=loc,rotation=rot,major_segments=64,minor_segments=20); o=smooth(act()); o.scale=sc_; return setm(o,m)
def ball(r,loc=(0,0,0),s=(1,1,1),m=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=64,ring_count=40,rotation=rot); o=smooth(act()); o.scale=s
    return setm(o,m) if m else o
def cam(w,h,pxw,cy=0):
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=max(w,h); o=link(bpy.data.objects.new('c',c)); o.location=(0,cy,8); sc.camera=o
    sc.render.resolution_x=pxw; sc.render.resolution_y=round(pxw*h/w)
def shot(p): sc.render.filepath=f'{OUT}/{p}.png'; bpy.ops.render.render(write_still=True)
AG=[-90+22.5*i for i in range(9)]
if what in('g','d','l'):
    M=silver(*OURO); root=link(bpy.data.objects.new('root',None)); mk={'g':pearl,'d':wood,'l':garnet}[what]
    objs=[]
    def bead(seed):
        ps=[]
        if what=='l':
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=12,ring_count=8,rotation=(0,math.pi/2,0)); b=act()
            bv=b.modifiers.new('b','BEVEL'); bv.width=.018; bv.segments=2
        else: b=ball(1,s=(.97,1,1))
        setm(b,mk(seed))
        ps.append(b)
        for s in(-1,1):
            ps.append(torus(.17,.05,(s*1.2,0,0),(0,0,0) ,M))
            bpy.ops.mesh.primitive_cylinder_add(radius=.055,depth=.3,location=(s*1.0,0,0),rotation=(0,math.pi/2,0)); ps.append(setm(smooth(act()),M))
            ps.append(torus(.1,.05,(s*.99,0,0),(0,math.pi/2,0),M))
        for o in ps: o.parent=root
        return ps
    cam(3,3,324); rows=[('a0',1),('a1',2),('a2',4)]
    for nm,seed in rows:
        bs=bead(seed)
        for i,a in enumerate(AG): root.rotation_euler=(0,0,math.radians(a)); shot(f'{what}_{nm}_{i}')
        for o in bs: bpy.data.objects.remove(o)
if what=='link':
    M=silver(*OURO); root=link(bpy.data.objects.new('root',None))
    for o in(torus(.3,.085,(-.24,0,0),(0,0,0),M,(1.15,.8,1)),torus(.3,.085,(.27,0,0),(math.pi/2.5,0,0),M,(1.15,.8,1))): o.parent=root
    cam(1.5,1.5,72)
    for i,a in enumerate(AG): root.rotation_euler=(0,0,math.radians(a)); shot(f'link_{i}')
def tube(pts,r,m,cyc=False):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=cyc
    for p,q in zip(s.points,pts): p.co=(*q,1)
    o=link(bpy.data.objects.new('t',c)); c.materials.append(m); return o
def esmalte(path): # imagem esmaltada: cor da pintura, quase sem reflexo
    m,n,b=mat('img'); t=node(n,'ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.abspath(path)); t.extension='EXTEND'
    n.links.new(t.outputs['Color'],b.inputs['Base Color']); n.links.new(t.outputs['Color'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.42; b.inputs['Roughness'].default_value=.45; b.inputs['Specular IOR Level'].default_value=.12; return m
def medalhao(ry,img): # moldura de ouro velho com corda e a imagem de Maria no fundo
    G=silver(*OURO)
    bpy.ops.mesh.primitive_cylinder_add(radius=1,depth=.22,vertices=128); o=act(); o.scale=(1,ry,1); bv=o.modifiers.new('b','BEVEL'); bv.width=.07; bv.segments=5; setm(smooth(o),G)
    torus(.93,.085,(0,0,.11),(0,0,0),G,(1,ry,1)); torus(.80,.032,(0,0,.13),(0,0,0),G,(1,ry,1))
    q=round(44*(1+ry)/2)
    for k in range(q):
        a=k*2*math.pi/q; ball(.036,(.865*math.cos(a),.865*ry*math.sin(a),.165),m=G)
    bpy.ops.mesh.primitive_circle_add(radius=.80,vertices=128,fill_type='NGON',location=(0,0,.125)); d=act(); d.scale=(1,ry,1); setm(d,esmalte(img)); return G
if what=='pai': # argolas da conta do Pai-Nosso, giram com a corrente (o medalhão fica sempre em pé)
    G=silver(*OURO); root=link(bpy.data.objects.new('root',None))
    for s_ in(-1,1):
        bpy.ops.mesh.primitive_cylinder_add(radius=.075,depth=.3,location=(s_*1.02,0,0),rotation=(0,math.pi/2,0)); a=setm(smooth(act()),G); a.parent=root; torus(.17,.05,(s_*1.24,0,0),(0,0,0),G).parent=root
    cam(3,3,280)
    for i,a in enumerate(AG): root.rotation_euler=(0,0,math.radians(a)); shot(f'pai_{i}')
if what=='maria': cam(2.2,2.2,420); medalhao(1,sys.argv[4]); shot('maria')
if what=='medal': # medalha central, oval; as argolas de cima prendem as duas pontas da volta
    cam(2.8,3.4,560); G=medalhao(1.28,sys.argv[4])
    for x,y in((-.86,1.0),(.86,1.0),(0,-1.43)): torus(.16,.055,(x,y,0),(0,0,0),G)
    shot('medal')
def madeira(seed,st): # ébano, quase sem verniz
    m=wood(seed,.30,st); b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Coat Weight'].default_value=.08; b.inputs['Specular IOR Level'].default_value=.18; return m
if what=='cruz': # só a cruz; o corpo é a foto de uma peça real, montada em empacotar.py
    G=silver(*OURO); cam(2.9,4.0,870,.05)
    def box(x,y,sx,sy,sz,m,z=0,bw=.03):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=act(); o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(scale=True,location=False,rotation=False)
        bv=o.modifiers.new('b','BEVEL'); bv.width=bw; bv.segments=5; return setm(smooth(o),m)
    def disco(x,y,r,d,z=0):
        bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,vertices=72,location=(x,y,z)); o=act(); bv=o.modifiers.new('b','BEVEL'); bv.width=.04; bv.segments=5; return setm(smooth(o),G)
    # raios finos atrás do cruzamento
    for q in range(4):
        for k in range(7):
            a=math.radians(45+90*q+(k-3)*9.5); L=.60-.055*abs(k-3)
            bpy.ops.mesh.primitive_cone_add(radius1=.024,radius2=.006,depth=L,vertices=12,location=(math.cos(a)*(L/2+.1),.62+math.sin(a)*(L/2+.1),-.07),rotation=(0,math.pi/2,a)); setm(smooth(act()),G)
    # moldura de ouro velho, friso interno e madeira escura embutida
    box(0,-.03,.34,3.1,.17,G,-.03,.03); box(0,.62,2.16,.34,.17,G,-.03,.03)
    box(0,-.03,.255,3.02,.19,madeira(2,(5,.5,5)),.0,.02); box(0,.62,2.08,.255,.192,madeira(5,(.5,5,5)),.0,.02)
    # pontas em trevo
    for x,y,dx,dy in((0,-1.57,0,-1),(-1.08,.62,-1,0),(1.08,.62,1,0),(0,1.49,0,1)):
        px,py=-dy,dx; disco(x,y,.17,.24,.0)
        for a,b in((.195,0),(0,.185),(0,-.185)):
            X,Y=x+dx*a+px*b,y+dy*a+py*b; disco(X,Y,.128,.21); torus(.083,.016,(X,Y,.108),(0,0,0),G); ball(.042,(X,Y,.10),(1,1,.8),G)
        torus(.115,.02,(x,y,.12),(0,0,0),G); ball(.065,(x,y,.115),(1,1,.7),G)
        b_=box(x-dx*.2,y-dy*.2,.37 if dy else .035,.035 if dy else .37,.23,G,.0,.012)
    torus(.088,.03,(0,1.90,0),(0,0,0),G)
    shot('cruz')
