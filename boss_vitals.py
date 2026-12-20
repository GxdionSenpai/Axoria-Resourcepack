"""Axoria's boss-only HUD. The white SOLID boss bar is reserved as its native carrier."""
from PIL import Image, ImageDraw
from io import BytesIO
import json
from dungeon_party import PIXELS
from vitals_hud import _ink, DIGITS
WIDTH=182
FILL=180
GLYPHS="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 /-"
TEXTURES="assets/axoria/textures/font/boss/"
THEMES=[
    ("#493023","#211923","#ffda81","#e9a43f","#a85b23"),
    ("#173f4a","#131f30","#8ff4ff","#27b4cd","#12647f"),
    ("#53422c","#241c2a","#fff3b1","#e4b33c","#96712a"),
]

def png(image):
    out=BytesIO()
    image.save(out,format="PNG")
    return out.getvalue()

def header(theme):
    edge,empty,light,body,dark=THEMES[theme]
    image=Image.new("RGBA",(WIDTH,9))
    d=ImageDraw.Draw(image)
    d.rounded_rectangle((0,0,WIDTH-1,8),radius=2,fill="#100e1cef")
    d.rounded_rectangle((1,1,WIDTH-2,7),radius=1,fill=empty)
    d.line((3,1,WIDTH-4,1),fill=edge)
    d.point((1,4),fill=light)
    d.point((WIDTH-2,4),fill=light)
    return image

def panel(theme,n):
    edge,empty,light,body,dark=THEMES[theme]
    image=Image.new("RGBA",(WIDTH,9))
    d=ImageDraw.Draw(image)
    d.rounded_rectangle((0,0,WIDTH-1,8),radius=2,fill="#100e1f")
    d.rectangle((1,1,WIDTH-2,7),fill=empty)
    d.line((2,1,WIDTH-3,1),fill=edge)
    if n:
        x=min(FILL,2*n)
        d.rectangle((1,1,x,7),fill=body)
        d.line((1,1,x,1),fill=light)
        d.line((1,7,x,7),fill=dark)
        if x<FILL:
            d.line((x,2,x,6),fill=light)
    return image

def add_boss_vitals(files):
    # The native white bossbar is unused by other Axoria features and vanilla bosses.
    # All other colors, overlays, quest bars and mob assets remain unchanged.
    blank=png(Image.new("RGBA",(182,5)))
    for suffix in ["background","progress"]:
        path="assets/minecraft/textures/gui/sprites/boss_bar/white_"+suffix+".png"
        files[path]=blank
        files.pop(path+".mcmeta",None)
    providers=[{"type":"space","advances":{chr(0xf400+n):n for n in range(-256,257)}}]
    def bitmap(name,code,icons,top,columns=None):
        w,h=icons[0].size
        columns=columns or len(icons)
        assert len(icons)%columns==0
        atlas=Image.new("RGBA",(w*columns,h*(len(icons)//columns)))
        chars=[]
        for i,img in enumerate(icons):
            assert img.size==(w,h) and img.getbbox()[2]==w, (name,i,img.getbbox())
            atlas.paste(img,((i%columns)*w,(i//columns)*h))
            if i%columns==0:chars.append("")
            chars[-1]+=chr(code+i)
        files[TEXTURES+name+".png"]=png(atlas)
        providers.append({"type":"bitmap","file":"axoria:font/boss/"+name+".png","height":h,"ascent":7-top,"chars":chars})
    for i,theme in enumerate(THEMES):
        bitmap("bar"+str(i),0xef00+96*i,[panel(i,n) for n in range(91)],8,13)
        bitmap("header"+str(i),0xf030+i,[header(i)],-1)
    # Pixel letters with a 1px shadow, consistent with the Vitals HUD.
    # Spaces are sent as space-provider glyphs, so do not allocate a blank bitmap.
    patterns=PIXELS[:36]+[(1,1,2,4,4),(0,0,7,0,0)]
    alphabet=GLYPHS.replace(" ","")
    assert len(patterns)==len(alphabet)
    def letter_images(color):
        return [_ink(p,3,color) for p in patterns]
    bitmap("name",0xf040,letter_images("#fff4d6"),1)
    bitmap("status",0xf070,letter_images("#ffd672"),1)
    bitmap("hp",0xf0a0,[_ink(p,4,"#fff9f9") for p in DIGITS],9)
    bitmap("hp_label",0xf0b0,[_ink(PIXELS[i],3,"#fff9f9") for i in [7,15]],10)
    chars="".join(row for b in providers[1:] for row in b["chars"])
    assert len(chars)==len(set(chars)) and len(chars)==365, len(chars)
    files["assets/axoria/font/boss_vitals.json"]=json.dumps({"providers":providers},separators=(",",":")).encode()
    print("Verified boss HUD: Breeze, Guardian and shield themes, 91 fill levels each")
