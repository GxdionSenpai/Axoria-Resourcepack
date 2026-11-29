"""Source-sampled star key silhouette, with four Axoria recolors."""
from PIL import Image
from io import BytesIO

# Uppercase = star metal, lowercase = shaft. Same sampled shape for every tier.
PALETTES={
 "normal":("#57301d","#824629","#af7040","#d89a60","#ffe1ae","#38231d","#62402b","#976449","#bf8b60","#eac19a"),
 "epic":("#39214e","#58317a","#8653af","#b980e1","#e6c4ff","#21132f","#44285e","#69458f","#986dc3","#d2a9fa"),
 "legendary":("#7c4014","#ad6819","#e3a42a","#ffdb68","#fff2b0","#4a1616","#8b2822","#c74330","#ed6949","#ffb48b"),
 "mythical":("#19191e","#2b2c33","#484951","#70727b","#a6a9b0","#121218","#22232b","#383943","#555761","#858893"),
}

from math import sin, cos, pi
from PIL import ImageDraw, ImageFilter

def render_key(tier):
    # Regular five-point star: all tips use the same radius and angular spacing.
    # Rasterize at native pixel resolution, not by rotating the skewed reference.
    palette=dict(zip("ABCDEabcde",PALETTES[tier]))
    im=Image.new("RGBA",(32,32),(0,0,0,0))
    d=ImageDraw.Draw(im)
    # Straight, centered shaft, with the original right-facing stepped bit.
    d.polygon([(12,16),(19,16),(19,24),(23,24),(23,27),(20,27),(20,28),(23,28),(23,31),(12,31)],fill=palette["a"])
    d.polygon([(13,17),(18,17),(18,25),(22,25),(22,26),(19,26),(19,29),(22,29),(22,30),(13,30)],fill=palette["b"])
    d.rectangle((14,18,16,29),fill=palette["c"])
    d.line([(14,18),(14,29),(20,29)],fill=palette["d"])
    d.line([(15,19),(15,25)],fill=palette["e"])
    d.line([(17,25),(21,25)],fill=palette["c"])
    # Five equal-length points at 72-degree intervals, upright and centered.
    mask=Image.new("L",(32,32),0)
    pts=[]
    for i in range(10):
        angle=-pi/2+i*pi/5
        radius=13.2 if i%2==0 else 6.0
        pts.append((15.5+radius*cos(angle),13.5+radius*sin(angle)))
    ImageDraw.Draw(mask).polygon(pts,fill=255)
    # Explicit mirror on the pixel grid avoids left/right rounding artifacts.
    for y in range(32):
        for x in range(16):
            v=max(mask.getpixel((x,y)),mask.getpixel((31-x,y)))
            mask.putpixel((x,y),v)
            mask.putpixel((31-x,y),v)
    inner=mask.filter(ImageFilter.MinFilter(3))
    for y in range(32):
        for x in range(32):
            if not mask.getpixel((x,y)):
                continue
            if not inner.getpixel((x,y)):
                color=palette["B"] if not mask.getpixel((x,max(0,y-1))) or (x>0 and not mask.getpixel((x-1,y))) else palette["A"]
            else:
                # Consistent top-left metallic lighting, without stray pixels.
                color=palette["D"] if x+y<26 else palette["C"]
                if x+y<19: color=palette["E"]
                elif x+y>39: color=palette["B"]
            im.putpixel((x,y),tuple(int(color[i:i+2],16) for i in (1,3,5))+(255,))
    # Native pixels map to exact 2x2 texels, with no uneven scaling.
    canvas=im.resize((64,64),Image.Resampling.NEAREST)
    assert {p[3] for p in canvas.getdata()}=={0,255}
    out=BytesIO();canvas.save(out,format="PNG",optimize=True)
    return out.getvalue()
