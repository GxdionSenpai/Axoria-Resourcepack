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

# Reference proportions: taller narrow silhouette, visibly slim from the
# side. Body depth 3.72 versus width 7.0 (previously 5.66 / 7.44).
# Closely spaced rounded bands at the top and bottom; smooth long sides.
for i,(y0,y1,w,d) in enumerate([
    (1.18,1.43,2.38,1.02),(1.43,1.77,2.90,1.31),
    (1.77,2.15,3.18,1.55),(2.15,2.70,3.34,1.72),
    (2.70,3.35,3.43,1.82),(3.35,9.52,3.50,1.86),
    (9.52,10.05,3.48,1.81),(10.05,10.48,3.40,1.70),
    (10.48,10.82,3.24,1.54),(10.82,11.06,2.96,1.34),
    (11.06,11.22,2.52,1.08)]):
    rounded_band("body"+str(i),0,0,y0,y1,w,d,fine=True)
for sign in (-1,1):
    # Long pointed, slightly outward-curving crests and a small side spur.
    bone="earL" if sign<0 else "earR"
    for i,(y0,y1,w,d,shift) in enumerate([
        (10.38,10.86,.86,.61,0),(10.86,11.35,.83,.57,.05),
        (11.35,11.87,.74,.50,.12),(11.87,12.40,.63,.42,.20),
        (12.40,12.91,.51,.34,.29),(12.91,13.38,.38,.26,.38),
        (13.38,13.80,.24,.17,.46),(13.80,14.06,.105,.09,.50)]):
        rounded_band("crest"+str(sign)+"_"+str(i),sign*(2.18+shift),-.18,y0,y1,w,d,"crest",bone)
    for i,(y0,y1,w,d,shift) in enumerate([
        (9.45,9.78,.24,.38,0),(9.78,10.10,.24,.32,.11),
        (10.10,10.40,.15,.22,.21),(10.40,10.53,.07,.10,.26)]):
        rounded_band("spur"+str(sign)+"_"+str(i),sign*(3.25+shift),.03,y0,y1,w,d,"crest")
    # Tiny tapered arms close to the lower torso, rather than round hands.
    bone="armL" if sign<0 else "armR"
    for i,(y0,y1,w,d,shift) in enumerate([
        (3.15,3.37,.17,.18,.79),(3.37,3.63,.37,.31,.67),
        (3.63,3.96,.52,.41,.42),(3.96,4.35,.46,.39,.19),
        (4.35,4.65,.31,.28,.04)]):
        rounded_band("arm"+str(sign)+"_"+str(i),sign*(3.19+shift),.02,y0,y1,w,d,"crest",bone)
    # Feet merge into the lower body and taper to a small rounded sole.
    # Retain independent leg bones and real ground contact during the gait.
    x=sign*1.72;bone="legL" if sign<0 else "legR"
    for i,(y0,y1,w,d,cz) in enumerate([
        (0,.16,.29,.36,.10),(.16,.40,.48,.53,.10),
        (.40,.76,.62,.65,.07),(.76,1.19,.76,.78,.03),
        (1.19,1.65,.82,.86,0),(1.65,2.15,.72,.84,0)]):
        rounded_band("foot"+str(sign)+"_"+str(i),x,cz,y0,y1,w,d,"crest",bone)
    # Small round eyes, applied as transparent surface decals rather than
    # large square protrusions. High-resolution UVs preserve their outline.
    x=sign*1.62;y=6.91;z=1.863
    box("eye"+str(sign),[x-.64,y-.66,z],[x+.64,y+.66,z+.025],"eye_round")
# Small smile, drawn into a single thin decal with transparent surroundings.
box("smile",[-.46,5.94,1.864],[.46,6.32,1.886],"smile_decal")
# Slanted slim crystal on BOTH faces, as visible in the front/back references.
# A thin textured polygon silhouette on a shallow central raised crystal.
# The face texture supplies faceting and transparent tapered corners.
for sign in (-1,1):
    z0,z1=sorted((sign*1.862,sign*2.045))
    box("crystal"+str(sign),[-1.28,2.97,z0],[1.28,5.30,z1],
        "gem_front" if sign==1 else "gem_back",angles=(0,0,0))

SIZE=2048; TILE=32
assert len(parts)*6 <= (SIZE//TILE)**2
def mix(a,b,t):return tuple(round(x+(y-x)*max(0,min(1,t))) for x,y in zip(a,b))
def color(kind,x,y,z,face,u,v):
    # Dark indigo rim, cool cyan-blue forehead and bright magenta nebula
    # around the lower crystal. The nebula wraps around both side views.
    radial=math.sqrt((x/3.5)**2+((abs(z)-1.0)/2.0)**2)
    wave=math.sin(x*1.2+y*.64+z*.91)+.43*math.sin(y*1.8-z*1.4)
    seed=(int((x+20)*23)*73856093)^(int((y+20)*23)*19349663)^(int((z+20)*23)*83492791)
    rng=random.Random(seed)
    if kind=="galaxy":
        c=mix((13,9,65),(32,30,123),max(0,1-radial*.72))
        blue=math.exp(-((y-9.15)/2.55)**2-(x/2.95)**2)*.80
        c=mix(c,(12,111,170),blue)
        cloud=math.exp(-((y-4.1)/2.55)**2-(x/2.35)**2)
        cloud=max(0,min(1,cloud*(.93+.09*wave)))
        c=mix(c,(120,16,193),cloud)
        halo=math.exp(-((y-4.0)/1.20)**2-(x/1.26)**2)
        c=mix(c,(252,91,234),halo*.92)
        if rng.random()<.020:c=mix(c,(174,220,255),.35+rng.random()*.42)
        elif rng.random()<.10:c=mix(c,(158,58,224),.10)
    elif kind=="crest":
        # Dark bases with cyan tips, continuous over adjoining bands.
        if y>9:glow=max(0,min(1,(y-10.2)/3.85))
        elif y<2.2:glow=max(0,min(1,(1.8-y)/1.8))
        else:glow=max(0,min(1,(abs(x)-3.12)/1.12))
        c=mix((28,14,104),(13,151,206),glow**.85)
        if rng.random()<.012:c=mix(c,(161,226,255),.55)
    elif kind=="eye_round":
        dx=(u-.5)*2;dy=(v-.5)*2
        if dx*dx+dy*dy>.91:return (0,0,0,0)
        c=mix((4,7,30),(19,171,193),max(0,min(1,(v-.57)/.38))**1.5)
        if (u-.31)**2+(v-.26)**2<.012:c=(228,251,255)
        elif (u-.47)**2+(v-.19)**2<.003:c=(160,210,239)
    elif kind=="smile_decal":
        curve=.67-1.10*(u-.5)**2
        if abs(v-curve)>.12 or abs(u-.5)>.40:return (0,0,0,0)
        c=(12,7,36)
    elif kind in ("gem_front","gem_back"):
        # Faceted, diagonal crystal with tapering points. The back view is
        # deliberately mirrored so the crystal reads correctly from behind.
        uu=u if kind=="gem_front" else 1-u
        px=(uu-.5)*2;py=(v-.5)*2
        # Screen-space diagonal from upper left to lower right.
        axis=(px+py)*.7071;cross=(px-py)*.7071
        width=.37*max(0,min(1,(1.23-abs(axis))/.51))
        if abs(axis)>1.23 or abs(cross)>width:return (0,0,0,0)
        edge=width-abs(cross)
        if edge<.035:c=(255,220,255)
        elif cross<-.045:c=mix((161,76,227),(255,205,252),max(0,min(1,.55-axis*.28)))
        elif cross<.12:c=mix((240,155,255),(255,241,255),max(0,min(1,.6+axis*.22)))
        else:c=mix((106,60,205),(210,164,255),max(0,min(1,.6-axis*.35)))
        if abs(abs(axis)-.72)<.035:c=mix(c,(255,239,255),.65)
    else:c=(200,170,255)
    shade={"north":.92,"south":1,"west":.84,"east":.90,"up":1.04,"down":.70}[face]
    if kind in ("eye_round","smile_decal","gem_front","gem_back"):shade=1
    return tuple(max(0,min(255,round(k*shade))) for k in c)+(255,)
def uv_data():
    img=Image.new("RGBA",(SIZE,SIZE),(0,0,0,0));uvs=[]
    for i,(_,lo,hi,kind,_,_) in enumerate(parts):
        mapping={}
        for j,face in enumerate(FACES):
            # Alpha-cutout decals: only the outward face is emitted.
            if kind in ("eye_round","smile_decal","gem_front") and face!="south":continue
            if kind=="gem_back" and face!="north":continue
            tile=i*6+j;tx=(tile%(SIZE//TILE))*TILE;ty=(tile//(SIZE//TILE))*TILE
            for py in range(TILE):
                for px in range(TILE):
                    u=(px+.5)/TILE;v=(py+.5)/TILE
                    x=lo[0]+(hi[0]-lo[0])*u;y=hi[1]-(hi[1]-lo[1])*v;z=lo[2]+(hi[2]-lo[2])*u
                    if face in ("south","north"):
                        z=hi[2] if face=="south" else lo[2]
                        if face=="north":x=hi[0]-(hi[0]-lo[0])*u
                    elif face in ("east","west"):
                        x=hi[0] if face=="east" else lo[0]
                        if face=="east":z=hi[2]-(hi[2]-lo[2])*u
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
      "legL":compose((I,[0,0,0]),[-1.72,1.9,0],[stride*21,0,0]),
      "legR":compose((I,[0,0,0]),[1.72,1.9,0],[-stride*21,0,0]),
      "armL":compose(body,[-3.15,4.35,0],[-stride*18,0,3*math.sin(phase)]),
      "armR":compose(body,[3.15,4.35,0],[stride*18,0,-3*math.sin(phase)]),
      "earL":compose(body,[-2.18,10.65,-.18],[0,0,2.5*math.sin(phase)]),
      "earR":compose(body,[2.18,10.65,-.18],[0,0,-2.5*math.sin(phase)])}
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
        # Keep the pet's feet on the display origin, height ~0.88 blocks.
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
