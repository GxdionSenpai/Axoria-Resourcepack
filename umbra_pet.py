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
# Original visible bone hierarchy and original ground_idle pose from Cobblemon.
B=json.loads('[["umbreon",null,[0,0,0],[0,0,0],[]],["body","umbreon",[0,11.5,-0.25],[0,0,0],[]],["waist","body",[0,11.5,4.75],[0,0,0],[]],["torso","waist",[0,11.5,4.75],[0,0,0],[[[-3,8.15,1.5],[6,7,6],[0,14],0.01]]],["torso2","torso",[0,11.4,1.75],[0,0,0],[[[-2.5,8.65,-2.5],[5,6,5],[0,39],0]]],["torso3","torso2",[0,11.65,-2],[0,0,0],[[[-3,8.66,-7.5],[6,6,6],[0,27],0.01]]],["neck","torso3",[0,12.15,-6],[12,0,0],[[[-2,11.15,-7.4],[4,6,4],[28,0],0]]],["head","neck",[0,15.75,-5.6],[0,0,0],[]],["head_ai","head",[0,15.75,-5.6],[0,0,0],[]],["head_angle","head_ai",[0,15.75,-5.6],[-12,0,0],[[[-3.5,15.2,-10.45],[7,7,7],[0,0],0]]],["head_ring","head_angle",[0,20.7,-9.45],[0,0,0],[[[-1.5,19.2,-10.45],[3,3,2],[64,43],-0.01]]],["muzzle","head_angle",[0,15.1,-11.45],[5,0,0],[[[-2,15.1,-11.2],[4,2,2],[40,0],0],[[-0.5,16.1,-11.2],[1,1,1],[27,1],0.01]]],["eyes","head_angle",[-1,17.95,-9.95],[0,0,0],[]],["eye_left","eyes",[3.5,18.2,-10.45],[0,0,0],[]],["eye_bottom_left","eye_left",[3.5,18.2,-10.45],[0,0,0],[[[2.5,17.2,-10.45],[1,1,1],[36,18],0.01]]],["eye_top_left","eye_left",[3.5,18.2,-10.45],[0,0,0],[[[2.5,18.2,-10.45],[1,1,2],[35,20],0.015]]],["pupil_left","eye_left",[2.25,18.2,-9.97],[0,0,0],[[[1.75,17.2,-10.47],[1,2,1],[34,24],0.015]]],["eye_right","eyes",[-3.5,18.2,-10.45],[0,0,0],[]],["eye_bottom_right","eye_right",[-3.5,18.2,-10.45],[0,0,0],[[[-3.5,17.2,-10.45],[1,1,1],[30,18],0.01]]],["eye_top_right","eye_right",[-3.5,18.2,-10.45],[0,0,0],[[[-3.5,18.2,-10.45],[1,1,2],[29,20],0.015]]],["pupil_right","eye_right",[-2.25,18.2,-9.97],[0,0,0],[[[-2.75,17.2,-10.47],[1,2,1],[29,24],0.015]]],["ear_left","head_angle",[3,21.45,-6.95],[0,0,37.5],[[[2,19.95,-7.95],[2,4,2],[120,14],0]]],["ear_left2","ear_left",[3,23.45,-6.95],[0,0,0],[[[1.5,22.95,-8.45],[3,6,3],[116,0],0]]],["ear_ring_left","ear_left2",[3,25.95,-6.95],[0,0,0],[[[1.5,24.95,-8.45],[3,2,3],[80,49],-0.01]]],["ear_left3","ear_left2",[3,28.45,-6.95],[0,0,0],[[[2,27.95,-7.95],[2,3,2],[120,9],0]]],["ear_right","head_angle",[-3,21.45,-6.95],[0,0,-37.5],[[[-4,19.95,-7.95],[2,4,2],[112,14],0]]],["ear_right2","ear_right",[-3,23.45,-6.95],[0,0,0],[[[-4.5,22.95,-8.45],[3,6,3],[104,0],0]]],["ear_ring_right","ear_right2",[-3,25.95,-6.95],[0,0,0],[[[-4.5,24.95,-8.45],[3,2,3],[67,49],-0.01]]],["ear_right3","ear_right2",[-3,28.45,-6.95],[0,0,0],[[[-4,27.95,-7.95],[2,3,2],[112,9],0]]],["tail","torso",[0,13.4,6.75],[0,0,0],[[[-1,12.4,6.5],[2,2,4],[94,58],0]]],["tail2","tail",[0,13.4,9.08333],[0,0,0],[[[-1.5,11.9,8.5],[3,3,5],[97,50],0]]],["tail3","tail2",[0,13.4,13.25],[0,0,0],[[[-2,11.4,12.5],[4,4,7],[106,53],0]]],["tail_ring","tail3",[0,13.4,16],[0,0,0],[[[-2,11.4,14.5],[4,4,3],[78,55],-0.01]]],["tail4","tail3",[0,13.4,19],[0,0,0],[[[-1.5,11.9,17.5],[3,3,5],[112,45],0]]],["ftorso2","waist",[0,11.4,1.75],[0,0,0],[]],["ftorso3","ftorso2",[0,11.65,-2],[0,0,0],[]],["front_legs","ftorso3",[0,10.55,-5.25],[0,0,0],[]],["front_leg_left","front_legs",[2,10.55,-5.25],[0,0,0],[[[0.5,5.4,-6.75],[3,7,3],[44,54],0.02]]],["frontleg_ring_left","front_leg_left",[3,7.9,-5.25],[0,0,0],[[[2.5,5.4,-6.75],[1,5,3],[84,31],0]]],["elbow_left","front_leg_left",[2,5.4,-4.25],[0,0,0],[[[1,0.4,-6.25],[2,5,2],[32,29],0]]],["frontpaw_left","elbow_left",[2,0.9,-5.5],[0,0,0],[[[1,0.15,-7],[2,1,2],[62,57],0.25]]],["front_leg_right","front_legs",[-2,10.55,-5.25],[0,0,0],[[[-3.5,5.4,-6.75],[3,7,3],[32,54],0.02]]],["frontleg_ring_right","front_leg_right",[-3,7.9,-5.25],[0,0,0],[[[-3.5,5.4,-6.75],[1,5,3],[75,31],0]]],["elbow_right","front_leg_right",[-2,5.4,-4.25],[0,0,0],[[[-3,0.4,-6.25],[2,5,2],[24,29],0]]],["frontpaw_right","elbow_right",[-2,0.9,-5.5],[0,0,0],[[[-3,0.15,-7],[2,1,2],[56,58],0.25]]],["back_legs","body",[0,11.5,4.75],[0,0,0],[]],["back_leg_left","back_legs",[2.25,11.5,4.75],[0,0,0],[[[0.75,6.9,2.25],[3,7,5],[16,52],0.01]]],["backleg_ring_left","back_leg_left",[3.25,8.9,4.75],[0,0,0],[[[2.75,6.9,3.25],[1,5,3],[84,40],0]]],["knee_left","back_leg_left",[2.5,6.9,2.25],[45,0,0],[[[1.25,2.65,2.5],[2,4,3],[30,43],0.1]]],["ankle_left","knee_left",[2.25,2.55,5.35],[-45,0,0],[[[1.25,-2.45,3.35],[2,5,2],[32,36],0]]],["foot_left","ankle_left",[2.25,-2.7,4.35],[0,0,0],[[[1.25,-3.2,2.85],[2,1,2],[62,60],0.25]]],["back_leg_right","back_legs",[-2.25,11.5,4.75],[0,0,0],[[[-3.75,6.9,2.25],[3,7,5],[0,52],0.01]]],["backleg_ring_right","back_leg_right",[-3.25,8.9,4.75],[0,0,0],[[[-3.75,6.9,3.25],[1,5,3],[75,40],0]]],["knee_right","back_leg_right",[-2.5,6.9,2.25],[45,0,0],[[[-3.25,2.65,2.5],[2,4,3],[20,43],0.1]]],["ankle_right","knee_right",[-2.25,2.55,5.35],[-45,0,0],[[[-3.25,-2.45,3.35],[2,5,2],[24,36],0]]],["foot_right","ankle_right",[-2.25,-2.7,4.35],[0,0,0],[[[-3.25,-3.2,2.85],[2,1,2],[56,61],0.25]]]]')
IDLE={"ankle_left":[-5,0,0],"ankle_right":[-5,0,0],"back_leg_left":[3,0,-4],"back_leg_right":[3,0,4],"ear_left":[-20,0,0],"ear_left2":[-2.5,0,0],"ear_right":[-20,0,0],"ear_right2":[-2.5,0,0],"elbow_left":[-10,0,0],"elbow_right":[-10,0,0],"foot_left":[2,0,4],"foot_right":[2,0,-4],"front_leg_left":[2.5,0,-2],"front_leg_right":[2.5,0,2],"frontpaw_left":[7.5,0,2],"frontpaw_right":[7.5,0,-2],"tail":[35,0,0],"tail2":[2.5,0,0],"tail3":[2.5,0,0]}
def faces(size,uv):
    w,h,d=size;u,v=uv
    rects={"west":[u,v+d,u+d,v+d+h],"north":[u+d,v+d,u+d+w,v+d+h],"east":[u+d+w,v+d,u+2*d+w,v+d+h],"south":[u+2*d+w,v+d,u+2*d+2*w,v+d+h],"up":[u+d,v,u+d+w,v+d],"down":[u+d+w,v+d,u+d+2*w,v]}
    return {f:{"texture":"#pet","uv":[round(q/(8 if i%2==0 else 4),5) for i,q in enumerate(rect)]} for f,rect in rects.items()}
def model(frame,variant):
    phase=2*math.pi*(frame%8)/8
    walking=frame>=8
    transforms={}; cuboids=[]; paws={}
    scale=.43
    for n,p,pivot,angles,cubes in B:
        pose=list(IDLE.get(n,[0,0,0]))
        if n=="tail": pose[1]+=math.sin(phase)*(7 if walking else 4)
        if n=="head": pose[0]+=math.sin(phase)*(1.2 if walking else .6)
        if walking and n in ("front_leg_left","front_leg_right","back_leg_left","back_leg_right"):
            pose[0]+=math.sin(phase)*(23 if n in ("front_leg_left","back_leg_right") else -23)
        # Bedrock/GeckoLib rotations use a different handedness. With the
        # original geometry X coordinates retained, X and Z rotations must
        # be negated. This is essential to the knee, ear and raised tail pose.
        x,y,z=add(angles,pose)
        r,t=compose(transforms.get(p,(I,[0,0,0])),pivot,[-x,y,-z],(0,-.2,0) if n=="body" else (0,0,0))
        transforms[n]=(r,t)
        for o,size,uv,inflate in cubes:
            center=add(o,[v/2 for v in size])
            pos=add(mv(r,center),t)
            half=[max(.006,v/2+inflate) for v in size]
            lowest=pos[1]-sum(abs(r[1][i])*half[i] for i in range(3))
            if n.startswith(("frontpaw_","foot_")):paws[n]=lowest
            cuboids.append((n,r,pos,half,size,uv))
    assert len(paws)==4
    if not walking:
        assert max(paws.values())-min(paws.values())<1.6, paws
        assert transforms["ear_left3"][1] is not None
    # Anchor lowest paw at item-display origin, not raw Bedrock Y=0.
    ground=min(paws.values())
    elements=[]
    for n,r,pos,half,size,uv in cuboids:
        # Rotate the entire baked model by exactly 180 degrees around its
        # vertical axis through (8, 8, 8). Rotate both cuboid centers and
        # their local bases so the original UVs, gait and pose stay intact.
        # Apply to every idle/walk frame of both variants, not entity yaw.
        pos=[8-scale*pos[0],8+scale*(pos[1]-ground),8-scale*pos[2]]
        r=[[-v for v in r[0]],list(r[1]),[-v for v in r[2]]]
        half=[v*scale for v in half]
        lo=sub(pos,half);hi=add(pos,half)
        assert all(-16<=v<=32 for v in lo+hi),(n,lo,hi)
        elements.append({"from":[round(v,5) for v in lo],"to":[round(v,5) for v in hi],
                         "rotation":dict(zip(("x","y","z"),euler(r)),origin=[round(v,5) for v in pos]),
                         "faces":faces(size,uv)})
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
