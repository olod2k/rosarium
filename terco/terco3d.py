import bpy,math,sys,random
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
def silver():
    m,n,b=mat('silver'); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.27
    ao=node(n,'ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value=.09; ao.samples=8
    r=node(n,'ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[0].color=(.045,.036,.028,1); r.color_ramp.elements[1].position=.85; r.color_ramp.elements[1].color=(.8,.77,.71,1)
    n.links.new(ao.outputs['AO'],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color'])
    ns=node(n,'ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=38; bp=node(n,'ShaderNodeBump'); bp.inputs['Strength'].default_value=.06
    n.links.new(ns.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],b.inputs['Normal']); return m
def wood(seed=0,dark=1,stretch=(.55,2.6,2.6)):
    m,n,b=mat('wood'); t=node(n,'ShaderNodeTexCoord'); mp=node(n,'ShaderNodeMapping')
    mp.inputs['Scale'].default_value=stretch; mp.inputs['Location'].default_value=(seed*3.7,seed*1.9,seed*2.3); mp.inputs['Rotation'].default_value=(.2*seed,.25,.3+.4*seed)
    n.links.new(t.outputs['Object'],mp.inputs[0])
    si=node(n,'ShaderNodeTexWave',wave_type='BANDS',bands_direction='Y'); si.inputs['Scale'].default_value=.62; si.inputs['Distortion'].default_value=3.2; si.inputs['Detail'].default_value=3; si.inputs['Detail Scale'].default_value=.7
    n.links.new(mp.outputs[0],si.inputs[0])
    f=node(n,'ShaderNodeTexNoise'); f.inputs['Scale'].default_value=14; f.inputs['Detail'].default_value=8; n.links.new(mp.outputs[0],f.inputs[0])
    ad=node(n,'ShaderNodeMath',operation='MULTIPLY_ADD'); ad.inputs[1].default_value=.42; n.links.new(si.outputs['Fac'],ad.inputs[0]); n.links.new(f.outputs[0],ad.inputs[2])
    r=node(n,'ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.38; e[1].position=1
    e[0].color=(.055*dark,.014*dark,.005*dark,1); e[1].color=(.40*dark,.135*dark,.04*dark,1); k=r.color_ramp.elements.new(.66); k.color=(.19*dark,.052*dark,.015*dark,1)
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
    M=silver(); root=link(bpy.data.objects.new('root',None)); mk={'g':pearl,'d':wood,'l':garnet}[what]
    objs=[]
    def bead(seed,cap):
        os=[]
        if what=='l':
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=12,ring_count=8,rotation=(0,math.pi/2,0)); b=act()
            bv=b.modifiers.new('b','BEVEL'); bv.width=.018; bv.segments=2
        else: b=ball(1,s=(.97,1,1))
        setm(b,mk(seed)); os.append(b)
        for s in(-1,1):
            os.append(torus(.17,.05,(s*1.2,0,0),(0,0,0) ,M))
            bpy.ops.mesh.primitive_cylinder_add(radius=.055,depth=.3,location=(s*1.0,0,0),rotation=(0,math.pi/2,0)); os.append(setm(smooth(act()),M))
            os.append(torus(.1,.05,(s*.99,0,0),(0,math.pi/2,0),M))
            if cap: # calota de prata com pétalas e bolinhas
                for k in range(8):
                    a=k*math.pi/4
                    os.append(ball(.235,(s*.84,.44*math.cos(a),.44*math.sin(a)),(.34,1,1),M,(0,0,0)))
                    os.append(ball(.07,(s*.70,.72*math.cos(a+.39),.72*math.sin(a+.39)),(1,1,1),M))
                os.append(torus(.3,.06,(s*.955,0,0),(0,math.pi/2,0),M)); os.append(torus(.66,.045,(s*.755,0,0),(0,math.pi/2,0),M))
        for o in os: o.parent=root
        return os
    cam(3,3,216); rows=[('a0',1,0),('a1',2,0),('a2',4,0),('p',3,1)]
    for nm,seed,cap in rows:
        os=bead(seed,cap); sc.render.resolution_x=sc.render.resolution_y=280 if cap else 216
        for i,a in enumerate(AG): root.rotation_euler=(0,0,math.radians(a)); shot(f'{what}_{nm}_{i}')
        for o in os: bpy.data.objects.remove(o)
if what=='link':
    M=silver(); root=link(bpy.data.objects.new('root',None))
    for o in(torus(.3,.085,(-.24,0,0),(0,0,0),M,(1.15,.8,1)),torus(.3,.085,(.27,0,0),(math.pi/2.5,0,0),M,(1.15,.8,1))): o.parent=root
    cam(1.5,1.5,72)
    for i,a in enumerate(AG): root.rotation_euler=(0,0,math.radians(a)); shot(f'link_{i}')
def tube(pts,r,m,cyc=False):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=cyc
    for p,q in zip(s.points,pts): p.co=(*q,1)
    o=link(bpy.data.objects.new('t',c)); c.materials.append(m); return o
if what=='medal':
    M=silver(); cam(2.8,3.4,420)
    bpy.ops.mesh.primitive_cylinder_add(radius=1,depth=.16,vertices=128); o=act(); o.scale=(1,1.28,1); bv=o.modifiers.new('b','BEVEL'); bv.width=.05; bv.segments=4; setm(smooth(o),M)
    torus(.97,.06,(0,0,.08),(0,0,0),M,(1,1.28,1)); 
    for k in range(46):
        a=k*2*math.pi/46; ball(.03,(.84*math.cos(a),1.1*math.sin(a),.085),m=M)
    z=.1
    tube([(-.46,-.5,z),(-.40,.08,z),(0,-.34,z),(.40,.08,z),(.46,-.5,z)],.055,M)
    tube([(-.56,-.08+.0,z+.02),(.56,-.08,z+.02)],.035,M)
    tube([(0,-.08,z),(0,.78,z)],.055,M); tube([(-.27,.5,z),(.27,.5,z)],.055,M)
    for s in(-1,1):
        for k in range(3): ball(.045,(s*(.14+.2*k),-.78+.05*k*k,z-.02),(1,1,.6),M)
    ball(.06,(0,-.78,z-.02),(1,1,.6),M)
    torus(.17,.05,(0,1.43,0),(0,0,0),M); torus(.15,.045,(-1.13,.35,0),(0,0,0),M); torus(.15,.045,(1.13,.35,0),(0,0,0),M)
    shot('medal')
if what=='cruz':
    M=silver(); WD=wood(2,.62,(5,1.0,5)); cam(2.9,4.0,464,.05)
    def box(x,y,sx,sy,sz,m,z=0,bw=.03):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=act(); o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(scale=True,location=False,rotation=False)
        bv=o.modifiers.new('b','BEVEL'); bv.width=bw; bv.segments=4; return setm(smooth(o),m)
    # cruz de madeira com borda de metal
    box(0,-.05,.36,3.1,.16,M,-.03,.02); box(0,.62,2.04,.36,.16,M,-.03,.02)
    box(0,-.05,.285,3.04,.18,WD,.01,.02); box(0,.62,1.98,.285,.182,wood(5,.62,(1.0,5,5)),.01,.02)
    def end(x,y,dx,dy):
        px,py=-dy,dx
        for a,b,r in((.0,0,.15),(-.03,.185,.085),(-.03,-.185,.085),(.15,0,.085)): ball(r,(x+dx*a+px*b,y+dy*a+py*b,.0),(1,1,.55),M)
        for b in(-1,1): ball(.05,(x-dx*.14+px*b*.1,y-dy*.14+py*b*.1,.08),m=M)
    end(0,-1.6,0,-1); end(-1.02,.62,-1,0); end(1.02,.62,1,0); end(0,1.5,0,1)
    torus(.13,.045,(0,1.83,0),(0,0,0),M)
    # INRI
    box(0,1.17,.36,.15,.05,M,.13,.015)
    tx=bpy.data.curves.new('i','FONT'); tx.body='INRI'; tx.size=.135; tx.align_x='CENTER'; tx.align_y='CENTER'; tx.extrude=.008; to=link(bpy.data.objects.new('i',tx)); to.location=(0,1.17,.16)
    dk,_,db=mat('dk'); db.inputs['Base Color'].default_value=(.02,.016,.012,1); tx.materials.append(dk)
    # corpo: volumes unidos e suavizados
    parts=[]
    def cap(a,b,r0,r1,n=14,fl=1):
        a,b=Vector(a),Vector(b); r0*=1.14; r1*=1.14; n=max(n,int((b-a).length/.012))
        for i in range(n+1):
            t=i/n; p=a.lerp(b,t); r=r0+(r1-r0)*t
            bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=20,ring_count=12); o=act(); o.scale=(1,1,fl); parts.append(o)
    def el(p,s,rot=(0,0,0)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=p,segments=28,ring_count=18,rotation=rot); o=act(); o.scale=s; parts.append(o)
    Z=.24
    el((-.07,.825,Z+.10),(.088,.105,.095),(.3,0,.3)); el((-.088,.775,Z+.135),(.062,.07,.06),(0,0,.3)); el((-.1,.735,Z+.13),(.042,.045,.045),(0,0,.3))
    el((-.085,.80,Z+.195),(.013,.032,.016),(0,0,.3))
    for h in((-.165,.80,Z+.07),(-.175,.73,Z+.07),(-.165,.665,Z+.065),(.012,.80,Z+.06),(.015,.72,Z+.06),(.005,.65,Z+.06)): el(h,(.036,.075,.05),(0,0,.12))
    cap((-.04,.73,Z+.05),(-.01,.62,Z+.02),.043,.055,5)
    el((-.07,.5,Z+.03),(.10,.11,.075),(0,0,.15)); el((.075,.5,Z+.03),(.10,.11,.075),(0,0,-.15)); el((0,.42,Z+.02),(.145,.17,.085))
    for i in range(3):
        for s in(-1,1): el((s*.075,.375-.045*i,Z+.06-.008*i),(.07,.017,.02),(0,0,s*.35))
    el((0,.25,Z),(.112,.15,.07)); el((.005,.08,Z),(.128,.11,.08))
    for s in(-1,1):
        el((s*.155,.575,Z),(.07,.062,.06)); cap((s*.17,.59,Z),(s*.46,.66,Z-.03),.05,.040); el((s*.31,.625,Z-.005),(.1,.047,.046),(0,0,s*.25))
        cap((s*.46,.66,Z-.03),(s*.76,.735,Z-.08),.043,.025); el((s*.55,.68,Z-.045),(.085,.044,.04),(0,0,s*.24))
        el((s*.81,.75,Z-.09),(.05,.032,.02),(0,0,s*.3))
        for f in range(4): cap((s*.83,.735+.014*f,Z-.085),(s*(.885-.006*abs(f-1)),.728+.022*f,Z-.065),.009,.008,5)
    K=.02 # joelhos levemente virados
    cap((-.062,.04,Z),(-.045+K,-.36,Z+.09),.078,.052); cap((.066,.04,Z),(.055+K,-.35,Z+.10),.078,.052)
    el((-.04+K,-.37,Z+.11),(.046,.055,.045)); el((.06+K,-.36,Z+.12),(.046,.055,.045))
    cap((-.045+K,-.38,Z+.08),(-.02,-.79,Z),.050,.028); cap((.055+K,-.37,Z+.09),(.018,-.77,Z+.045),.050,.028)
    el((-.045+K*.6,-.5,Z+.04),(.05,.11,.05)); el((.055+K*.6,-.49,Z+.05),(.05,.11,.05))
    cap((-.02,-.8,Z),(-.018,-.95,Z+.035),.033,.026); cap((.015,-.78,Z+.045),(.008,-.93,Z+.085),.033,.026)
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active=parts[0]; bpy.ops.object.join(); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); c=act()
    rm=c.modifiers.new('r','REMESH'); rm.mode='VOXEL'; rm.voxel_size=.0075; rm.use_smooth_shade=True; sm=c.modifiers.new('s','SMOOTH'); sm.factor=.5; sm.iterations=7; setm(c,M)
    # pano: pregas em tubos unidos
    bpy.ops.object.select_all(action='DESELECT'); cl=[]
    random.seed(4)
    for i in range(11):
        t=i/10; y0=.15-.03*t; n=40
        for j in range(n):
            u=j/(n-1); x=-.135+.27*u; y=y0-.019*i-.035*math.sin(u*math.pi)*(1+t)+.02*(u-.5)*i; z=Z+.095*math.sqrt(max(0,1-(x/.15)**2))+.008
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.016,location=(x,y,z),segments=12,ring_count=8); cl.append(act())
    for i in range(5):
        for j in range(40):
            u=j/39; bpy.ops.mesh.primitive_uv_sphere_add(radius=.018-.004*u,location=(.135+.022*i+.018*math.sin(u*5+i),.13-.34*u-.02*i,Z+.05-.012*i+.012*math.sin(u*6)),segments=12,ring_count=8); cl.append(act())
    for o in cl: o.select_set(True)
    bpy.context.view_layer.objects.active=cl[0]; bpy.ops.object.join(); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); c=act(); rm=c.modifiers.new('r','REMESH'); rm.mode='VOXEL'; rm.voxel_size=.007; rm.use_smooth_shade=True; sm=c.modifiers.new('s','SMOOTH'); sm.iterations=3; setm(c,M)
    # coroa de espinhos, cravos, suporte dos pés
    for k in range(3): torus(.094,.011,(-.068,.862+.008*k,Z+.105),(-1.05+.1*k,.12*k,.34),M)
    for p in((-.80,.748,Z-.055),(.80,.748,Z-.055),(0,-.88,Z+.10)): ball(.02,p,(1,1,.7),M)
    box(0,-1.0,.2,.07,.2,M,.17,.02)
    shot('cruz')
