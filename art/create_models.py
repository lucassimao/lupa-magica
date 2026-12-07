import bpy, math, os
from mathutils import Vector
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def mat(name,color,metal=0,rough=.35,alpha=1):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,alpha);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,alpha);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough;p.inputs['Alpha'].default_value=alpha
 if alpha<1:m.blend_method='BLEND';m.use_screen_refraction=True
 return m
def smooth(o,m):
 o.data.materials.append(m)
 if o.type=='MESH':
  for p in o.data.polygons:p.use_smooth=True
 return o
def bevel(o,w=.08):
 b=o.modifiers.new('Soft crafted edges','BEVEL');b.width=w;b.segments=4
 o.modifiers.new('Weighted normals','WEIGHTED_NORMAL');return o
def box(name,loc,scale,m,w=.08):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=scale;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);smooth(o,m);bevel(o,w);return o
def uv(name,loc,scale,m):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,location=loc);o=bpy.context.object;o.name=name;o.scale=scale;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return smooth(o,m)
def cyl(name,loc,r,depth,m,rotation=(0,0,0)):
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=depth,location=loc,rotation=rotation);o=bpy.context.object;o.name=name;bevel(o,.025);return smooth(o,m)
def curve(name,pts,m,r=.008):
 c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=2;s=c.splines.new('POLY');s.points.add(len(pts)-1)
 for p,v in zip(s.points,pts):p.co=(*v,1)
 o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);o.data.materials.append(m);return o
def lathe(name,profile,m):
 n=96;vs=[(r*math.cos(j*2*math.pi/n),r*math.sin(j*2*math.pi/n),z) for r,z in profile for j in range(n)];fs=[]
 for k in range(len(profile)-1):
  for j in range(n):a=k*n+j;b=k*n+(j+1)%n;fs.append((a,b,b+n,a+n))
 me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);return smooth(o,m)
def clear():bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def export(name):
 if os.environ.get('ONLY_MODEL') and os.environ['ONLY_MODEL'] != name:return
 # Apply modifiers and curves so GLB exactly matches the authored meshes.
 bpy.ops.object.select_all(action='SELECT');bpy.context.view_layer.objects.active=list(bpy.context.selected_objects)[0];bpy.ops.object.convert(target='MESH')
 # Merge static truck parts by material to reduce browser draw calls.
 if name in ('plastic','body'):
  groups={}
  for obj in list(bpy.context.selected_objects):
   key=obj.data.materials[0].name if obj.data.materials else 'unpainted'
   groups.setdefault(key,[]).append(obj)
  for key,objects in groups.items():
   bpy.ops.object.select_all(action='DESELECT')
   for obj in objects:obj.select_set(True)
   bpy.context.view_layer.objects.active=objects[0]
   if len(objects)>1:bpy.ops.object.join()
   bpy.context.object.name=key
  bpy.ops.object.select_all(action='SELECT')
 bpy.ops.export_scene.gltf(filepath=f'{ROOT}/public/models/{name}.glb',export_format='GLB',use_selection=True)
 # Add an editable studio scene, excluded from the GLB above.
 floor=mat('Warm studio floor',(.83,.86,.79),rough=.75);box('Studio plinth',(0,0,-1.55),(200,200,.1),floor,.01)
 scene=bpy.context.scene;scene.render.engine='CYCLES';scene.cycles.samples=128 if name=='plastic' else 64;scene.cycles.use_denoising=False
 scene.world.color=(.32,.32,.32)
 for loc,power,size in [((3,-4,6),650,4),((-4,-1,3),450,3),((1,4,5),800,3)]:
  bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(Vector((0,0,0))-o.location).to_track_quat('-Z','Y').to_euler()
 bpy.ops.object.camera_add(location=(3,-5,3));cam=bpy.context.object;cam.rotation_euler=(Vector((0,0,0))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=5.4 if name=='plastic' else 4.5;scene.camera=cam
 scene.render.resolution_x=700;scene.render.resolution_y=700;scene.render.resolution_percentage=100;scene.render.image_settings.file_format='PNG';scene.render.filepath=f'{ROOT}/art/{name}.png'
 bpy.ops.wm.save_as_mainfile(filepath=f'{ROOT}/art/{name}.blend');bpy.ops.render.render(write_still=True)
clear()
glass=mat('Glass • pale clear blue',(.65,.85,.9),rough=.12,alpha=.23);water=mat('Water • clean turquoise',(.12,.58,.73),rough=.12,alpha=.82)
lathe('Glass with rounded lip and thick base',[(0,-1),(.60,-1),(.66,-.97),(.69,-.90),(.83,.94),(.83,.99),(.80,1.01),(.77,.98),(.64,-.81),(.60,-.87),(0,-.87)],glass)
lathe('Water volume and meniscus',[(0,-.85),(.61,-.85),(.74,.47),(.745,.49),(.73,.475),(0,.475)],water)
export('water')
clear()
wood=mat('Warm maple',(.61,.35,.15),rough=.55);grain=mat('Maple growth grain',(.36,.17,.06),rough=.7);lightgrain=mat('Golden grain',(.73,.47,.24),rough=.6)
box('Solid rounded maple block',(0,0,0),(1.8,1.5,1.8),wood,.11)
for i in range(19):
 z=-.77+i*.085
 curve('Fine continuous wood grain',[(x,-.765,z+.014*math.sin(x*6+i)+.012*math.sin(x*13+i)) for x in [-.79+j*1.58/60 for j in range(61)]],grain if i%3 else lightgrain,.004 if i%3 else .009)
for k in range(1,12):
 r=k*.063
 curve('End grain growth ring',[(math.cos(a)*r*1.1,math.sin(a)*r,.912) for a in [j*2*math.pi/100 for j in range(101)]],grain,.004)
for i in range(15):
 y=-.63+i*.09
 curve('Side grain',[(.912,y+.012*math.sin(z*7+i),z) for z in [-.77+j*1.54/40 for j in range(41)]],grain,.004)
export('wood')
clear()
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from monster_truck import build
build(mat,box,uv,cyl,curve,lathe)
export('plastic')
clear()
metal=mat('Polished brushed aluminum',(.67,.74,.79),metal=1,rough=.22)
# Concave bowl: radial elliptical surface, with thickness and a rounded lip.
vs=[(0,.67,-.18)];fs=[];rings=16;n=80
for k in range(1,rings+1):
 r=k/rings
 for j in range(n):
  a=j*2*math.pi/n;vs.append((.62*r*math.cos(a),.67+.81*r*math.sin(a),-.18+.29*r*r))
for j in range(n):fs.append((0,1+j,1+(j+1)%n))
for k in range(rings-1):
 for j in range(n):a=1+k*n+j;b=1+k*n+(j+1)%n;fs.append((a,a+n,b+n,b))
me=bpy.data.meshes.new('Concave spoon bowl');me.from_pydata(vs,[],fs);me.update();o=bpy.data.objects.new('Real concave aluminum bowl',me);bpy.context.collection.objects.link(o);smooth(o,metal);solid=o.modifiers.new('Metal thickness','SOLIDIFY');solid.thickness=.045;bevel(o,.018)
box('Rounded handle',(0,-.94,.07),(.22,1.92,.085),metal,.065)
uv('Handle rounded end',(0,-1.86,.07),(.15,.20,.048),metal)
export('metal')

clear()
from body_avatar import build as build_body
build_body(mat,box,uv,cyl,curve,lathe)
export('body')
