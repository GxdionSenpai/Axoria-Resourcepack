"""Compact upright star key based on the supplied pixel-art reference."""
from PIL import Image
from io import BytesIO

# Uppercase = star metal, lowercase = shaft. Same sampled shape for every tier.
PALETTES={
 "normal":("#57301d","#824629","#af7040","#d89a60","#ffe1ae","#38231d","#62402b","#976449","#bf8b60","#eac19a"),
 "epic":("#39214e","#58317a","#8653af","#b980e1","#e6c4ff","#21132f","#44285e","#69458f","#986dc3","#d2a9fa"),
 "legendary":("#7c4014","#ad6819","#e3a42a","#ffdb68","#fff2b0","#4a1616","#8b2822","#c74330","#ed6949","#ffb48b"),
 "mythical":("#19191e","#2b2c33","#484951","#70727b","#a6a9b0","#121218","#22232b","#383943","#555761","#858893"),
}

ART=[
  "...............",
  ".......B.......",
  "......BDB......",
  "......BDB......",
  ".....BCDCB.....",
  ".BBBBCCDDCBBBB.",
  ".BDDDDDDDDCCCB.",
  "..BCDDDCDDCCB..",
  "...BCDDDDCCB...",
  "....BCDDDCB....",
  "...BCDDCDCCB...",
  "...BDCB.BCDB...",
  "..BDB.....BDB..",
  "..BB..aba..BB..",
  "......bda......",
  "......bda......",
  "......bda......",
  "......bda......",
  "......bdaa.....",
  "......bdcba....",
  "......bda......",
  "......bdaa.....",
  "......bdecba...",
  "......bddcba...",
  "......aaaaaa...",
  "..............."
]

def render_key(tier):
    palette=dict(zip("ABCDEabcde",PALETTES[tier]))
    im=Image.new("RGBA",(32,32),(0,0,0,0))
    for y,row in enumerate(ART):
        assert len(row)==15
        for x,c in enumerate(row):
            if c!=".":
                h=palette[c]
                im.putpixel((x+8,y+3),tuple(int(h[i:i+2],16) for i in (1,3,5))+(255,))
    # Equal square texels, compact head and long upright shaft like reference 1.
    canvas=im.resize((64,64),Image.Resampling.NEAREST)
    assert {p[3] for p in canvas.getdata()}=={0,255}
    out=BytesIO();canvas.save(out,format="PNG",optimize=True)
    return out.getvalue()
