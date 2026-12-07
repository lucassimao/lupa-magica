"""Reference-inspired monster pickup, built from the user's three toy photos.
Geometry and decoration are authored here; photographs are not distributed.
"""
import bpy, math, random
from mathutils import Vector

def build(mat,box,uv,cyl,curve,lathe):
 yellow=mat('Safety yellow chassis and roll cage',(.86,.65,.006),rough=.32)
 grey=mat('Warm graphite painted diecast',(.15,.16,.13),metal=.35,rough=.38)
 edge=mat('Exposed pewter edge trim',(.44,.45,.38),metal=.65,rough=.32)
 black=mat('Charcoal flame graphics',(.025,.028,.022),rough=.42)
 gold=mat('Yellow flame graphics',(.85,.61,.015),rough=.38)
 rubber=mat('Black rubber tires',(.015,.019,.018),rough=.62)
 treadmat=mat('Raised chevron tire tread',(.025,.029,.027),rough=.52)
 rim=mat('Graphite beadlock rings',(.10,.12,.105),metal=.38,rough=.5)
 steel=mat('Polished axles and suspension',(.5,.55,.54),metal=.9,rough=.24)
 glass=mat('Amber yellow glazing',(.69,.48,.008),metal=.1,rough=.16,alpha=.78)
 dark=mat('Dark interior',(.035,.04,.025),rough=.65)
 def beam(name,a,b,r,m):return curve(name,[a,b],m,r)
 def panel(name,verts,m):
  me=bpy.data.meshes.new(name);me.from_pydata(verts,[],[tuple(range(len(verts)))]);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);o.data.materials.append(m);return o
 # Raised yellow chassis, exposed silver axle assemblies, driveshafts and shocks.
 box('Yellow ladder chassis',(0,0,-.02),(2.85,.87,.25),yellow,.07)
 for y in [-.42,.42]:box('Yellow chassis side rail',(0,y,-.12),(2.8,.11,.24),yellow,.035)
 for x in [-1.07,1.07]:
  cyl('Exposed cross axle',(x,0,-.57),.08,2.6,steel,(math.pi/2,0,0));uv('Differential housing',(x,0,-.57),(.19,.22,.17),steel)
  for y in [-.65,.65]:
   beam('Suspension shock',(x-.15,y,-.53),(x+.2,y*.7,.15),.055,steel)
   beam('Yellow suspension link',(x+.27,y,-.5),(x-.38,y*.65,-.05),.045,yellow)
 beam('Center driveshaft',(-1.07,0,-.57),(1.07,0,-.57),.05,steel)
 # Main body: hood at front (+X), a cab with open-looking amber windows and a pickup bed.
 box('Cab lower shell',(-.04,0,.42),(1.13,1.30,.46),grey,.07)
 box('Long sloped hood',(1.02,0,.58),(1.20,1.31,.33),grey,.095)
 box('Front grille surround',(1.64,0,.48),(.11,1.32,.34),edge,.045)
 box('Black horizontal grille',(1.704,0,.51),(.016,1.12,.135),black,.015)
 box('Yellow front bumper',(1.65,0,.19),(.18,1.16,.18),yellow,.055)
 for y in [-.64,.64]:
  box('Rear bed wall',(-1.02,y,.56),(1.22,.095,.42),grey,.035)
  box('Metal bed rim',(-1.02,y,.79),(1.31,.11,.09),edge,.025)
  box('Door shoulder trim',(-.04,y,.72),(1.1,.055,.07),edge,.018)
  box('Door handle',(-.3,y*1.06,.62),(.17,.025,.035),edge,.01)
 box('Tailgate',(-1.63,0,.56),(.1,1.32,.43),grey,.04)
 box('Tailgate top rim',(-1.64,0,.79),(.1,1.34,.09),edge,.025)
 box('Deep dark bed floor',(-1.03,0,.37),(1.12,1.16,.065),dark,.015)
 # Roof and raked windshield. Glazing is a closed cabin wedge, framing follows its edges.
 box('Flame-painted cab roof',(-.12,0,1.31),(.93,1.16,.09),grey,.055)
 panel('Amber windshield',[(.38,-.55,1.28),(.38,.55,1.28),(.61,.6,.75),(.61,-.6,.75)],glass)
 panel('Amber rear window',[(-.59,-.55,1.27),(-.59,.55,1.27),(-.61,.60,.76),(-.61,-.60,.76)],glass)
 for s in [-1,1]:
  panel('Amber side window',[(-.57,s*.56,1.27),(.34,s*.56,1.27),(.57,s*.61,.78),(-.59,s*.61,.78)],glass)
  beam('Front cab pillar',(.37,s*.56,1.29),(.62,s*.64,.74),.043,edge)
  beam('Rear cab pillar',(-.59,s*.56,1.29),(-.61,s*.64,.74),.047,grey)
  beam('Window sill',(-.61,s*.64,.75),(.62,s*.64,.75),.036,edge)
  box('Interior seat',(-.23,s*.30,.85),(.22,.3,.37),yellow,.045)
 beam('Windshield lower frame',(.62,-.64,.74),(.62,.64,.74),.042,edge)
 beam('Windshield top frame',(.37,-.57,1.29),(.37,.57,1.29),.035,edge)
 # Distinctive exposed yellow crossed roll cage in the bed.
 for y in [-.43,.43]:
  beam('Bed upper yellow tube',(-1.51,y,.94),(-.63,y,.94),.055,yellow)
  beam('Bed cage diagonal',(-1.51,y,.40),(-.68,y,.94),.05,yellow)
  beam('Bed rear upright',(-1.51,y,.43),(-1.51,y,.94),.05,yellow)
 beam('Cross brace one',(-1.47,-.43,.94),(-.66,.43,.94),.055,yellow)
 beam('Cross brace two',(-1.47,.43,.94),(-.66,-.43,.94),.055,yellow)
 # Authored flowing camouflage/flame decals in yellow and charcoal on the flat painted surfaces.
 rng=random.Random(27)
 def flames(name,mapping,u0,u1,v0,v1,count,normal=(0,0,1)):
  for i in range(count):
   u=rng.uniform(u0,u1);v=rng.uniform(v0+.04,v1-.04);length=rng.uniform(.24,.66);width=rng.uniform(.06,.14);end=min(u1,u+length)
   vs=[]
   for side in [1,-1]:
    ts=[j/12 for j in range(13)]
    if side==-1:ts.reverse()
    for t in ts:
     center=v+math.sin(t*5+i)*.035*t
     w=width*(1-t)**.7*(.65+.35*math.sin(t*8+i))
     point=mapping(u+(end-u)*t,max(v0,min(v1,center+side*w)));vs.append(tuple(point[k]+normal[k]*i*.00012 for k in range(3)))
   panel(name+str(i),vs,gold if i%3 else black)
 flames('Hood flame ',lambda u,v:(u,v,.750),.49,1.51,-.53,.53,34)
 flames('Roof flame ',lambda u,v:(u,v,1.358),-.51,.25,-.49,.49,22)
 for s in [-1,1]:
  flames('Door flame ',lambda u,v:(u,s*.657,v),-.53,.43,.24,.68,19,(0,s,0))
  flames('Bed flame ',lambda u,v:(u,s*.691,v),-1.53,-.47,.40,.72,23,(0,s,0))
 # Huge tires, actual hollow center profiles and V-shaped tread lugs.
 for x in [-1.07,1.07]:
  for y in [-1.03,1.03]:
   z=-.55
   profile=[(.36,-.36),(.51,-.38),(.69,-.31),(.77,-.21),(.79,0),(.77,.21),(.69,.31),(.51,.38),(.36,.36),(.34,.27),(.34,-.27),(.36,-.36)]
   o=lathe('Oversized hollow rubber tire',profile,rubber);o.rotation_euler[0]=math.pi/2;o.location=(x,y,z)
   # Lug mesh following the curved tire surface, split at the chevron point.
   for j in range(20):
    theta=j*2*math.pi/20
    for side in [-1,1]:
     vs=[]
     for depth in [0,.065]:
      for v,delta in [(0,-.04),(0,.075),(side*.30,.22),(side*.32,.11)]:
       a=theta+delta;r=.79-.07*(abs(v)/.32)**2+depth
       vs.append((x+r*math.cos(a),y+v,z+r*math.sin(a)))
     faces=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
     me=bpy.data.meshes.new('Chevron lug');me.from_pydata(vs,[],faces);me.update();o=bpy.data.objects.new('Chevron tread',me);bpy.context.collection.objects.link(o);o.data.materials.append(treadmat)
     mod=o.modifiers.new('Soft tread edges','BEVEL');mod.width=.012;mod.segments=2;o.modifiers.new('Tread normals','WEIGHTED_NORMAL')
   sign=1 if y>0 else -1
   o=lathe('Dark recessed wheel barrel',[(.0,-.13),(.33,-.13),(.35,.0),(.35,.13),(.30,.13),(.27,-.06),(.0,-.06)],black);o.rotation_euler[0]=math.pi/2;o.location=(x,y+sign*.20,z)
   o=lathe('Beadlock ring',[(.35,-.018),(.45,-.018),(.45,.018),(.35,.018),(.35,-.018)],rim);o.rotation_euler[0]=math.pi/2;o.location=(x,y+sign*.366,z)
   for j in range(16):
    a=j*2*math.pi/16
    uv('Beadlock bolt',(x+.407*math.cos(a),y+sign*.389,z+.407*math.sin(a)),(.018,.012,.018),steel)
