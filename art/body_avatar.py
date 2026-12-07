"""Clothed educational child avatar, inspired by visible hair and pose.
No photograph or biometric reconstruction is embedded in these assets.
"""
import bpy,math
from mathutils import Vector

def build(mat,box,uv,cyl,curve,lathe):
 skin=mat('Warm skin',(.56,.31,.16),rough=.62)
 hair=mat('Dark brown hair',(.045,.022,.010),rough=.62)
 hairlight=mat('Hair lock highlights',(.075,.035,.016),rough=.65)
 shirt=mat('Explorer teal shirt',(.09,.39,.39),rough=.75)
 shorts=mat('Golden yellow shorts',(.95,.58,.015),rough=.7)
 white=mat('Cream shoes and eye whites',(.89,.87,.76),rough=.55)
 pupil=mat('Brown eyes',(.035,.016,.008),rough=.3)
 mouth=mat('Warm smile',(.25,.085,.045),rough=.7)
 def limb(name,a,b,r,m):
  a,b=Vector(a),Vector(b);o=cyl(name,(a+b)/2,r,(b-a).length,m);o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();uv(name+' joint A',a,(r,r,r),m);uv(name+' joint B',b,(r,r,r),m)
 # Full-body proportions and friendly open-arm stance. Front faces Blender -Y.
 uv('T-shirt torso',(0,0,.10),(.40,.24,.56),shirt)
 cyl('Neck',(0,0,.66),.14,.28,skin)
 uv('Head',(0,-.015,1.10),(.36,.31,.43),skin)
 for s in [-1,1]:
  uv('Ear',(s*.35,0,1.08),(.085,.07,.12),skin)
  limb('Short sleeve',(s*.29,0,.43),(s*.54,0,.30),.17,shirt)
  limb('Arm',(s*.53,0,.30),(s*.98,-.02,.14),.105,skin)
  uv('Hand',(s*1.08,-.03,.13),(.16,.075,.10),skin)
  uv('Thumb',(s*1.02,-.07,.20),(.07,.055,.075),skin)
  box('Shorts leg',(s*.205,0,-.49),(.37,.43,.45),shorts,.09)
  limb('Leg',(s*.21,0,-.66),(s*.23,0,-1.10),.12,skin)
  uv('Shoe',(s*.23,-.075,-1.20),(.17,.28,.12),white)
  uv('Eye white',(s*.13,-.293,1.13),(.085,.035,.05),white)
  uv('Iris',(s*.13,-.326,1.13),(.038,.014,.039),pupil)
  uv('Eye sparkle',(s*.13-.011,-.339,1.143),(.012,.007,.012),white)
  curve('Eyebrow',[(s*.13+d,-.298,1.22+.014*math.sin((d+.08)/.16*math.pi)) for d in [-.075,-.04,0,.04,.075]],hair,.012)
 uv('Nose',(0,-.316,1.02),(.055,.06,.065),skin)
 curve('Gentle smile',[(x,-.292, .92+.045*(x/.11)**2) for x in [-.11,-.08,-.04,0,.04,.08,.11]],mouth,.009)
 # Sculpted bowl-cut cap, lower in the back, with a fringe at the forehead.
 n=64;rings=14;vs=[];faces=[]
 for k in range(rings+1):
  for j in range(n):
   a=j*2*math.pi/n
   limit=1.38+.40*(math.sin(a)+1)/2
   theta=.001+(limit-.001)*k/rings
   vs.append((.38*math.sin(theta)*math.cos(a),.335*math.sin(theta)*math.sin(a),1.15+.43*math.cos(theta)))
 for k in range(rings):
  for j in range(n):a=k*n+j;b=k*n+(j+1)%n;faces.append((a,b,b+n,a+n))
 me=bpy.data.meshes.new('Hair cap');me.from_pydata(vs,[],faces);me.update();o=bpy.data.objects.new('Brown bowl-cut hair',me);bpy.context.collection.objects.link(o);o.data.materials.append(hair)
 for p in me.polygons:p.use_smooth=True
 for i in range(11):
  x=(i-5)*.055
  o=uv('Soft fringe lock',(x,-.26+abs(x)*.25,1.31),(.048,.075,.18-abs(x)*.10),hairlight if i%3==0 else hair);o.rotation_euler[1]=-.18+x*.7
 # Simple sewn magnifier badge instead of text.
 bpy.ops.mesh.primitive_torus_add(major_radius=.065,minor_radius=.012,major_segments=24,minor_segments=8,location=(-.14,-.235,.28),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(shorts)
 curve('Magnifier badge handle',[(-.095,-.244,.235),(-.045,-.244,.18)],shorts,.013)
