"""Original low-resolution inventory key sprites inspired by classic pixel RPG keys."""
from PIL import Image
from io import BytesIO

# Every character is one deliberately placed pixel on a 16x16 grid.
# O outline, S shadow, M metal, L lit metal, H specular, G gem, B gem light.
ART={
"normal": [
"................",
".........OOOO...",
"........OMLHSO..",
".......OMSOOMO..",
".......OLO..SO..",
".......OMOOOSO..",
"......OMMMSO....",
".....OMLSOO.....",
"....OMLSO.......",
"...OMLSO........",
"..OMLSOMO.......",
".OMLSOMLO.......",
".OSMLOSO........",
"..OMOSO.........",
"...OOO..........",
"................",
],
"epic": [
"................",
"..........O.....",
".........OGO....",
".......OOBGGO...",
"......OGGBGGGO..",
"......OGGSGGO...",
"......OOGGGO....",
".....OMLOOO.....",
"....OMLSO.......",
"...OMLSO........",
"..OMLSOO........",
".OMLSOMLO.......",
".OSMLOMSO.......",
"..OMOSOO........",
"...OOO..........",
"................",
],
"legendary": [
"................",
"........O...O...",
".......OHO.OHO..",
".......OLOOLOO..",
"......OMLBGLOO..",
"......OMGGGMO...",
"......OSMMMSO...",
".....OMLOOO.....",
"....OMLSO.......",
"...OMLSO........",
"..OMLSOMO.......",
".OMLSOMHO.......",
".OSMLOMSO.......",
"..OMOSOO........",
"...OOO..........",
"................",
],
"mythical": [
"................",
"..........O.....",
"........OOBGO...",
".......OBGGGO...",
"......OBGGGBGO..",
".....OGGGBGGGO..",
"......OGGGGGO...",
".....OMOGGGO....",
"....OMLSOO......",
"...OMLSO........",
"..OMLSOGO.......",
".OMLSOGBO.......",
".OSMLOGSO.......",
"..OMOSOO........",
"...OOO..........",
"................",
]}
PALETTES={
"normal": ("#32201d","#674032","#a46543","#d79b69","#ffe0aa","#ac6b40","#f1bb82"),
"epic": ("#291637","#51276d","#8954b5","#bf8be7","#f2d9ff","#7142bd","#d9abff"),
"legendary": ("#47230e","#925016","#dc9a23","#ffcd52","#fff2ab","#c02b21","#ff7655"),
"mythical": ("#350d30","#7a205e","#bd398c","#f278c8","#ffe0f8","#d92ba9","#ffb5f0"),
}

def render_key(tier):
    rows=ART[tier]
    assert len(rows)==16 and all(len(row)==16 for row in rows)
    colors=dict(zip("OSMLHGB",PALETTES[tier]))
    im=Image.new("RGBA",(16,16),(0,0,0,0))
    for y,row in enumerate(rows):
        for x,c in enumerate(row):
            if c!=".":
                rgb=colors[c].lstrip("#")
                im.putpixel((x,y),tuple(int(rgb[i:i+2],16) for i in (0,2,4))+(255,))
    im=im.resize((64,64),Image.Resampling.NEAREST)
    assert {pixel[3] for pixel in im.getdata()}=={0,255}
    out=BytesIO()
    im.save(out,format="PNG",optimize=True)
    return out.getvalue()
