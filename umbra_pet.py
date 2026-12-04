# Original Umbreon geometry/texture: Cobblemon 1.8.4, adapted for Axoria.
# Owner confirms permission to use these assets; original asset credits retained.
# Original model license: assets/cobblemon/bedrock/pokemon/models/0197_umbreon/license.
# This is an adapted Java item model, not an upstream Cobblemon asset release.
import math, json, base64
from mew_pet import add, sub, mv, compose, euler, I
from PIL import Image
from io import BytesIO
TEXTURES={
"standard":"iVBORw0KGgoAAAANSUhEUgAAAIAAAABACAMAAADlCI9NAAAAP1BMVEVHcEwqLDMxNTw9QkgiIypJTlTlvi7w1zj46kDbpygdGyERDxSvNTLGiidkJi/KenqVJzB1MzrWk43///++Uz/k5T7TAAAAAXRSTlMAQObYZgAABNFJREFUeNq01Iuq5CAMBuD/Ejl9/+ddxzWa0rKwXKY9H2D+IWBgIkUhKZKx4RITJ8AF36JMEovFnQMbMfLoxtTxPwMPkDUnsW7TrUsC/T4/MPW+mjYmTsaXKBHEIrFysS3bDJJBXDgpm1q+3gFlt9Zsi5VEyijOVrOYhC2CJRY8QEo5RBK1RomkJGz6oOGj8c+mfZbHWnKL6YiYKc0UOEWPP+AgMDhQ+n423RmNB7zuGiMTRqYM7qBqOT/tp1YjluDqSiuS76yAtxVQyB/Z8NEOV5YYDIqUtNe24IHzLqbbpefrbPZxhvoiMdU/sOEVspTVWjUo+U5iFPwKNztrc1Z1DCzjCr0j5fk6GRAstxwlB7gfJddsjvuzXzEPqsOfgdeMKwRJUZQsrURGgQ3kYQI03iBPmqpiEyX+LcY8EB1HgSDqqgYhTU73v+mGhiJOsmZteZ/9gXbqJ4RAfNa0FwNn1Gwv6u87zGKuNGo+f/Dig5ePgqUSZqRZKKyyo/ry0YuPXj56/CR62SyiOTEE4KpTcEdAUxCyAP4fATcwC3CWHvj0rVTfPj1TYKGmnktdEbcfeeeP52NrdocE+EsBXQZPhEayCZAeggChM/Dua6m/vvskAV0LTwUkYMbyBMbK9yoCSLAC3Qk4VeDNWxUXAsH8FKGg/I6K6/BcCBA6+kngraPiaqKRFkfql6MFcpz9l0PqAvD8XQDBWIepXS8Ah8wC7AKIptri5QI69lmA6hDtDYjwIgGnC7T9CK8V0BZFAgDZ1gXWRQFU68Lxb7OAhw1XK2ivdDvBvgbnYAY0h2BGba3M9IZat/ukOenu4Sm0+GkxUpeLfBmq44PGxX22OWfy8BRwSMKsVJ3/MA8cc87Nw1MEKDFZG0FALaiJcM5gDc5j0R/IzGI1v7cun6Atswr80AOXEs0f8GyTwDwTvkDAXABaiQSNcKjJgXiBwHIzkI+9tQJOzj9pnRXOYdoUjcrKGoguE7x5Z/5Jj8wDtLhMvqZZjz0teFbg/DygY1Vba42poAgYE4JuE37nsLdz8H7OeXj4u0E/BIwDawJOF1DzzBhQyhH8ToBGtUkQgnUypuaehtrPHfRxCMDpmcTIPt55vgB5eyGaVZR75UUaKI/C3wMPJsEQFuE/WH+2LaV939O2bX4llmby5rYtP+ho3mHDMn0xGgKK/0Dg8FxJ+V1AzcPpAkpA6PzXG87vl2MgLPGyQwlEGFM0+MAY8N+OvTuErAgs8zNGGiAYUQWAOzdIu85GmnIby1PFeH8R4CLARYBAFwB4RyBpNPT+p+41tag6P7xfliEjwAbA8prVgOPmBD2cD3AdkinlAXgokrJQvbwvAVMHSFMNLVEloAMl91KhN7WjGP/9F35wktjXje/c2w5IdEGmnAorWSvJZbf1CGi7ftIzL7sGCaRcpV8KaBDCaTE3Sz1FALtBso1ESNnAUf84nj+BUGIaOF8UqfVA+lEgmvdPtEL0Piq/EG84XEEG6ubWAxsPeOh+sZ0LnRuZaUvz/RhIOrfHPMjbiDEXSFaX/+QChRve8zCCNb8KgnbwPZzDNqtvsrzl8cE2Bu5tXUkU6BhTyurluaVECQS8b1ui6S6cpL+e46xHdgEyqxFBie/NSe36yZDeP6h4H7HI/wt++F8mw0MzuwAAAABJRU5ErkJggg==",
"shiny":"iVBORw0KGgoAAAANSUhEUgAAAIAAAABACAMAAADlCI9NAAAAP1BMVEVHcEwoJjNqvd5ZqdF80OpKlcT/xQDyrQBkJi/KenrWk411Mzr/////1BkdGyERDxQ8grdXWFpJSVE6OUQwLzshmrpcAAAAAXRSTlMAQObYZgAABKBJREFUeNrFmYd247wOBkXZ/nvjN/P+z3ppQQqtky0+aXdylgTTMAIR2tIuOypqK5ZJGzhYluwsb0WiVhys+ABEKAO/KwCwvBUSoeIEOAkECLrlO5Lf/2kTzGR5I+kdUnHvCSyTJCSxqacKOCAhbLxZQJJ+TxvcI5RMuyQ9eIeX8rszW+OtKKRX5dlSoc4i9OSadIu5/zP/OwUul3W9Xq/r5XK5XbZovUeXKbD2NR2BcwWgDPRdAreRbK38R3QbXBapzSmB6g13mkICW6gfswXOLVCWbdGTXPs1eww2myglgH6EAAneYf7SozurByp4qbmzAlPg3ZBqvbDNTcgjYNtZPoX0pNpum9USIPuszgPxw9kKnlAjWeROXj5gtv2im+JihrgfKMAhwNJURAiIlb1YtholW3LzUQIJcMxLgSB72k/GwZx3yumVQNLvU3XNn7+N4bcxvhOpxJwEAnktoM7pj9/H8PsY34UK7uNU6Bn01vQdW/AegTqCbNr8/wik96Q5OFXg17+36e9fP1LgxJ76cUSQ5TW/jI+PJ+fsA1C+I1B/Bh8KAQ4BIIhi7cAvf23zX7/8WgL1t/ChCJqQkChYLF9FE2RHsPnwQvTPvzV8IhYoFm2j8g9q+DxGLpvFfvVT4N9BDZ9NvUDO1F9OADJ3/8sBBa37ssIW9jbN5ws4AFuT2Z49Nacvn01d+6MAoNWggO2LBAZTAG0qnyvQA1oCCsfrAgkoUtEn9n8eBUIOethI3co/wfW8eA7uSAbIRjLft4dUtPyc9THpdSyfAlFCqhRIsSy2KnxTlme4POZcx/IpHAAmAr7whnPg9pjzMpZP0Sq/sAetsCIrtD1ncF48T3p6vPMotuffIpdPJXfOAq8r8Jn0jA+bbQr4eBJ+gUDStTkFCA5QCfgFAqc3A63Zjqj55Pmznk+F50j6IHPK9hroi0wb4U/On/U95wDpp8M3derxklaeFXj+HKhrrRgSSA0UzXkgKNh+5HA99uC/ynnY/PfDpp8CYZJDQKdAhc/0wExZix8JECoGsUBApc6e4oiXj6T3KeCgFe7M7PMrHy8AyxdCUCv3meVrSCIlkEnv6VOwtZNwa77lSfzy+lH8bPVS4SB3pmBrJ+HWfMuT+OX0KP5VBaoEnYRzhXq0ndanO5TGPJht8o4eWNL7UY5JT9DT+exMoy24C6hk+QHX2o115iYQjvn09SnASYCTAPoioPxEYK1ueKk/BEUJd159vf6/BOVA2T6XfcF8c+LL8vECzy25rvcGvM36YVHz/HpBkipAaVZAehKwvKzkYxTKoO4o5tP/YlxcSVzPN77LpA+E2WGsSfAMSdZyueZ8BeRav7Inp7uGEljv0/oDgfQenZ/ikjVYNLEgay5gW7keW6EAubKKlZiILC+sRwXW1wI9oz49G33UaPsNffHGJWVQZT4qcOGmtuG37xDU3pRZ3dLMHijW2tvbY5MfHZOM+gQSyKhRNhb/4xZkz18Dkhv/Objlkv2LNJWxvrH3wE9vXcENgDDqA4IwakQJNP8TcDDfhQv4n/c1twAvAkBuYKvEsvwQtQ12iVEfd0aNgIT/AfUQpTxRfHiMAAAAAElFTkSuQmCC"
}
# Reduced bone hierarchy; zero-transform locator and inactive expression bones omitted.
B=[]
def bone(n,p,pivot,angles,*cubes): B.append((n,p,pivot,angles,cubes))
Z=[0,0,0]
bone("torso",None,[0,11.5,4.75],Z,([-3,8.15,1.5],[6,7,6],[0,14],.01),([-2.5,8.65,-2.5],[5,6,5],[0,39],0),([-3,8.66,-7.5],[6,6,6],[0,27],.01))
bone("neck","torso",[0,12.15,-6],[12,0,0],([-2,11.15,-7.4],[4,6,4],[28,0],0))
bone("head","neck",[0,15.75,-5.6],[-12,0,0],([-3.5,15.2,-10.45],[7,7,7],[0,0],0),([-1.5,19.2,-10.45],[3,3,2],[64,43],-.01),([2.5,17.2,-10.45],[1,1,1],[36,18],.01),([2.5,18.2,-10.45],[1,1,2],[35,20],.015),([1.75,17.2,-10.47],[1,2,1],[34,24],.015),([-3.5,17.2,-10.45],[1,1,1],[30,18],.01),([-3.5,18.2,-10.45],[1,1,2],[29,20],.015),([-2.75,17.2,-10.47],[1,2,1],[29,24],.015))
bone("muzzle","head",[0,15.1,-11.45],[5,0,0],([-2,15.1,-11.2],[4,2,2],[40,0],0),([-.5,16.1,-11.2],[1,1,1],[27,1],.01))
bone("ear_l","head",[3,21.45,-6.95],[-20,0,37.5],([2,19.95,-7.95],[2,4,2],[120,14],0))
bone("ear_l2","ear_l",[3,23.45,-6.95],[-2.5,0,0],([1.5,22.95,-8.45],[3,6,3],[116,0],0),([1.5,24.95,-8.45],[3,2,3],[80,49],-.01),([2,27.95,-7.95],[2,3,2],[120,9],0))
bone("ear_r","head",[-3,21.45,-6.95],[-20,0,-37.5],([-4,19.95,-7.95],[2,4,2],[112,14],0))
bone("ear_r2","ear_r",[-3,23.45,-6.95],[-2.5,0,0],([-4.5,22.95,-8.45],[3,6,3],[104,0],0),([-4.5,24.95,-8.45],[3,2,3],[67,49],-.01),([-4,27.95,-7.95],[2,3,2],[112,9],0))
bone("tail","torso",[0,13.4,6.75],[35,0,0],([-1,12.4,6.5],[2,2,4],[94,58],0))
bone("tail2","tail",[0,13.4,9.08333],[2.5,0,0],([-1.5,11.9,8.5],[3,3,5],[97,50],0))
bone("tail3","tail2",[0,13.4,13.25],[2.5,0,0],([-2,11.4,12.5],[4,4,7],[106,53],0),([-2,11.4,14.5],[4,4,3],[78,55],-.01),([-1.5,11.9,17.5],[3,3,5],[112,45],0))
for side,sgn in (("l",1),("r",-1)):
    def x(v,w):return v if sgn==1 else -v-w
    bone("front_"+side,None,[2*sgn,10.55,-5.25],[2.5,0,-2*sgn],([x(.5,3),5.4,-6.75],[3,7,3],[44 if sgn==1 else 32,54],.02),([x(2.5,1),5.4,-6.75],[1,5,3],[84 if sgn==1 else 75,31],0))
    bone("elbow_"+side,"front_"+side,[2*sgn,5.4,-4.25],[-10,0,0],([x(1,2),.4,-6.25],[2,5,2],[32 if sgn==1 else 24,29],0))
    bone("paw_"+side,"elbow_"+side,[2*sgn,.9,-5.5],[7.5,0,2*sgn],([x(1,2),.15,-7],[2,1,2],[62,57] if sgn==1 else [56,58],.25))
    bone("back_"+side,None,[2.25*sgn,11.5,4.75],[3,0,-4*sgn],([x(.75,3),6.9,2.25],[3,7,5],[16 if sgn==1 else 0,52],.01),([x(2.75,1),6.9,3.25],[1,5,3],[84 if sgn==1 else 75,40],0))
    bone("knee_"+side,"back_"+side,[2.5*sgn,6.9,2.25],[45,0,0],([x(1.25,2),2.65,2.5],[2,4,3],[30 if sgn==1 else 20,43],.1))
    bone("ankle_"+side,"knee_"+side,[2.25*sgn,2.55,5.35],[-50,0,0],([x(1.25,2),-2.45,3.35],[2,5,2],[32 if sgn==1 else 24,36],0))
    bone("foot_"+side,"ankle_"+side,[2.25*sgn,-2.7,4.35],[2,0,4*sgn],([x(1.25,2),-3.2,2.85],[2,1,2],[62,60] if sgn==1 else [56,61],.25))
def faces(size,uv):
    w,h,d=size;u,v=uv
    rects={"west":[u,v+d,u+d,v+d+h],"north":[u+d,v+d,u+d+w,v+d+h],"east":[u+d+w,v+d,u+2*d+w,v+d+h],"south":[u+2*d+w,v+d,u+2*d+2*w,v+d+h],"up":[u+d,v,u+d+w,v+d],"down":[u+d+w,v+d,u+d+2*w,v]}
    return {f:{"texture":"#pet","uv":[round(q/(8 if i%2==0 else 4),5) for i,q in enumerate(rect)]} for f,rect in rects.items()}
def model(frame,variant):
    phase=2*math.pi*(frame%8)/8
    walking=frame>=8
    transforms={};elements=[]
    for n,p,pivot,angles,cubes in B:
        motion=[0,0,0]
        if n=="tail":motion=[0,math.sin(phase)*9,0]
        if n=="head":motion=[math.sin(phase)*1.5,0,0]
        if walking and n in ("front_l","front_r","back_l","back_r"):
            motion=[math.sin(phase)*(24 if n in ("front_l","back_r") else -24),0,0]
        r,t=compose(transforms.get(p,(I,[0,0,0])),pivot,add(angles,motion))
        transforms[n]=(r,t)
        for o,size,uv,inflate in cubes:
            center=add(o,[v/2 for v in size])
            pos=add(mv(r,center),t)
            pos=[8+.43*pos[0],8+.43*pos[1],8+.43*pos[2]]
            half=[max(.006,(v/2+inflate)*.43) for v in size]
            lo=sub(pos,half);hi=add(pos,half)
            assert all(-16<=v<=32 for v in lo+hi)
            elements.append({"from":lo,"to":hi,"rotation":dict(zip(("x","y","z"),euler(r)),origin=pos),"faces":faces(size,uv)})
    sprite="axoria:item/umbra_"+variant
    return {"textures":{"pet":sprite,"particle":sprite},"ambientocclusion":False,"elements":elements}
def add_umbra(files):
    atlas_path="assets/minecraft/atlases/items.json"
    atlas=json.loads(files.get(atlas_path,b'{"sources":[]}'))
    for variant,encoded in TEXTURES.items():
        raw=base64.b64decode(encoded,validate=True)
        with Image.open(BytesIO(raw)) as im:
            im.load()
            assert im.size==(128,64)
        sprite="axoria:item/umbra_"+variant
        files["assets/axoria/textures/item/umbra_"+variant+".png"]=raw
        entry={"type":"minecraft:single","resource":sprite,"sprite":sprite}
        if entry not in atlas.setdefault("sources",[]):atlas["sources"].append(entry)
        for frame in range(16):
            name="pets/umbra_"+variant+"_"+str(frame)
            files["assets/axoria/models/item/"+name+".json"]=json.dumps(model(frame,variant),separators=(",",":")).encode()
            files["assets/axoria/items/"+name+".json"]=json.dumps({"model":{"type":"minecraft:model","model":"axoria:item/"+name}}).encode()
    files[atlas_path]=json.dumps(atlas,separators=(",",":")).encode()
    files["credits/umbra.txt"]=b"Umbreon model and textures: Cobblemon project, 1.8.4. Adapted into Java item display models by Axoria with permission confirmed by the server owner. Original asset license and attribution apply."
    print("Verified Umbra: 2 original textures, 32 baked idle/walk frames")
