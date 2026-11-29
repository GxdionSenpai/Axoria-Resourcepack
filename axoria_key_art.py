"""Handcrafted 64px Axoria trial-key sprites, with rarity-specific metalwork."""
from PIL import Image, ImageDraw
from io import BytesIO

PALETTES = {
 "normal": ("#24171a","#60352b","#a35d40","#d48d61","#ffcd99","#ffead0"),
 "epic": ("#20102f","#4c226e","#8143ad","#b77ae4","#e3b3ff","#faeaff"),
 "legendary": ("#301a11","#784018","#bb7c1c","#edb942","#ffe58b","#fff7d0"),
 "mythical": ("#280b28","#6b1a57","#b82d8b","#f05dc1","#ffa8ec","#fff0fc"),
}

def render_key(tier):
    dark, shade, mid, light, bright, white = PALETTES[tier]
    im=Image.new("RGBA",(48,48),(0,0,0,0))
    d=ImageDraw.Draw(im)
    # Long tapered forged shaft and notched bit; broad readable silhouette.
    d.polygon([(18,18),(28,18),(27,32),(35,32),(36,36),(32,36),(32,39),(37,39),(37,44),(17,44),(16,40),(19,37)],fill=dark)
    d.polygon([(20,20),(25,20),(24,34),(33,34),(33,35),(29,35),(29,40),(35,40),(35,42),(19,42),(19,40),(21,37)],fill=shade)
    d.polygon([(21,20),(24,20),(23,36),(21,39),(21,40),(33,40),(33,41),(20,41),(20,39)],fill=mid)
    d.line([(21,21),(21,35),(19,39)],fill=light,width=1)
    d.line([(23,40),(32,40)],fill=light)
    d.point((21,23),fill=bright)
    d.rectangle((18,19,28,22),fill=dark)
    d.rectangle((19,19,27,20),fill=mid)
    d.line([(20,19),(25,19)],fill=bright)
    # Tier-dependent crown silhouettes with a common skull-like center.
    outlines={
      "normal":[(15,4),(30,4),(35,8),(36,15),(32,19),(27,21),(19,21),(12,18),(10,13),(11,8)],
      "epic":[(24,1),(30,5),(36,5),(39,11),(36,17),(32,20),(25,22),(16,20),(10,16),(8,11),(12,5),(18,5)],
      "legendary":[(24,1),(29,5),(34,2),(37,8),(41,9),(39,17),(33,21),(28,23),(19,23),(12,20),(7,16),(6,9),(11,8),(14,2),(19,5)],
      "mythical":[(24,0),(29,4),(35,1),(36,7),(42,5),(40,12),(43,16),(36,21),(28,24),(19,24),(11,21),(5,16),(8,12),(6,5),(12,7),(13,1),(19,4)]
    }
    d.polygon(outlines[tier],fill=dark)
    # Rim is tinted metal, not a flat grey plate.
    d.polygon([(15,6),(31,6),(34,10),(34,15),(29,19),(18,19),(13,16),(12,11)],fill=shade)
    d.polygon([(16,7),(29,7),(32,10),(31,12),(28,13),(16,13),(14,11)],fill=mid)
    d.line([(16,7),(28,7),(31,9)],fill=light,width=2)
    d.line([(16,7),(22,7)],fill=bright)
    d.polygon([(15,12),(31,12),(30,16),(27,18),(20,18),(16,16)],fill="#29282e")
    d.rectangle((16,12,20,14),fill=dark)
    d.rectangle((27,12,31,14),fill=dark)
    eye="#e94c39" if tier=="legendary" else bright
    d.rectangle((17,12,19,13),fill=eye)
    d.rectangle((28,12,30,13),fill=eye)
    d.point((17,12),fill=white);d.point((28,12),fill=white)
    d.polygon([(23,13),(25,13),(25,15),(24,16),(23,15)],fill=dark)
    d.line([(20,17),(22,17)],fill=mid)
    d.line([(26,17),(28,17)],fill=mid)
    if tier!="normal":
        # Faceted central crystal with high contrast bevel.
        d.polygon([(24,1),(30,7),(24,13),(18,7)],fill=dark)
        d.polygon([(24,2),(28,7),(24,11),(20,7)],fill=mid)
        d.polygon([(24,2),(24,7),(20,7)],fill=bright)
        d.polygon([(24,7),(28,7),(24,11)],fill=shade)
        d.point((24,4),fill=white)
        d.line([(12,7),(10,11),(12,15)],fill=mid,width=2)
        d.line([(35,7),(37,11),(35,15)],fill=mid,width=2)
        d.point((11,10),fill=bright);d.point((36,10),fill=light)
    if tier in ("legendary","mythical"):
        for x in (13,35):
            d.polygon([(x,3),(x+3,7),(x,10),(x-3,7)],fill=shade)
            d.polygon([(x,4),(x+2,7),(x,8),(x-2,7)],fill=light)
            d.point((x,5),fill=white)
        d.line([(12,17),(16,20),(20,21)],fill=light,width=2)
        d.line([(28,21),(33,19),(36,16)],fill=mid,width=2)
        d.rectangle((20,27,25,29),fill=dark)
        d.line([(21,27),(24,27)],fill=bright)
    if tier=="mythical":
        for x,y in ((8,7),(39,7),(8,16),(39,16)):
            d.point((x,y),fill=bright)
        d.line([(12,2),(10,5)],fill=light)
        d.line([(35,2),(37,5)],fill=light)
        d.line([(18,41),(20,43),(34,43)],fill=mid)
    # Pixel-perfect centered 48px art on a 64px transparent canvas.
    canvas=Image.new("RGBA",(64,64),(0,0,0,0))
    canvas.paste(im,(8,8))
    # Fill more of the item frame without interpolation or translucent edges.
    box=canvas.getbbox()
    sprite=canvas.crop(box)
    scale=min(58/sprite.width,58/sprite.height)
    sprite=sprite.resize((round(sprite.width*scale),round(sprite.height*scale)),Image.Resampling.NEAREST)
    canvas=Image.new("RGBA",(64,64),(0,0,0,0))
    canvas.paste(sprite,((64-sprite.width)//2,(64-sprite.height)//2))
    assert {px[3] for px in canvas.getdata()}=={0,255}
    out=BytesIO();canvas.save(out,format="PNG",optimize=True)
    return out.getvalue()
