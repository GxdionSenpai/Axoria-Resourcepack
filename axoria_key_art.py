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

# Front-facing, compact five-point head and separate metal shaft.
STAR=["......B......","......D......",".....BEB.....",".....BDC.....","BBBBBDEBBBBBB","BDDDEEECCDDCB",".BCCDECCDDCB.","..BCDECCDCB..","...BDECCDB...","..BDDEBCDDB..","..BBBBBBBBB.."]
SHAFT=[".....abc.....",".....adc.....",".....bdc.....",".....bdc.....",".....bdcbb...",".....bdcba...",".....bdcbb...",".....bdecb...",".....bccba...",".....aaaaa..."]
def render_key(tier):
    palette=dict(zip("ABCDEabcde",PALETTES[tier]))
    im=Image.new("RGBA",(16,20),(0,0,0,0))
    def paint(rows,offset):
        for y,row in enumerate(rows):
            for x,c in enumerate(row):
                if c!=".":
                    h=palette[c]
                    im.putpixel((x+1,y+offset),tuple(int(h[i:i+2],16) for i in (1,3,5))+(255,))
    paint(SHAFT,9)
    paint(STAR,0)
    canvas=Image.new("RGBA",(64,64),(0,0,0,0))
    canvas.paste(im.resize((48,60),Image.Resampling.NEAREST),(8,2))
    assert {p[3] for p in canvas.getdata()}=={0,255}
    out=BytesIO();canvas.save(out,format="PNG",optimize=True)
    return out.getvalue()
