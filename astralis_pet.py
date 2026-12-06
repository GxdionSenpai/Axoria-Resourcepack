"""Original Axoria Astralis pet: procedural artwork and animated voxel geometry.
Inspired by the owner's reference image, no extracted Fortnite assets.
"""
import math,json,random
from io import BytesIO
from PIL import Image
from mew_pet import compose,mv,add,euler,I

FACES=("north","south","west","east","up","down")
parts=[]
def box(name,lo,hi,kind="galaxy",bone="body",angles=(0,0,0)):
    parts.append((name,lo,hi,kind,bone,angles))
# Softer chibi silhouette built from rounded cross sections. Minecraft item
# models support cuboids, not arbitrary smooth meshes, so use narrow bevel
# strips and smoothly varying radii rather than five large rectangular tiers.
def rounded_band(name,cx,cz,y0,y1,w,d,kind="galaxy",bone="body",fine=False):
    # Disjoint strips form an approximately rounded rectangle in X/Z.
    # A broad flat center keeps the face readable; the shoulders curve away.
    cuts=[0,.68,.89,1] if fine else [0,.76,1]
    depths=[1,.94,.71] if fine else [1,.79]
    box(name+"_center",[cx-w*cuts[1],y0,cz-d],[cx+w*cuts[1],y1,cz+d],kind,bone)
    for k in range(1,len(depths)):
        for sign in (-1,1):
            a,b=sorted((cx+sign*w*cuts[k],cx+sign*w*cuts[k+1]))
            dep=d*depths[k]
            box(name+"_"+str(k)+"_"+str(sign),[a,y0,cz-dep],[b,y1,cz+dep],kind,bone)

# A plump, gently domed body, with the largest step at the hidden underside.
# Middle bands use the same front plane so eyes/crystal sit flush.
for i,(y0,y1,w,d) in enumerate([
    (1.8,2.1,2.58,1.98),(2.1,2.45,3.06,2.27),
    (2.45,2.95,3.43,2.53),(2.95,3.60,3.63,2.74),
    (3.60,9.20,3.72,2.83),(9.20,9.85,3.65,2.74),
    (9.85,10.40,3.48,2.58),(10.40,10.90,3.16,2.35),
    (10.90,11.25,2.73,2.04),(11.25,11.46,2.15,1.67)]):
    rounded_band("body"+str(i),0,0,y0,y1,w,d,fine=True)
for sign in (-1,1):
    # Short rounded ears with a gently curved outward silhouette.
    bone="earL" if sign<0 else "earR"
    for i,(y0,y1,w,d) in enumerate([
        (10.45,11.10,.88,.79),(11.10,11.65,.85,.77),
        (11.65,12.15,.76,.69),(12.15,12.60,.62,.56),
        (12.60,12.95,.45,.42),(12.95,13.16,.25,.25)]):
        rounded_band("crest"+str(sign)+"_"+str(i),sign*(2.03+.09*i),-.30,y0,y1,w,d,"crest",bone)
    # Rounded mitten arms; no separate rectangular hand sticking out.
    bone="armL" if sign<0 else "armR"
    for i,(y0,y1,w,d,shift) in enumerate([
        (4.72,4.96,.38,.38,.54),(4.96,5.30,.62,.62,.56),
        (5.30,5.86,.71,.70,.47),(5.86,6.20,.55,.57,.30),
        (6.20,6.36,.31,.36,.15)]):
        rounded_band("arm"+str(sign)+"_"+str(i),sign*(3.52+shift),.03,y0,y1,w,d,"crest",bone)
    # Rounded stubby feet, retaining a broad level sole and the original
    # leg-bone pivots. All foot bands participate in ground anchoring.
    x=sign*1.63;bone="legL" if sign<0 else "legR"
    for i,(y0,y1,w,d,cz) in enumerate([
        (0,.18,.65,.79,.13),(.18,.48,.86,.96,.13),
        (.48,1.10,.94,1.03,.12),(1.10,1.65,.80,.83,.03),
        (1.65,2.35,.67,.67,0)]):
        rounded_band("foot"+str(sign)+"_"+str(i),x,cz,y0,y1,w,d,"crest",bone)
    # Enlarged, soft rectangular eyes with curved corners. Use one thin
    # depth throughout so they read as eyes rather than stacked blocks.
    x=sign*1.60;y=7.95;z=2.835
    for i,(a,b,w) in enumerate([(-.94,-.77,.57),(-.77,-.53,.81),(-.53,.56,.94),(.56,.79,.81),(.79,.94,.57)]):
        box("eye"+str(sign)+"_"+str(i),[x-w,y+a,z],[x+w,y+b,z+.105],"eye_soft")
    # Glints are small surface details, not protruding eyeball cubes.
    box("glint"+str(sign),[x-.48,y+.30,z+.107],[x-.15,y+.61,z+.13],"glint")
    box("glint_small"+str(sign),[x+.19,y+.08,z+.107],[x+.32,y+.21,z+.13],"glint")
# A gently curved smile.
for i in range(-4,5):
    y=6.57+.014*i*i
    box("smile"+str(i),[i*.13-.067,y,2.836],[i*.13+.067,y+.12,2.90],"mouth")
# A slim raised crystal, without the bulky frame. Three bevelled sections
# follow one diagonal and meet in a tapered silhouette.
for i,(a,b,w,d) in enumerate([(-1.28,-.89,.16,.13),(-.89,-.58,.40,.25),(-.58,.66,.50,.31),(.66,1.00,.35,.23),(1.00,1.28,.13,.12)]):
    mid=(a+b)/2
    theta=math.radians(-18)
    cx=-math.sin(theta)*mid-.12;cy=4.82+math.cos(theta)*mid
    box("gem"+str(i),[cx-w,cy-(b-a)/2,2.84],[cx+w,cy+(b-a)/2,2.84+d],"crystal",angles=(0,0,-18))
box("gem_facet",[-.25,4.18,3.154],[-.12,5.42,3.181],"glint",angles=(0,0,-18))
box("back_star_h",[-.48,6.7,-2.86],[.48,6.87,-2.831],"rim")
box("back_star_v",[-.085,6.26,-2.87],[.085,7.30,-2.832],"rim")

SIZE=1024; TILE=16
assert len(parts)*6 <= (SIZE//TILE)**2
def mix(a,b,t):return tuple(round(x+(y-x)*max(0,min(1,t))) for x,y in zip(a,b))
def color(kind,x,y,z,face,u,v):
    # A continuous procedural nebula, independent of body seams.
    r=math.hypot((x+.4)*.69,(y-6.0)*.39)
    wave=math.sin(x*.72+y*.37+z*.44)+.5*math.sin(y*1.05-z*.71)
    cloud=max(0,min(1,1-r*.57+.16*wave))
    seed=(int((x+20)*13)*73856093)^(int((y+20)*13)*19349663)^(int((z+20)*13)*83492791)
    rng=random.Random(seed)
    if kind=="galaxy":
        c=mix((14,22,82),(117,34,170),cloud)
        c=mix(c,(43,184,220),max(0,(y-8.3)/5)*.8+max(0,math.sin(z*.7+x*.56))*.17)
        c=mix(c,(244,125,236),max(0,cloud-.58)*1.5)
        if rng.random()<.033:c=mix(c,(201,244,255),.75)
    elif kind=="crest":
        c=mix((24,35,111),(54,211,228),max(0,min(1,.3+math.sin(y*.57+x*.82)*.36+v*.45)))
        if rng.random()<.018:c=mix(c,(215,250,255),.65)
    elif kind=="eye_soft":
        # Use model-space Y so the gradient continues across the narrow bands.
        glow=max(0,min(1,(7.75-y)/.74))
        c=mix((7,10,35),(26,203,231),glow**1.5)
    elif kind=="eye_edge":c=mix((9,17,45),(27,154,187),v*.8)
    elif kind=="eye":c=mix((5,8,31),(14,63,103),max(0,v-.38)*1.15)
    elif kind=="glint":c=(238,251,255)
    elif kind=="mouth":c=(12,9,38)
    elif kind=="rim":c=mix((58,182,214),(217,150,255),u)
    else:c=mix((113,87,224),(247,233,255),max(0,min(1,.28+u*.44+(.5 if (int(u*5)+int(v*5))%3==0 else 0))))
    shade={"north":.83,"south":1,"west":.79,"east":.90,"up":1.08,"down":.64}[face]
    if kind in ("glint","crystal","eye","eye_soft","mouth"):shade=1
    return tuple(max(0,min(255,round(k*shade))) for k in c)+(255,)
def uv_data():
    img=Image.new("RGBA",(SIZE,SIZE),(0,0,0,0));uvs=[]
    for i,(_,lo,hi,kind,_,_) in enumerate(parts):
        mapping={}
        for j,face in enumerate(FACES):
            tile=i*6+j;tx=(tile%(SIZE//TILE))*TILE;ty=(tile//(SIZE//TILE))*TILE
            for py in range(TILE):
                for px in range(TILE):
                    u=(px+.5)/TILE;v=(py+.5)/TILE
                    x=lo[0]+(hi[0]-lo[0])*u;y=hi[1]-(hi[1]-lo[1])*v;z=lo[2]+(hi[2]-lo[2])*u
                    if face in ("south","north"):z=hi[2] if face=="south" else lo[2]
                    elif face in ("east","west"):x=hi[0] if face=="east" else lo[0]
                    else:y=hi[1] if face=="up" else lo[1];z=lo[2]+(hi[2]-lo[2])*v
                    img.putpixel((tx+px,ty+py),color(kind,x,y,z,face,u,v))
            mapping[face]={"texture":"#pet","uv":[tx*16/SIZE,ty*16/SIZE,(tx+TILE)*16/SIZE,(ty+TILE)*16/SIZE]}
        uvs.append(mapping)
    out=BytesIO();img.save(out,format="PNG",optimize=True)
    return out.getvalue(),uvs

def model(frame,uvs):
    walking=frame>=8;phase=2*math.pi*(frame%8)/8
    stride=math.sin(phase) if walking else 0
    body=compose((I,[0,0,0]),[0,2,0],[0,0,2.2*stride if walking else .65*math.sin(phase)])
    bones={"body":body,
      "legL":compose((I,[0,0,0]),[-1.63,2.3,0],[stride*21,0,0]),
      "legR":compose((I,[0,0,0]),[1.63,2.3,0],[-stride*21,0,0]),
      "armL":compose(body,[-3.4,5.7,0],[-stride*18,0,3*math.sin(phase)]),
      "armR":compose(body,[3.4,5.7,0],[stride*18,0,-3*math.sin(phase)]),
      "earL":compose(body,[-2.15,10.8,-.38],[0,0,2.5*math.sin(phase)]),
      "earR":compose(body,[2.15,10.8,-.38],[0,0,-2.5*math.sin(phase)])}
    data=[];ground=100
    for i,(name,lo,hi,kind,bone,angles) in enumerate(parts):
        center=[(a+b)/2 for a,b in zip(lo,hi)];half=[(b-a)/2 for a,b in zip(lo,hi)]
        r,t=compose(bones[bone],center,angles)
        pos=add(mv(r,center),t)
        if name.startswith("foot"):ground=min(ground,pos[1]-sum(abs(r[1][k])*half[k] for k in range(3)))
        data.append((i,r,pos,half))
    assert -2<ground<2
    elements=[]
    for i,r,pos,half in data:
        # Keep the pet's feet on the display origin, height ~0.82 blocks.
        pos=[8+pos[0],8+pos[1]-ground,8+pos[2]]
        lo=[round(a-b,5) for a,b in zip(pos,half)];hi=[round(a+b,5) for a,b in zip(pos,half)]
        assert all(-16<=v<=32 for v in lo+hi)
        elements.append({"from":lo,"to":hi,"rotation":dict(zip(("x","y","z"),euler(r)),origin=[round(v,5) for v in pos]),"faces":uvs[i]})
    return {"textures":{"pet":"axoria:item/astralis_pet","particle":"axoria:item/astralis_pet"},"ambientocclusion":False,"elements":elements}
def add_astralis(files):
    texture,uvs=uv_data()
    files["assets/axoria/textures/item/astralis_pet.png"]=texture
    path="assets/minecraft/atlases/items.json"
    atlas=json.loads(files.get(path,b'{"sources":[]}'))
    entry={"type":"minecraft:single","resource":"axoria:item/astralis_pet","sprite":"axoria:item/astralis_pet"}
    if entry not in atlas.setdefault("sources",[]):atlas["sources"].append(entry)
    files[path]=json.dumps(atlas,separators=(",",":")).encode()
    for frame in range(16):
        name=f"pets/astralis_{frame}"
        files["assets/axoria/models/item/"+name+".json"]=json.dumps(model(frame,uvs),separators=(",",":")).encode()
        files["assets/axoria/items/"+name+".json"]=json.dumps({"model":{"type":"minecraft:model","model":"axoria:item/"+name}}).encode()
    print("Verified original Astralis model:",len(parts),"cuboids, 16 grounded animation frames")
