# Mew geometry and texture adapted from AllTheMons R3.5.1.
# Original asset copyright EasySqueeze & Lvnatic. Used with permission
# confirmed by the Axoria owner; conversion is not an upstream release.
import base64, json, math
from io import BytesIO
from PIL import Image
TEXTURE = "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"
BONES = json.loads("[[\"mew\",null,[0,0,0],[0,0,0],[]],[\"body\",\"mew\",[0,10,0],[0,0,0],[]],[\"torso\",\"body\",[0,6,0],[0,0,0],[[[-3,2,-3.5],[6,7,7],[0,23],0,null,null]]],[\"tail\",\"torso\",[0,3.75,1.5],[0,0,0],[[[-0.5,3.25,1.5],[1,1,6],[26,23],0.001,null,null]]],[\"tail2\",\"tail\",[0,3.75,7.25],[0,0,0],[[[-0.5,3.25,7.1],[1,1,5],[34,23],0.01,null,null]]],[\"tail3\",\"tail2\",[0,3.75,11.85],[0,0,0],[[[-0.5,3.25,11.7],[1,1,6],[26,30],0.001,null,null]]],[\"tail4\",\"tail3\",[0,3.75,17.45],[0,0,0],[[[-0.5,3.25,17.3],[1,1,5],[35,29],0.01,null,null]]],[\"tail5\",\"tail4\",[0,3.75,22.05],[0,0,0],[[[-0.5,3.25,21.9],[1,1,5],[32,37],0.001,null,null]]],[\"tail6\",\"tail5\",[0,3.75,26.65],[0,0,0],[[[-0.5,3.25,26.5],[1,1,5],[39,35],0.01,null,null]]],[\"tail7\",\"tail6\",[0,3.75,31.25],[0,0,0],[[[-0.5,3.25,31.1],[1,1,5],[32,43],0,null,null]]],[\"tail8\",\"tail7\",[0,3.75,35.85],[0,0,0],[[[-0.5,3.25,35.7],[1,1,5],[39,41],0.01,null,null]]],[\"tail9\",\"tail8\",[0,3.75,40.45],[0,0,0],[[[-0.5,3.25,40.3],[1,1,5],[39,47],0,null,null]]],[\"tail10\",\"tail9\",[0,3.75,45.15],[0,0,0],[[[-0.5,2.75,44.9],[1,2,5],[32,49],0.01,null,null]]],[\"tail11\",\"tail10\",[0,3.75,49.65],[0,0,0],[[[-0.5,2.25,49.4],[1,3,8],[36,53],0.2,null,null]]],[\"torso2\",\"torso\",[0,8.75,0],[0,0,0],[[[-2.5,8,-2.5],[5,4,5],[16,14],0,null,null]]],[\"torso3\",\"torso2\",[0,11.75,0],[0,0,0],[[[-2,11,-2],[4,5,4],[0,14],0,null,null]]],[\"head\",\"torso3\",[0,16,0],[0,0,0],[]],[\"head_ai\",\"head\",[0,16,0],[0,0,0],[]],[\"head_angle\",\"head_ai\",[0,16,0],[0,0,0],[[[-4.5,14.5,-4],[9,7,7],[0,0],0,null,null],[[-2,19,-4],[4,1,1],[33,7],0.01,null,null]]],[\"ear_right\",\"head_angle\",[-2.2,21.45,0.25],[0,0,-20],[[[-4.2,19.95,-1.25],[2,3,3],[25,0],0.15,[-2.2,21.45,0.25],[-45,0,0]]]],[\"ear_left\",\"head_angle\",[2.2,21.45,0.25],[0,0,20],[[[2.2,19.95,-1.25],[2,3,3],[35,0],0.15,[2.2,21.45,0.25],[-45,0,0]]]],[\"snout\",\"head_angle\",[0,17,-4],[15,0,0],[[[-2,14.68,-6],[4,2,2],[19,23],0.1,null,null]]],[\"eyes\",\"head_angle\",[3.01,18,-2.51],[0,0,0],[]],[\"eye_right\",\"eyes\",[-3,17.75,-3],[0,0,0],[[[-4.51,16.5,-4.01],[2,3,2],[46,1],0.01,null,null],[[-3.01,16.5,-4.01],[1,2,2],[47,7],0,null,null]]],[\"eyeshine_right\",\"eye_right\",[-3.01,18.5,-4.01],[0,0,0],[[[-3.51,18,-4.01],[1,1,1],[48,12],0.02,null,null]]],[\"eye_left\",\"eyes\",[3,17.75,-3],[0,0,0],[[[2.51,16.5,-4.01],[2,3,2],[55,1],0.01,null,null],[[2.01,16.5,-4.01],[1,2,2],[56,7],0,null,null]]],[\"eyeshine_left\",\"eye_left\",[3.01,18.5,-4.01],[0,0,0],[[[2.51,18,-4.01],[1,1,1],[57,12],0.02,null,null]]],[\"arms\",\"torso3\",[0,13.25,-0.5],[0,0,0],[]],[\"arm_right\",\"arms\",[-2,13.25,-0.5],[0,0,0],[[[-4,12.75,-1.5],[3,1,2],[18,50],0,null,null]]],[\"arm_right2\",\"arm_right\",[-4,13.25,0.2],[0,0,0],[[[-5.75,12.75,-1.5],[2,1,2],[26,48],0.01,null,null],[[-6.75,13.25,-1],[1,0,1],[-1,15],0.01,null,null],[[-6.75,13.25,-1.75],[1,0,1],[-1,14],0,[-5.75,13.25,-0.75],[0,-45,0]],[[-6.75,13.25,-0.25],[1,0,1],[-1,16],0,[-5.75,13.25,-0.25],[0,45,0]]]],[\"arm_left\",\"arms\",[2,13.25,-0.5],[0,0,0],[[[1,12.75,-1.5],[3,1,2],[18,47],0,null,null]]],[\"arm_left2\",\"arm_left\",[4,13.25,0.2],[0,0,0],[[[3.75,12.75,-1.5],[2,1,2],[26,51],0.01,null,null],[[5.75,13.25,-1],[1,0,1],[1,15],0.01,null,null],[[5.75,13.25,-1.75],[1,0,1],[1,14],0,[5.75,13.25,-0.75],[0,45,0]],[[5.75,13.25,-0.25],[1,0,1],[1,16],0,[5.75,13.25,-0.25],[0,-45,0]]]],[\"legs\",\"body\",[0,6,0],[0,0,0],[]],[\"leg_right\",\"legs\",[-3.5,6,0],[0,0,0],[[[-5.5,2,-2],[4,6,4],[0,37],0.02,null,null]]],[\"leg_right2\",\"leg_right\",[-3.5,2,-0.5],[0,0,0],[[[-4.5,0.55,-1.5],[2,2,2],[12,37],0,null,null]]],[\"foot_right\",\"leg_right2\",[-3.5,0.8,-0.5],[0,0,0],[[[-4.5,0,-3.5],[2,1,5],[0,47],0.01,null,null]]],[\"foot_right2\",\"foot_right\",[-3.5,0.5,-3.5],[0,0,0],[[[-4.5,0,-8.25],[2,1,5],[0,53],0,null,null]]],[\"leg_left\",\"legs\",[3.5,6,0],[0,0,0],[[[1.5,2,-2],[4,6,4],[16,37],0.02,null,null]]],[\"leg_left2\",\"leg_left\",[3.5,2,-0.5],[0,0,0],[[[2.5,0.55,-1.5],[2,2,2],[28,37],0,null,null]]],[\"foot_left\",\"leg_left2\",[3.5,0.8,-0.5],[0,0,0],[[[2.5,0,-3.5],[2,1,5],[9,48],0.01,null,null]]],[\"foot_left2\",\"foot_left\",[3.5,0.5,-3.5],[0,0,0],[[[2.5,0,-8.25],[2,1,5],[9,54],0,null,null]]]]")
FRAMES = 16
def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def mul(a,b): return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def mv(a,b): return [sum(a[i][j]*b[j] for j in range(3)) for i in range(3)]
I = [[1,0,0],[0,1,0],[0,0,1]]
def rot(angles):
    x,y,z = map(math.radians,angles)
    a,b,c,d,e,f=math.cos(x),math.sin(x),math.cos(y),math.sin(y),math.cos(z),math.sin(z)
    return mul([[e,-f,0],[f,e,0],[0,0,1]],mul([[c,0,d],[0,1,0],[-d,0,c]],[[1,0,0],[0,a,-b],[0,b,a]]))
def euler(r):
    y=math.asin(max(-1,min(1,-r[2][0])))
    if abs(math.cos(y))>1e-7:
        x=math.atan2(r[2][1],r[2][2]); z=math.atan2(r[1][0],r[0][0])
    else:
        x=0; z=math.atan2(-r[0][1],r[1][1])
    return [round(math.degrees(v),5) for v in (x,y,z)]
def compose(parent,pivot,angles,offset=(0,0,0)):
    a,t=parent
    b=rot(angles)
    return mul(a,b),add(t,mv(a,add(sub(pivot,mv(b,pivot)),offset)))
def idle(t):
    # Recreate the original hovering pose and a seamless four-second tail cycle.
    sn=lambda deg: math.sin(math.radians(deg))
    cs=lambda deg: math.cos(math.radians(deg))
    return {
        "arm_left":[0,17.5,20+sn(t*90-10)*4],
        "arm_left2":[0,0,10+sn(t*90-90)*4],
        "arm_right":[0,-25.1638,-20+sn(t*90-10)*4],
        "arm_right2":[0,0,-10+sn(t*90-90)*4],
        "leg_left":[-25.1638,0,7.5],"leg_right":[-25.1638,0,-7.5],
        "foot_left":[-25.1638-sn(t*90-90)*4,-1.6,0],
        "foot_right":[-25.1638-sn(t*90-90)*4,1.8422,5.0282],
        "tail":[-sn(t*90)*4,0,cs((t-.5)*90)*16],
        "tail2":[32.5-sn(t*90-90)*4,0,-20.5+sn(t*90-90)*4],
        "tail3":[31.6706-sn(t*90-90)*4,-16.4721,-11.5042],
        "tail5":[26.1342-sn(t*90+20)*4,-.3336,5.9313+sn(t*90+20)],
        "tail6":[13.7454,24.3683,-.7753+sn(t*90+20)],
        "tail7":[26.1342-sn(t*90+20)*4,2.5,-6.5386+sn(t*90+20)],
        **{"tail"+str(i):[26.1342-sn(t*90+20)*4,0,-6.5386+sn(t*90+20)] for i in range(8,12)}
    }
def faces(size,uv):
    w,h,d=size;u,v=uv
    rects={"west":[u,v+d,u+d,v+d+h],"north":[u+d,v+d,u+d+w,v+d+h],
           "east":[u+d+w,v+d,u+2*d+w,v+d+h],"south":[u+2*d+w,v+d,u+2*d+2*w,v+d+h],
           "up":[u+d,v,u+d+w,v+d],"down":[u+d+w,v+d,u+d+2*w,v]}
    # Plane fingers have only top/bottom surfaces; their UV origin can be negative.
    return {f:{"texture":"#mew","uv":[round(max(0,min(64,x))/4,5) for x in rect]}
            for f,rect in rects.items() if h>0 or f in ("up","down")}
def model(frame):
    pose=idle(4*frame/FRAMES); transforms={}; elements=[]
    scale=.52
    for name,parent,pivot,base,cubes in BONES:
        angles=add(base,pose.get(name,[0,0,0]))
        offset=(0,0,-1) if name in ("leg_left","leg_right") else (0,0,0)
        transform=compose(transforms.get(parent,(I,[0,0,0])),pivot,angles,offset)
        transforms[name]=transform
        for origin,size,uv,inflate,cp,cr in cubes:
            if cr: transform_cube=compose(transform,cp or pivot,cr)
            else: transform_cube=transform
            r,t=transform_cube
            center=add(origin,[x/2 for x in size])
            pos=add(mv(r,center),t)
            pos=[8+scale*pos[0],8+scale*(pos[1]-10),8+scale*pos[2]]
            half=[max(.006,(x/2+inflate)*scale) for x in size]
            lo=sub(pos,half);hi=add(pos,half)
            assert all(-16<=x<=32 for x in lo+hi),(name,lo,hi)
            elements.append({"from":[round(x,5) for x in lo],"to":[round(x,5) for x in hi],
                             "rotation":dict(zip(("x","y","z"),euler(r)),origin=[round(x,5) for x in pos]),
                             "faces":faces(size,uv)})
    return {"textures":{"mew":"axoria:item/mew_pet","particle":"axoria:item/mew_pet"},"ambientocclusion":False,"elements":elements}
def add_mew(files):
    raw=base64.b64decode(TEXTURE,validate=True)
    with Image.open(BytesIO(raw)) as im:
        im.load()
        assert im.size==(64,64)
    # Explicit sprite registration, preserving all existing atlas sources.
    # A flat item path also matches the layout of our working custom weapons.
    files["assets/axoria/textures/item/mew_pet.png"]=raw
    atlas_path="assets/minecraft/atlases/items.json"
    atlas=json.loads(files.get(atlas_path,b'{"sources":[]}'))
    entry={"type":"minecraft:single","resource":"axoria:item/mew_pet","sprite":"axoria:item/mew_pet"}
    sources=atlas.setdefault("sources",[])
    if entry not in sources:
        sources.append(entry)
    files[atlas_path]=json.dumps(atlas,separators=(",",":")).encode()
    for frame in range(FRAMES):
        name="pets/mew" if frame==0 else "pets/mew_"+str(frame)
        files["assets/axoria/models/item/"+name+".json"]=json.dumps(model(frame),separators=(",",":")).encode()
        files["assets/axoria/items/"+name+".json"]=json.dumps({"model":{"type":"minecraft:model","model":"axoria:item/"+name}}).encode()
    for frame in range(FRAMES):
        name="pets/mew" if frame==0 else "pets/mew_"+str(frame)
        baked=json.loads(files["assets/axoria/models/item/"+name+".json"])
        for ref in baked["textures"].values():
            namespace, sprite=ref.split(":",1)
            assert sprite.startswith(("item/","block/")), ref
            assert f"assets/{namespace}/textures/{sprite}.png" in files, ref
    assert entry in json.loads(files[atlas_path])["sources"]
    print("Verified Mew model:", FRAMES, "animation phases and explicitly registered item atlas sprite")
