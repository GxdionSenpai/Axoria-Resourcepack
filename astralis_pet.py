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
# Rounded silhouette, independent front and back depths, chamfered sides.
# Five tiers; the middle slab and side shoulders meet without overlap.
for i,(y0,y1,w,d) in enumerate([(1.9,2.7,2.45,1.9),(2.7,4.0,3.35,2.55),(4.0,9.5,3.65,2.75),(9.5,10.8,3.25,2.5),(10.8,11.5,2.5,1.9)]):
    c=w-.62
    box("body"+str(i),[-c,y0,-d],[c,y1,d])
    for sign in (-1,1):
        a,b=sorted((sign*c,sign*w))
        box("shoulder"+str(i)+str(sign),[a,y0,-d+.56],[b,y1,d-.56])
# A distinctive asymmetric pair of cosmic crests, not copied geometry.
for sign in (-1,1):
    for i,(y0,y1,w,d) in enumerate([(10.6,11.7,.93,.92),(11.7,12.65,.72,.72),(12.65,13.55,.43,.48),(13.55,14.05,.20,.25)]):
        cx=sign*(2.15+.16*i);cz=-.38
        box("crest"+str(sign)+str(i),[cx-w,y0,cz-d],[cx+w,y1,cz+d],"crest","earL" if sign<0 else "earR")
    x=sign*3.65
    bone="armL" if sign<0 else "armR"
    a,b=sorted((x-sign*.28,x+sign*.82))
    box("arm"+str(sign),[a,4.9,-.73],[b,6.1,.65],"crest",bone)
    a,b=sorted((x+sign*.82,x+sign*1.35))
    box("hand"+str(sign),[a,5.0,-.53],[b,5.8,.52],"crest",bone)
    # Two short articulated legs with broad, flat soles.
    x=sign*1.63;bone="legL" if sign<0 else "legR"
    box("leg"+str(sign),[x-.66,.85,-.65],[x+.66,2.6,.65],"crest",bone)
    box("foot"+str(sign),[x-.85,0,-.86],[x+.85,1.12,1.08],"crest",bone)
    # Rounded layered eyes on the front (+Z, matching corrected Umbra).
    x=sign*1.57;y=8.05;z=2.76
    box("eye_base"+str(sign),[x-.79,y-.51,z],[x+.79,y+.51,z+.22],"eye_edge")
    box("eye_mid"+str(sign),[x-.57,y-.74,z+.012],[x+.57,y+.74,z+.23],"eye_edge")
    box("eye_iris"+str(sign),[x-.56,y-.52,z+.231],[x+.56,y+.52,z+.38],"eye")
    box("eye_glint"+str(sign),[x-.34,y+.16,z+.381],[x-.03,y+.47,z+.46],"glint")
    box("eye_glint_small"+str(sign),[x+.12,y-.04,z+.382],[x+.25,y+.09,z+.43],"glint")
# A small curved smile, expressed in tiny stepped geometry.
for i in range(-2,3):
    y=6.75+abs(i)*.055
    box("smile"+str(i),[i*.20-.10,y,2.78],[i*.20+.10,y+.11,2.91],"mouth")
# A raised, faceted double-point crystal suspended on a small chest setting.
box("setting",[-.71,3.65,2.61],[.71,5.96,2.83],"rim",angles=(0,0,-18))
box("gem_core",[-.53,3.8,2.85],[.53,5.83,3.30],"crystal",angles=(0,0,-18))
box("gem_upper",[-.39,5.55,2.92],[.39,6.32,3.22],"crystal",angles=(0,0,27))
box("gem_lower",[-.36,3.25,2.91],[.36,4.02,3.20],"crystal",angles=(0,0,27))
box("gem_facet",[-.18,3.92,3.32],[.04,5.72,3.38],"glint",angles=(0,0,-18))
# One tiny star-shaped marking on the back, original Axoria accent.
box("back_star_h",[-.65,6.7,-2.81],[.65,6.91,-2.751],"rim")
box("back_star_v",[-.11,6.15,-2.82],[.11,7.46,-2.752],"rim")

SIZE=512; TILE=16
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
    elif kind=="eye_edge":c=mix((9,17,45),(27,154,187),v*.8)
    elif kind=="eye":c=mix((5,8,31),(14,63,103),max(0,v-.38)*1.15)
    elif kind=="glint":c=(238,251,255)
    elif kind=="mouth":c=(12,9,38)
    elif kind=="rim":c=mix((58,182,214),(217,150,255),u)
    else:c=mix((113,87,224),(247,233,255),max(0,min(1,.28+u*.44+(.5 if (int(u*5)+int(v*5))%3==0 else 0))))
    shade={"north":.83,"south":1,"west":.79,"east":.90,"up":1.08,"down":.64}[face]
    if kind in ("glint","crystal","eye","mouth"):shade=1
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
