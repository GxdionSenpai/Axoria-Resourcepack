"""Original 32x32 diagonal pixel-art keys, rendered without interpolation."""
from PIL import Image, ImageDraw
from io import BytesIO

PALETTES={
 "normal":("#291d1b","#59372b","#946044","#c68a60","#efb783","#ffe4b2"),
 "epic":("#20152f","#46245f","#7443a4","#a86add","#d6a6fa","#f3dcff"),
 "legendary":("#38200f","#895019","#c98b23","#f5bb43","#ffe182","#fff4c3"),
 "mythical":("#2a102c","#672052","#a92b83","#e04db1","#ff91d8","#ffe0f5"),
}

def render_key(tier):
    o,s,m,l,h,w=PALETTES[tier]
    im=Image.new("RGBA",(32,32),(0,0,0,0))
    d=ImageDraw.Draw(im)
    # Diagonal stem with a distinct two-tooth cut, not a solid club.
    d.polygon([(18,10),(22,14),(11,25),(14,28),(11,31),(8,28),(6,30),(1,25),(4,22),(7,24)],fill=o)
    d.polygon([(18,12),(20,14),(9,25),(12,28),(11,29),(8,26),(6,28),(3,25),(4,24),(7,26)],fill=s)
    d.polygon([(18,12),(19,13),(7,25),(4,25),(6,27),(7,26),(9,26),(10,27),(11,28),(10,29),(7,27),(6,28),(3,25),(4,23),(7,24)],fill=m)
    d.line([(18,13),(7,24),(5,25)],fill=l,width=1)
    d.line([(16,15),(11,20)],fill=h)
    d.point((5,24),fill=h)
    # The collar links the bow and shaft.
    d.polygon([(15,10),(22,17),(19,20),(12,13)],fill=o)
    d.polygon([(15,12),(20,17),(19,18),(14,13)],fill=m)
    d.line([(15,12),(19,16)],fill=h)
    if tier=="normal":
        d.polygon([(21,1),(26,1),(30,5),(30,10),(26,14),(21,16),(16,13),(15,8),(17,4)],fill=o)
        d.polygon([(21,3),(26,3),(28,5),(28,10),(25,12),(21,14),(18,12),(17,8),(19,5)],fill=s)
        d.polygon([(21,3),(25,3),(27,5),(26,7),(24,6),(21,6),(20,8),(20,10),(22,12),(25,11),(26,10),(28,10),(25,13),(21,14),(18,11),(17,8),(19,5)],fill=m)
        d.line([(19,6),(21,4),(25,4)],fill=h)
        d.line([(18,8),(18,10),(20,12)],fill=l)
        # True transparent keyhole with a dark beveled inner edge.
        d.polygon([(22,7),(25,7),(26,9),(24,11),(22,11),(21,9)],fill=o)
        d.polygon([(22,8),(24,8),(25,9),(24,10),(22,10)],fill=(0,0,0,0))
    elif tier=="epic":
        # Open silver-violet frame around an angular amethyst jewel.
        d.polygon([(23,0),(27,3),(29,3),(31,7),(31,11),(27,15),(22,17),(17,14),(14,10),(16,5),(20,5)],fill=o)
        d.polygon([(23,2),(26,5),(29,5),(29,10),(26,13),(22,15),(18,12),(16,9),(18,7),(20,7)],fill=s)
        d.line([(23,2),(26,5),(29,5),(29,9)],fill=l,width=2)
        d.line([(18,7),(16,9),(18,12),(21,14)],fill=m,width=2)
        d.line([(23,3),(25,5)],fill=h)
        d.polygon([(24,5),(28,9),(24,13),(20,9)],fill=o)
        d.polygon([(24,6),(27,9),(24,12),(21,9)],fill=m)
        d.polygon([(24,6),(24,9),(21,9)],fill=h)
        d.polygon([(24,9),(27,9),(24,12)],fill=s)
        d.point((24,7),fill=w)
        d.point((18,9),fill=h);d.point((28,11),fill=h)
    elif tier=="legendary":
        d.polygon([(17,4),(22,7),(24,0),(28,5),(31,3),(31,10),(27,15),(20,17),(15,13),(15,8)],fill=o)
        d.polygon([(18,7),(22,9),(24,3),(27,7),(29,6),(29,10),(26,13),(20,15),(17,12)],fill=m)
        d.line([(18,7),(22,9),(24,3),(27,7),(29,6)],fill=h,width=1)
        d.line([(18,12),(20,14),(26,12)],fill=s,width=2)
        d.polygon([(23,7),(27,10),(23,13),(19,10)],fill="#70211d")
        d.polygon([(23,8),(26,10),(23,12),(20,10)],fill="#d44936")
        d.line([(23,8),(21,10)],fill="#ffb19a")
        d.point((23,8),fill=w)
        d.line([(20,15),(25,14)],fill=l)
    else:
        # Ornate winged rose-crystal bow: open gaps distinguish the wings.
        d.polygon([(24,0),(27,4),(30,1),(31,5),(29,8),(31,10),(30,14),(26,17),(20,18),(16,15),(12,14),(13,9),(17,8),(16,4),(20,6)],fill=o)
        d.polygon([(24,2),(27,6),(29,4),(29,6),(27,9),(29,10),(28,13),(25,15),(20,16),(17,13),(14,12),(15,10),(19,10),(18,7),(21,8)],fill=s)
        d.line([(24,2),(27,6),(29,4)],fill=l,width=1)
        d.line([(15,10),(19,10),(18,7)],fill=h,width=1)
        d.line([(29,10),(28,13),(25,15)],fill=m,width=2)
        d.line([(15,12),(18,14),(20,16)],fill=l,width=1)
        d.polygon([(24,5),(28,10),(24,15),(20,10)],fill=o)
        d.polygon([(24,6),(27,10),(24,14),(21,10)],fill=m)
        d.polygon([(24,6),(24,10),(21,10)],fill=h)
        d.polygon([(24,10),(27,10),(24,14)],fill="#8a207e")
        d.line([(24,7),(22,9)],fill=w)
        d.point((28,12),fill=h);d.point((17,12),fill=w)
        d.point((26,15),fill=h)
    # Preserve a crisp native pixel grid and a completely transparent exterior.
    im=im.resize((64,64),Image.Resampling.NEAREST)
    assert {px[3] for px in im.getdata()}=={0,255}
    out=BytesIO()
    im.save(out,format="PNG",optimize=True)
    return out.getvalue()
