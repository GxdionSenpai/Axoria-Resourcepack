"""Four recolors of a single hand-pixelled star key, based on the supplied reference."""
from PIL import Image
from io import BytesIO

ART=[".......OO.......","......OMHO......","......OMLO......",".....OMLLO......","..OOOOMLLMOOOO..",".OMLLLLHLLLMMOO.",".OSMMLHLMMSSOO..","...OMLLLMSO.....","..OMLMSMLMO.....","..OSMOOOSMO.....","....OOMSOO......",".....OLSO.......","....OMLSO.......","....OMLSOO......","...OMLMMMSO.....","...OSMMMMOO.....","....OOOOOO......"]
# outline, shadow, metal, highlight, brightest
PALETTES={
 "normal":("#49271d","#78432c","#b77649","#e1a76d","#ffe0a3"),
 "epic":("#29163d","#512b76","#8952ba","#bd89e8","#ead1ff"),
 "legendary":("#572619","#a14a21","#dc9226","#ffc74e","#fff0a1"),
 "mythical":("#151419","#27252e","#44434d","#686773","#a09faa"),
}

def render_key(tier):
    assert all(len(row)==16 for row in ART)
    palette=dict(zip("OSMLH",PALETTES[tier]))
    im=Image.new("RGBA",(18,18),(0,0,0,0))
    for y,row in enumerate(ART):
        for x,c in enumerate(row):
            if c==".":
                continue
            color=palette[c]
            if tier=="legendary" and y in (7,8) and x in (6,7,8) and c in "MLH":
                color={"M":"#b82d24","L":"#e74b32","H":"#ff9270"}[c]
            im.putpixel((x+1,y),tuple(int(color[i:i+2],16) for i in (1,3,5))+(255,))
    # Preserve individual square pixels. All four keys share exactly one silhouette.
    im=im.resize((64,64),Image.Resampling.NEAREST)
    assert {p[3] for p in im.getdata()}=={0,255}
    out=BytesIO();im.save(out,format="PNG",optimize=True)
    return out.getvalue()
