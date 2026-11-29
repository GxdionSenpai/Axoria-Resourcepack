"""Original low-resolution inventory key sprites inspired by classic pixel RPG keys."""
from PIL import Image
from io import BytesIO

# Every character is one deliberately placed pixel on a 16x16 grid.
# O outline, S shadow, M metal, L lit metal, H specular, G gem, B gem light.
ART={
    "normal": [
        "............OOO.",
        "...........OLMO.",
        "..........OLHMSO",
        ".........OL...SO",
        ".........OM...SO",
        ".........OMMMSO.",
        "........OLMSOO..",
        ".......OLMSO....",
        "......OLMSO.....",
        ".....OLMSO......",
        "....OLMSOO......",
        "...OLMSOMSO.....",
        "..OLMSOLMSO.....",
        ".OLMSOLMSO......",
        ".OSMMSMSO.......",
        "..OOOOOO........"
    ],
    "epic": [
        "...........OOO..",
        "..........OLHMO.",
        ".........OLHGMSO",
        ".........OHG..SO",
        ".........OM...SO",
        ".........OLGMSO.",
        "........OLMSOO..",
        ".......OLMSO....",
        "......OLMSO.....",
        ".....OLMSO......",
        "....OLMSOO......",
        "...OLMSOMSO.....",
        "..OLMSOLMSO.....",
        ".OLMSOLMSO......",
        ".OSMMSMSO.......",
        "..OOOOOO........"
    ],
    "legendary": [
        "............OOO.",
        "...........OHMO.",
        "..........OLHMSO",
        ".........OL...SO",
        ".........OM...SO",
        ".........OLHMSO.",
        "........OLMSOO..",
        ".......OLMSO....",
        "......OLMSO.....",
        ".....OLMSO......",
        "....OLMSOO......",
        "...OLMSOMSO.....",
        "..OLMSOLMSO.....",
        ".OLMSOLMSO......",
        ".OSMMSMSO.......",
        "..OOOOOO........"
    ],
    "mythical": [
        "...........OOOO.",
        "..........OHBLMO",
        ".........OLGGMSO",
        "........OLG...SO",
        "........OM....SO",
        ".........OMGGSO.",
        "........OLMSOO..",
        ".......OLMSO....",
        "......OLMSO.....",
        ".....OLMSO......",
        "....OLMSOO......",
        "...OLMSOMSO.....",
        "..OLMSOLMSO.....",
        ".OLMSOLMSO......",
        ".OSMMSMSO.......",
        "..OOOOOO........"
    ]
}
PALETTES={
"normal": ("#32201d","#674032","#a46543","#d79b69","#ffe0aa","#ac6b40","#f1bb82"),
"epic": ("#30223e","#53376e","#8356ad","#b48bdf","#e7cbff","#71469e","#d2a7ef"),
"legendary": ("#47230e","#925016","#dc9a23","#ffcd52","#fff2ab","#c02b21","#ff7655"),
"mythical": ("#392036","#702e63","#a94e91","#df83c2","#ffcaed","#aa388c","#f5a8da"),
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
