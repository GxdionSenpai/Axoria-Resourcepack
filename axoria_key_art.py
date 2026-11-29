"""Original Axoria pixel keys inspired by the vanilla trial-key silhouette."""
from PIL import Image, ImageDraw
from io import BytesIO

PALETTES = {
    "normal": ("#342723","#75432e","#b96b44","#df9c70","#ffe0ad"),
    "epic": ("#291b39","#553076","#9651cf","#c58af3","#f2d4ff"),
    "legendary": ("#43291c","#936022","#dca334","#ffe08a","#fff3c6"),
    "mythical": ("#39142e","#8c285f","#d939a0","#fa82d8","#ffd3f0"),
}

def render_key(tier):
    dark, shadow, mid, light, shine = PALETTES[tier]
    im = Image.new("RGBA",(32,32),(0,0,0,0))
    d = ImageDraw.Draw(im)
    # Broad stepped skull bow and vertical, right-facing bit: vanilla proportions.
    d.polygon([(10,13),(19,13),(19,22),(24,22),(24,26),(21,26),(21,29),(10,29),(10,26),(12,26),(12,17)],fill=dark)
    d.polygon([(13,14),(17,14),(17,24),(22,24),(22,25),(19,25),(19,27),(12,27),(12,26),(14,26),(14,17)],fill=shadow)
    d.line([(14,16),(14,24),(16,26),(19,26)],fill=mid,width=2)
    d.line([(15,16),(15,23)],fill=light)
    d.line([(16,24),(20,24)],fill=light)
    if tier=="normal":
        head=["....########....","..############..",".##############.","################","################","################",".##############.","..############..","...##########...",".....######....."]
    else:
        head=[".....######.....","...##########...","..############..",".##############.","################","################",".##############.","..############..","...##########...",".....######....."]
    for y,row in enumerate(head,3):
        for x,c in enumerate(row,8):
            if c=="#":d.point((x,y),fill="#202126")
    d.polygon([(11,5),(20,5),(22,7),(22,10),(19,13),(12,13),(10,10),(10,7)],fill="#41434a")
    d.polygon([(12,5),(19,5),(21,7),(20,8),(12,8),(11,7)],fill="#777980")
    d.line([(13,5),(18,5)],fill="#a4a4a4")
    d.rectangle((10,9,12,11),fill=shadow)
    d.rectangle((19,9,21,11),fill=shadow)
    d.point((11,9),fill=light);d.point((20,9),fill=light)
    d.polygon([(15,9),(17,9),(17,11),(16,12),(15,11)],fill=dark)
    d.rectangle((13,13,18,15),fill=shadow)
    d.line([(14,13),(17,13)],fill=mid)
    if tier!="normal":
        d.polygon([(16,2),(19,5),(16,8),(13,5)],fill=dark)
        d.polygon([(16,3),(18,5),(16,7),(14,5)],fill=mid)
        d.point((16,4),fill=shine)
        d.point((15,5),fill=light)
        d.line([(9,8),(9,10)],fill=mid)
        d.line([(22,8),(22,10)],fill=mid)
    if tier=="legendary":
        d.rectangle((11,9,12,10),fill="#d94b35")
        d.rectangle((19,9,20,10),fill="#d94b35")
        d.line([(11,12),(13,13)],fill=light)
        d.line([(19,13),(21,12)],fill=light)
    if tier=="mythical":
        d.point((9,4),fill=light);d.point((22,4),fill=light)
        d.point((8,5),fill=mid);d.point((23,5),fill=mid)
        d.line([(13,18),(13,23)],fill=light)
    im=im.resize((64,64),Image.Resampling.NEAREST)
    assert {p[3] for p in im.getdata()}=={0,255}
    out=BytesIO();im.save(out,format="PNG",optimize=True)
    return out.getvalue()
