_r='pillow';_q='#6a7cff';_p='#1e2640';_o='#ffcc66';_n='poster';_m='#17101a';_l='#120c10';_k='ARCTAN2';_j='ShaderNodeSeparateXYZ';_i='ShaderNodeTexCoord';_h='ShaderNodeTexImage';_g='Coat Weight';_f='#3ae0ff';_e='#1a1430';_d='Scale';_c='dome';_b='#c98c64';_a='tired';_Z='angry';_Y='neutral';_X='Vector';_W='MULTIPLY';_V='ANGLE';_U='BEVEL';_T='bev';_S='Roughness';_R='#ff3ad8';_Q='frame';_P='top';_O='Object';_N='Color';_L='img';_K='Principled BSDF';_J='kid';_I='AREA';_H='Base Color';_G='POINT';_F='#ffffff';_E=False;_D=.0;_C=None;_B=1.;_A=True;import bpy,math,os,sys,random;from mathutils import Vector;argv=sys.argv[sys.argv.index('--')+1:]if'--'in sys.argv else[];SHOT=argv[0]if argv else _J;OUT=os.path.abspath(argv[1]if len(argv)>1 else f"renders/{SHOT}.png");PCT=int(argv[2])if len(argv)>2 else 50;SAMPLES=int(argv[3])if len(argv)>3 else 48;R=math.radians;TEX=os.environ.get('BLOCKY_TEX',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tex'));_M={}
def clear():bpy.ops.wm.read_factory_settings(use_empty=_A)
def hexc(h,a=_B):h=h.lstrip('#');A=[int(h[A:A+2],16)/255 for A in(0,2,4)];return*[A/12.92 if A<=.04045 else((A+.055)/1.055)**2.4 for A in A],a
def mat(name,col=_F,rough=.45,emit=_C,strength=_D,img=_C,coat=_D):
	L='Emission Strength';K='Emission Color';J=rough;H=coat;G=img;F=strength;B=emit;I=name,col,J,B,F,G,H
	if I in _M:return _M[I]
	C=bpy.data.materials.new(name);C.use_nodes=_A;D=C.node_tree;A=D.nodes[_K];A.inputs[_H].default_value=hexc(col);A.inputs[_S].default_value=J
	if H:A.inputs[_g].default_value=H
	if B and B!=_L:A.inputs[K].default_value=hexc(B);A.inputs[L].default_value=F
	if G:
		E=D.nodes.new(_h);E.image=bpy.data.images.load(os.path.join(TEX,G),check_existing=_A);E.interpolation='Cubic';D.links.new(E.outputs[_N],A.inputs[_H])
		if B==_L:D.links.new(E.outputs[_N],A.inputs[K]);A.inputs[L].default_value=F
	_M[I]=C;return C
def box(name,size,loc=(0,0,0),m=_C,bevel=.03,seg=3,parent=_C,rot=(0,0,0)):
	D=parent;C=bevel;bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot);A=bpy.context.object;A.name=name;A.scale=size;bpy.ops.object.transform_apply(location=_E,rotation=_E,scale=_A)
	if C:
		B=A.modifiers.new(_T,_U);B.width=C;B.segments=seg;B.limit_method=_V;B.harden_normals=_A
		for E in A.data.polygons:E.use_smooth=_A
	if m:A.data.materials.append(m)
	if D:A.parent=D;A.location=loc
	return A
def plane(name,w,h,loc,rot,m,parent=_C):
	B=parent;bpy.ops.mesh.primitive_plane_add(size=1,location=loc,rotation=rot);A=bpy.context.object;A.name=name;A.scale=w,h,1;bpy.ops.object.transform_apply(location=_E,rotation=_E,scale=_A);A.data.materials.append(m)
	if B:A.parent=B;A.location=loc
	return A
def empty(name,loc=(0,0,0),parent=_C):
	B=parent;A=bpy.data.objects.new(name,_C);bpy.context.collection.objects.link(A);A.empty_display_size=.1
	if B:A.parent=B
	A.location=loc;return A
def tube(name,pts,radii,depth,m,parent):
	A=bpy.data.curves.new(name,'CURVE');A.dimensions='3D';A.bevel_depth=depth;A.bevel_resolution=3;A.use_fill_caps=_A;C=A.splines.new('POLY');C.points.add(len(pts)-1)
	for(D,(E,F,G),H)in zip(C.points,pts,radii):D.co=E,F,G,1;D.radius=H
	B=bpy.data.objects.new(name,A);bpy.context.collection.objects.link(B);B.data.materials.append(m);B.parent=parent;return B
def _strip(name,top,bot,m,parent):B=len(top);C=bpy.data.meshes.new(name);C.from_pydata(list(top)+list(bot),[],[(A,A+1,B+A+1,B+A)for A in range(B-1)]);C.update();A=bpy.data.objects.new(name,C);bpy.context.collection.objects.link(A);A.data.materials.append(m);A.parent=parent;return A
def _op(N,L,o,a,b=_C):
	A=N.new('ShaderNodeMath');A.operation=o
	for(C,B)in enumerate((a,b)):
		if B is _C:continue
		if isinstance(B,(int,float)):A.inputs[C].default_value=B
		else:L.new(B,A.inputs[C])
	return A.outputs[0]
def head_mat(name,skin,face):K='DIVIDE';I='ADD';F=bpy.data.materials.new(name+'_head');F.use_nodes=_A;J=F.node_tree;B,A=J.nodes,J.links;G=B[_K];G.inputs[_S].default_value=.42;G.inputs[_g].default_value=.3;L=B.new(_i);D=B.new(_j);A.new(L.outputs[_O],D.inputs[0]);M=_op(B,A,I,_op(B,A,K,_op(B,A,_k,D.outputs['X'],_op(B,A,_W,D.outputs['Y'],-_B)),math.pi*1.05),.5);N=_op(B,A,I,_op(B,A,K,_op(B,A,I,D.outputs['Z'],.02),.78),.5);H=B.new('ShaderNodeCombineXYZ');A.new(M,H.inputs[0]);A.new(N,H.inputs[1]);C=B.new(_h);C.extension='CLIP';C.interpolation='Cubic';C.image=bpy.data.images.load(os.path.join(TEX,f"face_{face}_m.png"),check_existing=_A);A.new(H.outputs[0],C.inputs[_X]);O=_op(B,A,_W,C.outputs['Alpha'],_op(B,A,'LESS_THAN',D.outputs['Y'],_D));E=B.new('ShaderNodeMix');E.data_type='RGBA';E.inputs[6].default_value=hexc(skin);A.new(O,E.inputs[0]);A.new(C.outputs[_N],E.inputs[7]);A.new(E.outputs[2],G.inputs[_H]);return F
FACE3D={_Y:dict(open=(_B,_B),brow=(.072,.082),pupil=_B,look=.15),_Z:dict(open=(.72,.86),brow=(.04,.092),pupil=_B,look=-.05),_a:dict(open=(_B,.62),brow=(.098,.066),pupil=.62,look=.1),'happy':dict(open=(.5,.5),brow=(.08,.084),pupil=_B,look=.1),'shock':dict(open=(1.3,1.3),brow=(.11,.086),pupil=.58,look=_D),'yell':dict(open=(.9,.95),brow=(.045,.098),pupil=.72,look=_D)};MOUTH3D={_Y:dict(w=.062,open=.006,curve=.002,tilt=_D,teeth='none',tongue=_E),_Z:dict(w=.07,open=.02,curve=-.008,tilt=.008,teeth='grit',tongue=_E),_a:dict(w=.055,open=.004,curve=-.012,tilt=-.004,teeth='none',tongue=_E),'happy':dict(w=.075,open=.036,curve=.02,tilt=_D,teeth=_P,tongue=_A),'shock':dict(w=.042,open=.06,curve=_D,tilt=_D,teeth=_P,tongue=_A),'yell':dict(w=.072,open=.075,curve=-.006,tilt=_D,teeth=_P,tongue=_A)};HEAD_R=.3
def face3d(av,mood,ew=.085,eh=.05,ang=.28,z=.29):
	Y='pupil';H=av;B=ew;M=FACE3D[mood];Z=mat('eyewhite','#f7f5f0',.12,coat=_B);a=mat(Y,_l,.06,coat=_B);T=mat('ink3d',_m,.22,coat=.6);b=mat('catch',_F,.3,emit=_F,strength=6);O=lambda x:x*x/(2*HEAD_R)
	for(I,J)in enumerate((-1,1)):
		P=J*ang;F=empty(f"{H.name}_eye{I}",(HEAD_R*math.sin(P),-HEAD_R*math.cos(P),z),H.neck);F.rotation_euler[2]=P;C=eh*M['open'][I];bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=1,location=(0,0,0));G=bpy.context.object;G.name=f"{H.name}_white{I}";G.scale=B,.026,C;G.location=0,.004,0;G.parent=F;G.data.materials.append(Z)
		for Q in G.data.polygons:Q.use_smooth=_A
		U=M[Y];V=-J*B*M['look'];W=-C*.12;c=min(.03*U,C*.8);bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1,location=(0,0,0));K=bpy.context.object;K.scale=c,.01,min(.032*U,C*.85);K.location=V,-.019,W;K.parent=F;K.data.materials.append(a)
		for Q in K.data.polygons:Q.use_smooth=_A
		bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.0075,location=(0,0,0));R=bpy.context.object;R.location=V+.011,-.03,W+min(.014,C*.4);R.parent=F;R.data.materials.append(b);D,E=[],[]
		for S in range(17):A=S/16*math.pi;L=-B*1.04*math.cos(A);D.append((L,-.012*math.sin(A)-.004+O(L),C*1.02*math.sin(A)+.002));E.append(_B)
		N=B*1.35,O(B*1.35)-.004,C*.45+.01
		if J<0:D.insert(0,(-N[0],N[1],N[2]));E.insert(0,.5)
		else:D.append(N);E.append(.5)
		tube(f"{H.name}_lid{I}",D,E,.0085,T,F);X,d=M['brow'];D,E=[],[]
		for S in range(9):A=S/8;L=-J*B*.9+J*B*2.1*A;D.append((L,-.006+O(L),X+(d-X)*A+.012*math.sin(A*math.pi)));E.append(_B-.75*A**1.3)
		tube(f"{H.name}_brow{I}",D,E,.017,T,F)
def mouth3d(av,mood,skin=_b,zc=.145):
	S='tongue';N='teeth';A=av;E=MOUTH3D[mood];O=HEAD_R;J=17;C,F,T,U=E['w']*1.12,E['open']*1.1,E['curve'],E['tilt']
	def D(x,z,lift):A=x/O;B=O+lift;return B*math.sin(A),-B*math.cos(A),zc+z
	B=[-1+2*A/(J-1)for A in range(J)];I=lambda u:T*u*u+U*u;G=lambda u:I(u)+F*.42*(1-u*u)**.5;H=lambda u:I(u)-F*.58*(1-u*u)**.5;K=[A**(1/2.2)for A in hexc(skin)[:3]];V='#%02x%02x%02x'%(int(min(1,K[0]*.56+.05)*255),int(K[1]*.38*255),int(K[2]*.4*255));W=mat('mouth_cav','#1c0307',.85);P=mat(A.name+'_lip',V,.45,coat=.25);Q=mat(N,'#f6f3ea',.2,coat=.6);X=mat(S,'#e0687e',.35,coat=.4);L=mat('ink3d',_m,.22,coat=.6)
	if F>.008:
		_strip(f"{A.name}_mcav",[D(A*C,G(A),.0012)for A in B],[D(A*C,H(A),.0012)for A in B],W,A.neck)
		if E[N]=='grit':_strip(f"{A.name}_teeth",[D(A*C*.94,G(A)-.001,.002)for A in B],[D(A*C*.94,H(A)+.001,.002)for A in B],Q,A.neck);tube(f"{A.name}_grit",[D(A*C*.9,I(A)-F*.05,.0028)for A in B],[_B]*J,.0016,L,A.neck)
		elif E[N]==_P:Y=lambda u:G(u)-F*.28*(1-u*u)**.5;_strip(f"{A.name}_teeth",[D(A*C*.82,G(A)-.001,.002)for A in B],[D(A*C*.82,Y(A),.002)for A in B],Q,A.neck)
		if E[S]:_strip(f"{A.name}_tongue",[D(A*C*.8,H(A)+F*.3*(1-A*A)**.5,.0019)for A in B],[D(A*C*.8,H(A)+.0015,.0019)for A in B],X,A.neck)
		M=[D(A*C,G(A),.0026)for A in B]+[D(A*C,H(A),.0026)for A in reversed(B)][1:];tube(f"{A.name}_mline",M+[M[0]],[_B]*len(M)+[_B],.0042,L,A.neck)
	R=[.35+.65*(1-A*A)**.6 for A in B];tube(f"{A.name}_lipU",[D(A*C*.98,G(A)+.0085,.0022)for A in B],R,.0042,P,A.neck);tube(f"{A.name}_lipL",[D(A*C*.9,H(A)-.0105,.0028)for A in B],R,.0058,P,A.neck)
	if F<=.008:tube(f"{A.name}_crease",[D(A*C*1.04,I(A),.0062)for A in B],[.45+.55*(1-A*A)**.4 for A in B],.0046,L,A.neck)
def knit_mat(name,col,kind=_c):
	L='Distance';K='Strength';J='Height';G=bpy.data.materials.new(name);G.use_nodes=_A;M=G.node_tree;B,A=M.nodes,M.links;D=B[_K];D.inputs[_H].default_value=hexc(col);D.inputs[_S].default_value=.78;D.inputs['Sheen Weight'].default_value=.6;H=B.new(_i);C=B.new('ShaderNodeBump');A.new(C.outputs[0],D.inputs['Normal'])
	if kind=='rib':I=B.new(_j);A.new(H.outputs[_O],I.inputs[0]);N=_op(B,A,_W,_op(B,A,_k,I.outputs['X'],I.outputs['Y']),44);A.new(_op(B,A,'ABSOLUTE',_op(B,A,'SINE',N)),C.inputs[J]);C.inputs[K].default_value=.4;C.inputs[L].default_value=.006
	elif kind==_c:E=B.new('ShaderNodeTexVoronoi');E.inputs[_d].default_value=70;E.inputs['Randomness'].default_value=.35;A.new(H.outputs[_O],E.inputs[_X]);A.new(E.outputs[L],C.inputs[J]);C.inputs[K].default_value=.55;C.inputs[L].default_value=.01
	else:F=B.new('ShaderNodeTexNoise');F.inputs[_d].default_value=160;F.inputs['Detail'].default_value=8;A.new(H.outputs[_O],F.inputs[_X]);A.new(F.outputs['Fac'],C.inputs[J]);C.inputs[K].default_value=_B
	return G
def make_beanie(av,col,tilt=(-7,5,0)):
	J='_logo';I='_knit';G=col;A=av;B=empty(A.name+'_beanie',(0,0,.45),A.neck);B.rotation_euler=[R(A)for A in tilt];bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=1,location=(0,.01,.1));C=bpy.context.object;C.name=A.name+I;C.scale=.335,.33,.3;C.parent=B;C.location=0,.01,.1
	for E in C.data.polygons:E.use_smooth=_A
	C.data.materials.append(knit_mat(A.name+I,G,_c));bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=.36,depth=.17,location=(0,0,0));D=bpy.context.object;D.name=A.name+'_cuff';D.parent=B;D.location=0,0,.07;H=D.modifiers.new(_T,_U);H.width=.05;H.segments=6;H.limit_method=_V
	for E in D.data.polygons:E.use_smooth=_A
	D.data.materials.append(knit_mat(A.name+'_rib',G,'rib'));box(A.name+'_patch',(.16,.03,.095),(0,-.36,.07),mat(A.name+'_patchw','#f2f2f0',.5),.014,3,parent=B);plane(A.name+J,.15,.083,(0,-.3765,.07),(R(90),0,0),mat(A.name+J,_F,.5,img='patch.png'),parent=B);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=.07,location=(0,.02,.41));F=bpy.context.object;F.name=A.name+'_pom';F.parent=B;F.location=0,.02,.41
	for E in F.data.polygons:E.use_smooth=_A
	F.data.materials.append(knit_mat(A.name+'_fuzz',G,'fuzz'))
class Avatar:
	def __init__(A,name,skin=_b,shirt='#26324a',shirt_img=_C,pants='#1c2030',shoes='#f2f2f2',face=_Y,hair=_C,beanie=_C,sleeves=_C,loc=(0,0,0),yaw=_D):
		S=beanie;Q=shirt_img;M=face;L=shirt;K=skin;B=name;A.name=B;U=mat(B+'_skin',K,.42,coat=.3);V=mat(B+'_shirt',L,.6);W=mat(B+'_pants',pants,.6);X=mat(B+'_shoe',shoes,.35);Y=mat(B+'_sleeve',sleeves or L,.6);A.root=empty(B+'_root',loc);A.root.rotation_euler[2]=yaw;A.hips=empty(B+'_hips',(0,0,.82),A.root);A.legs=[]
		for(N,D)in((-1,'L'),(1,'R')):E=empty(f"{B}_hip{D}",(N*.15,0,0),A.hips);box(f"{B}_leg{D}",(.28,.3,.72),(0,0,-.38),W,.03,parent=E);box(f"{B}_shoe{D}",(.3,.38,.12),(0,-.04,-.76),X,.04,parent=E);A.legs.append(E)
		A.torso=empty(B+'_torso',(0,0,0),A.hips);box(B+'_body',(.62,.32,.66),(0,0,.33),V,.035,parent=A.torso)
		if Q:plane(B+'_print',.6,.64,(0,-.1605,.33),(R(90),0,0),mat(B+'_shirt_img',L,.6,img=Q),parent=A.torso)
		A.arms=[]
		for(N,D)in((-1,'L'),(1,'R')):E=empty(f"{B}_sh{D}",(N*.46,0,.6),A.torso);box(f"{B}_sleeve{D}",(.28,.3,.3),(0,0,-.12),Y,.03,parent=E);box(f"{B}_arm{D}",(.27,.29,.42),(0,0,-.46),U,.035,parent=E);A.arms.append(E)
		A.neck=empty(B+'_neck',(0,0,.68),A.torso);bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.3,depth=.56,location=(0,0,0));F=bpy.context.object;F.name=B+'_head';G=F.modifiers.new(_T,_U);G.width=.1;G.segments=8;G.limit_method=_V;G.harden_normals=_A
		for Z in F.data.polygons:Z.use_smooth=_A
		F.data.materials.append(head_mat(B,K,M));F.parent=A.neck;F.location=0,0,.31;A.head=F;face3d(A,M);mouth3d(A,M,K)
		if S:make_beanie(A,S)
		if hair=='spiky':
			O=mat(B+'_hair','#15121a',.5);box(B+'_hairbase',(.66,.62,.16),(0,.02,.6),O,.06,4,parent=A.neck);P=random.Random(len(B))
			for H in range(22):I=P.random()*math.tau;J=P.random();T=.08+J*.18;bpy.ops.mesh.primitive_cone_add(vertices=5,radius1=.12,depth=.42,location=(math.cos(I)*T,math.sin(I)*T*.9+.06,.64+(1-J)*.08));C=bpy.context.object;C.name=f"{B}_spike{H}";C.data.materials.append(O);C.parent=A.neck;C.rotation_euler=-math.sin(I)*(.4+J*.9)-.25,math.cos(I)*(.4+J*.9),P.random()
			for H in range(7):bpy.ops.mesh.primitive_cone_add(vertices=5,radius1=.09,depth=.3,location=((H-3)*.085,-.24,.6));C=bpy.context.object;C.data.materials.append(O);C.parent=A.neck;C.rotation_euler=2.,(H-3)*.12,0
	def pose(A,arms=((0,0,0),(0,0,0)),legs=((0,0,0),(0,0,0)),head=(0,0,0),torso=(0,0,0)):
		B=lambda v:tuple(math.radians(A)for A in v)
		for(C,D)in zip(A.arms,arms):C.rotation_euler=B(D)
		for(C,D)in zip(A.legs,legs):C.rotation_euler=B(D)
		A.neck.rotation_euler=B(head);A.torso.rotation_euler=B(torso)
def light(kind,loc,energy,col=_F,size=_B,target=_C,name=_C):
	D=target;A=kind;B=bpy.data.lights.new(name or A,A);B.energy=energy;B.color=hexc(col)[:3]
	if A==_I:B.size=size
	if A in(_G,'SPOT'):B.shadow_soft_size=size
	C=bpy.data.objects.new(name or A,B);bpy.context.collection.objects.link(C);C.location=loc
	if D is not _C:C.rotation_euler=(Vector(D)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
	return C
def camera(loc,target,lens=28,fstop=2.8):D='cam';A=bpy.data.cameras.new(D);A.lens=lens;B=bpy.data.objects.new(D,A);bpy.context.collection.objects.link(B);B.location=loc;C=Vector(target)-Vector(loc);B.rotation_euler=C.to_track_quat('-Z','Y').to_euler();A.dof.use_dof=_A;A.dof.aperture_fstop=fstop;A.dof.focus_distance=C.length;bpy.context.scene.camera=B;return B
def setup_render(w=1080,h=1920,samples=64,pct=50):
	C=samples;A=bpy.context.scene;E=os.environ.get('BLOCKY_ENGINE','eevee').lower()=='cycles';A.render.resolution_x,A.render.resolution_y,A.render.resolution_percentage=w,h,pct
	if E:
		A.render.engine='CYCLES';B=A.cycles;B.device='CPU';B.samples=C;B.use_adaptive_sampling=_A;B.adaptive_threshold=.05;B.use_denoising=_A
		try:B.denoiser='OPENIMAGEDENOISE'
		except Exception:0
		B.max_bounces=4;B.diffuse_bounces=2;B.glossy_bounces=2;B.transmission_bounces=2;B.transparent_max_bounces=4;B.caustics_reflective=_E;B.caustics_refractive=_E;A.render.use_persistent_data=_A
	else:
		for F in('BLENDER_EEVEE','BLENDER_EEVEE_NEXT'):
			try:A.render.engine=F;break
			except Exception:0
		G=A.eevee
		for(H,I)in(('taa_render_samples',C),('use_raytracing',_A),('use_shadows',_A),('use_gtao',_A),('fast_gi_method','GLOBAL_ILLUMINATION'),('use_fast_gi',_A)):
			try:setattr(G,H,I)
			except Exception:0
	try:A.view_settings.view_transform='AgX';A.view_settings.look='AgX - Medium High Contrast';A.view_settings.exposure=.1
	except Exception:0
	A.world=A.world or bpy.data.worlds.new('w');A.world.use_nodes=_A;D=A.world.node_tree.nodes['Background'];D.inputs[0].default_value=hexc('#1a1638');D.inputs[1].default_value=.35
clear();setup_render(samples=SAMPLES,pct=PCT);W,D,H=3.,3.,2.9;floor=mat('floor','#8a5a36',.55);nt=floor.node_tree;b=nt.nodes[_K];bk=nt.nodes.new('ShaderNodeTexBrick');bk.inputs[_d].default_value=4.;bk.offset=.5;bk.inputs['Brick Width'].default_value=1.4;bk.inputs['Row Height'].default_value=.16;bk.inputs['Mortar Size'].default_value=.004;bk.inputs['Color1'].default_value=hexc('#9a6236');bk.inputs['Color2'].default_value=hexc('#c0844c');bk.inputs['Mortar'].default_value=hexc('#3a2010');nt.links.new(bk.outputs[_N],b.inputs[_H]);box('floor',(2*W,2*D,.1),(0,0,-.05),floor,0);wall=mat('wall','#3a2c6a',.8);box('wall_back',(2*W,.1,H),(0,D,H/2),wall,0);box('wall_L',(.1,2*D,H),(-W,0,H/2),wall,0);box('wall_R',(.1,2*D,H),(W,0,H/2),wall,0);box('ceiling',(2*W,2*D,.1),(0,0,H+.05),mat('ceil','#241a44',.9),0);box('win_frame',(1.9,.14,1.5),(-1.2,D-.04,1.55),mat(_Q,_e,.5),.02);plane('city',1.7,1.3,(-1.2,D-.12,1.55),(R(90),0,0),mat('city',_F,.5,emit=_L,strength=2.2,img='city.png'));box('mullion_v',(.05,.16,1.4),(-1.2,D-.06,1.55),mat(_Q,_e,.5),.01);box('mullion_h',(1.8,.16,.055),(-1.2,D-.06,1.55),mat(_Q,_e,.5),.01)
for i in range(6):box(f"slat{i}",(1.8,.05,.035),(-1.2,D-.18,2.25-i*.07),mat('slat','#c8c4d8',.5),.008)
LEDM=mat('ledm',_R,.5,emit=_R,strength=18);LEDC=mat('ledc',_f,.5,emit=_f,strength=14);box('led_top',(2*W-.2,.04,.04),(0,D-.08,H-.08),LEDM,0);box('led_topL',(.04,2*D-.2,.04),(-W+.08,0,H-.08),LEDM,0);box('led_bot',(2*W-.2,.04,.03),(0,D-.08,.06),LEDC,0);plane(_n,.62,.92,(1.4,D-.06,1.65),(R(90),0,0),mat(_n,_F,.6,img='poster.png'));box('poster_fr',(.7,.03,_B),(1.4,D-.04,1.65),mat('pfr','#141018',.4),.01)
if SHOT in(_J,'kidface'):
	bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(.3,.6,H-.55));o=bpy.context.object;o.scale=.32,.32,.1;o.data.materials.append(mat('lamp','#ffcc44',.35,emit=_o,strength=3))
	for p in o.data.polygons:p.use_smooth=_A
	box('cord',(.015,.015,.45),(.3,.6,H-.25),mat('cord','#101010',.5),0);ball_m=mat('ball','#e0702a',.55);kid=Avatar(_J,skin=_b,shirt=_p,shirt_img='jersey.png',pants='#1a1f30',shoes='#eef6ff',face=_Z,beanie='#4f8fff',sleeves=_p,loc=(0,.6,0),yaw=R(-4));kid.pose(arms=((-40,38,0),(-50,-14,0)),legs=((0,24,0),(0,-24,0)),head=(6,0,0),torso=(16,0,0));kid.hips.location.z=.66
	def ball(loc,r=.17):
		bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=r,location=loc);A=bpy.context.object
		for C in A.data.polygons:C.use_smooth=_A
		A.data.materials.append(ball_m);D=mat('seam','#2a1410',.6)
		for E in((0,0,0),(R(90),0,0),(0,R(90),0)):bpy.ops.mesh.primitive_torus_add(major_radius=r*1.002,minor_radius=r*.035,location=(0,0,0),rotation=E);B=bpy.context.object;B.data.materials.append(D);B.parent=A
		return A
	bl=ball((.22,-.05,.2));box('bed',(1.6,2.,.45),(-2.1,1.7,.25),mat('bed','#2d4a8a',.8),.06)
	if SHOT==_J:cam=camera((.3,-1.45,.4),(.05,.55,1.05),lens=20,fstop=2.2)
	else:cam=camera((.08,-_B,1.66),(_D,.5,1.55),lens=33,fstop=2.2)
	light(_I,(-1.2,2.4,1.6),260,_q,1.6,target=(0,.5,_B),name='moon');light(_I,(1.6,-1.2,2.2),70,'#ffd7a8',1.2,target=(0,.6,1.2),name='key');light(_G,(1.4,1.8,2.4),260,_R,.4,name='rim_m');light(_G,(-1.6,1.6,.4),40,_f,.3,name='rim_c');light(_G,(.3,.6,H-.7),60,_o,.3,name='pendant')
else:BED=mat('bedsheet','#3a5ab0',.85);box('mattress',(1.3,2.1,.32),(.1,.6,.38),mat('matt','#e8e4f2',.7),.06);box(_Q,(1.4,2.2,.25),(.1,.6,.14),mat('bedfr','#3a2418',.5),.03);box('headboard',(1.45,.12,.9),(.1,1.7,.6),mat('hb','#5a3424',.45),.04);box(_r,(.8,.45,.18),(.1,1.35,.62),mat(_r,'#f2f0f8',.8),.08,4);nb=Avatar('nb',skin='#c08a62',shirt='#9a9aa8',pants='#555566',face=_a,hair='spiky',loc=(.1,1.42,.7),yaw=0);nb.root.rotation_euler=R(-90),0,0;nb.root.location=.1,-.46,.72;nb.pose(arms=((0,-15,0),(0,15,0)));box('blanket',(1.36,1.6,.24),(.1,.2,.84),BED,.08,4);box('nightstand',(.5,.45,.55),(-.95,1.4,.28),mat('ns','#4a2c1e',.45),.03);box('clockbox',(.36,.14,.16),(-.95,1.38,.64),mat('clk',_l,.35),.02);plane('clockface',.32,.14,(-.95,1.3,.64),(R(90),0,0),mat('clockf',_F,.4,emit=_L,strength=3,img='clock.png'));cam=camera((.3,.2,2.),(.1,1.3,.75),lens=30,fstop=2.4);light(_I,(-1.2,2.4,1.8),120,_q,1.6,target=(.1,1.3,.8),name='moon');light(_G,(-.95,1.2,.85),8,'#ff4030',.2,name='clockglow');light(_G,(1.3,2.2,2.3),90,_R,.5,name='rim_m');light(_I,(.8,-.2,2.4),22,'#ffe2c4',_B,target=(.1,1.4,.8),name='key')
sc=bpy.context.scene;os.makedirs(os.path.dirname(OUT),exist_ok=_A);sc.render.filepath=OUT;bpy.ops.render.render(write_still=_A);print('RENDERED',OUT)