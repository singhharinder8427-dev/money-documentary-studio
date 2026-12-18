import bpy as b, math as m
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.engine='CYCLES';s.cycles.samples=8;s.cycles.use_denoising=False;s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
s.world=b.data.worlds.new("daylight");s.world.color=(.52,.6,.67)
mat={}
for key,rgb in dict(sea='216667',dark='123c48',brass='f2a642',cream='fff0ce',floor='dbbe9b',copper='996033',steel='73959a',red='a7382b',white='fffcef').items():
 a=b.data.materials.new(key);a.diffuse_color=[(v/255)**2.2 for v in bytes.fromhex(rgb)]+[1];a.metallic=.43 if key in ('brass','steel') else .04;a.roughness=.39;mat[key]=a
def end(f,d):
 o=b.context.object;o.data.materials.append(mat[f])
 if d:
  mod=o.modifiers.new('edge','BEVEL');mod.width=d;mod.segments=3;mod.harden_normals=True
 return o
def box(x,y,z,w,h,d,f,k=.025):
 b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=b.context.object
 for v in o.data.vertices:v.co.x*=w;v.co.y*=h;v.co.z*=d
 return end(f,k)
def disk(x,y,z,r,d,f):
 b.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=d,location=(x,y,z),rotation=(m.pi/2,0,0));end(f,.025)
def ring(y,r,w,f):
 b.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=w,major_segments=96,location=(1.55,y,2.16),rotation=(m.pi/2,0,0));end(f,0)
box(0,4.5,3,17,.4,7,'sea')
for i in range(-7,8):
 for j in range(-4,4):box(i*1.42,j*1.42,-.085,1.416,1.416,.17,'floor' if (i+j)%2 else 'cream',.007)
for i in range(-7,7):
 x=i*1.12
 if -1<x<4.35:continue
 for j in range(9):
  z=.4+j*.57
  box(x,4.18,z,1.085,.35,.542,'dark')
  box(x,3.977,z,1.028,.09,.49,'sea')
  box(x,3.91,z,.35,.08,.12,'brass')
  disk(x+.37,3.901,z,.038,.068,'brass')
for x in [-1.15,4.25]:
 box(x,4,3,.24,.71,7,'copper');box(x,3.6,3,.1,.1,7,'brass')
for y,r,f in [(4.13,2.17,'dark'),(3.96,2.04,'brass'),(3.79,1.99,'steel'),(3.60,1.85,'dark'),(3.46,1.72,'sea')]:disk(1.55,y,2.16,r,.22,f)
ring(3.34,1.54,.025,'brass')
for i in range(20):
 t=m.pi*i/10;dx=m.cos(t);dz=m.sin(t)
 disk(1.55+1.92*dx,3.62,2.16+1.92*dz,.064,.15,'cream')
 if i%5==0:box(1.55+1.18*dx,3.28,2.16+1.18*dz,.37,.18,1.26,'steel').rotation_euler.y=m.pi/2-t
ring(3,.78,.074,'brass')
for t in (0,m.pi/3,-m.pi/3):box(1.55,3,2.16,1.58,.09,.083,'brass').rotation_euler.y=t
disk(1.55,3,2.16,.27,.34,'dark');disk(1.55,2.79,2.16,.19,.14,'brass')
for z in (1.12,3.2):box(3.38,3.47,z,.81,.45,.31,'brass',.06)
for x,y in [(3.2,1.6),(3.65,.47),(-3.42,2.1)]:
 box(x,y,.4,1.16,.94,.8,'copper')
 for z in [.1,.7]:box(x,y,z,1.21,.99,.08,'brass')
 for j in range(3):
  for k in range(3-j):box(x+(k-(2-j)/2)*.34,y,.9+.18*j,.33,.7,.17,'brass')
def aim(o,v):o.rotation_euler=(Vector(v)-o.location).to_track_quat('-Z','Y').to_euler()
for pos,pow,size,color in [((-4,-2,6),1050,4,(1,.83,.6)),((4,-1,5),590,3,(.75,.91,1)),((0,3,6),480,3,(1,.91,.68))]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=pow;o.data.size=size;o.data.color=color;aim(o,(0,3,1))
b.ops.object.camera_add(location=(-2.5,-8,2.65));s.camera=b.context.object;s.camera.data.lens=36;aim(s.camera,(0,2,1.92));s.render.filepath='/workspace/work/look/background.png';b.ops.render.render(write_still=True)
