"""Generate Axoria's hotbar stats. Coordinates are scaled GUI pixels, not screen pixels."""
from io import BytesIO
import json
from PIL import Image, ImageDraw

# The legacy action bar starts 72 GUI units above the bottom of the screen.
ACTION_Y = -72
HUD = "assets/minecraft/textures/gui/sprites/hud/"
TEXTURES = "assets/axoria/textures/font/vitals/"

def _png(image):
    stream = BytesIO()
    image.save(stream, format="PNG")
    return stream.getvalue()

def _hide_player_icons(files):
    # Cover normal, hardcore, container and damage flashes. Leave vehicle hearts alone.
    paths = ["armor_" + state for state in ("empty", "half", "full")]
    for hardcore in ("", "hardcore_"):
        for blink in ("", "_blinking"):
            paths.append("heart/container" + ("_hardcore" if hardcore else "") + blink)
            for effect in ("", "absorbing_", "poisoned_", "withered_", "frozen_"):
                for amount in ("full", "half"):
                    paths.append("heart/" + effect + hardcore + amount + blink)
    assert len(set(paths)) == 47
    transparent = _png(Image.new("RGBA", (9, 9)))
    for path in paths:
        files[HUD + path + ".png"] = transparent
        files.pop(HUD + path + ".png.mcmeta", None)

# Each digit is four by six with a one-pixel, hand-positioned dark shadow.
DIGITS = [
    (6, 9, 9, 9, 9, 6), (2, 6, 2, 2, 2, 15), (14, 1, 2, 4, 8, 15),
    (14, 1, 6, 1, 1, 14), (2, 6, 10, 15, 2, 2), (15, 8, 14, 1, 1, 14),
    (6, 8, 14, 9, 9, 6), (15, 1, 2, 2, 4, 4), (6, 9, 6, 9, 9, 6),
    (6, 9, 9, 7, 1, 6), (1, 1, 2, 4, 8, 8)
]
SMALL = [
    (7,5,5,5,7), (2,6,2,2,7), (6,1,7,4,7), (6,1,6,1,6), (5,5,7,1,1),
    (7,4,6,1,6), (3,4,7,5,7), (7,1,2,4,4), (7,5,7,5,7), (7,5,7,1,6), (0,2,7,2,0)
]

def _ink(pattern, width, color):
    image = Image.new("RGBA", (width+1, len(pattern)+1))
    pen = ImageDraw.Draw(image)
    for offset, tint in ((1, "#180e23"), (0, color)):
        for y, row in enumerate(pattern):
            for x in range(width):
                if row & (1 << (width-1-x)):
                    pen.point((x+offset, y+offset), fill=tint)
    return image

def _defense():
    # Pixel lettering for 'Defense', independent of language and Unicode settings.
    image = Image.new("RGBA", (35, 7))
    for i, pattern in enumerate(((14,9,9,9,9,14), (0,6,9,15,8,7), (3,4,15,4,4,4),
                                 (0,6,9,15,8,7), (0,14,9,9,9,9), (0,7,8,6,1,14),
                                 (0,6,9,15,8,7))):
        image.alpha_composite(_ink(pattern, 4, "#76f4ae"), (i*5, 0))
    return image

def _shield():
    image = Image.new("RGBA", (7,7))
    colors = {"e":"#4bd997", "s":"#167455", "l":"#c1ffe4", "w":"#ffffff"}
    for y,row in enumerate(("lllllll","ewllees","elleees","elleees",".elees.","..ees..","...s...")):
        for x,c in enumerate(row):
            if c in colors:
                ImageDraw.Draw(image).point((x,y),fill=colors[c])
    return image

def _heart(color):
    image = _ink((54,127,127,62,28,8), 7, color)
    ImageDraw.Draw(image).point((1,1), fill="#ffffff")
    return image

def _panel(fill=None):
    image = Image.new("RGBA", (81,9))
    pen = ImageDraw.Draw(image)
    pen.rounded_rectangle((0,0,80,8), radius=2, fill="#120d1fed")
    if fill is None:
        pen.rounded_rectangle((1,1,79,7), radius=1, fill="#123530e8")
        pen.line((3,1,77,1),fill="#28644f")
        return image
    pen.rectangle((1,1,79,7), fill="#392031")
    pen.line((2,1,78,1),fill="#51283d")
    if fill:
        # Keep the white numbers legible even at maximum health.
        top, body, shade = ("#e44270","#b4134d","#76103a") if fill>19 else ("#f96850","#bd2327","#7f1425")
        pen.rectangle((1,1,fill,7), fill=body)
        pen.line((1,1,fill,1),fill=top)
        pen.line((1,7,fill,7),fill=shade)
        if fill<79:
            pen.line((fill,2,fill,6), fill=top)
    return image

def add_vitals_hud(files):
    _hide_player_icons(files)
    providers = [{"type":"space","advances":{chr(0xee00+n):n for n in range(-128,129)}}]

    def bitmap(name, code, icons, y, columns=None):
        w,h = icons[0].size
        columns = columns or len(icons)
        assert len(icons)%columns==0
        atlas = Image.new("RGBA",(columns*w,len(icons)//columns*h))
        chars=[]
        for i, icon in enumerate(icons):
            # BitmapProvider derives advances from the last non-transparent column.
            assert icon.size==(w,h) and icon.getbbox()[2]==w, (name,i,icon.getbbox())
            atlas.paste(icon, ((i%columns)*w,(i//columns)*h))
            if i%columns==0:
                chars.append("")
            chars[-1]+=chr(code+i)
        files[TEXTURES+name+".png"] = _png(atlas)
        providers.append({"type":"bitmap","file":"axoria:font/vitals/"+name+".png",
                          "height":h,"ascent":7-(y-ACTION_Y),"chars":chars})

    bitmap("health",0xec00,[_panel(n) for n in range(80)],-39,10)
    bitmap("defense",0xec50,[_panel()],-49)
    bitmap("hp_digits",0xec60,[_ink(d,4,"#fff9f9") for d in DIGITS],-38)
    bitmap("heart",0xec70,[_heart(c) for c in ("#ffabc9","#9dde43","#ac9bbf","#73eeff")],-38)
    bitmap("def_digits",0xec80,[_ink(d,4,"#91ffc2") for d in DIGITS[:10]],-48)
    bitmap("shield",0xec8a,[_shield()],-48)
    bitmap("def_label",0xec8b,[_defense()],-48)
    bitmap("gold",0xec90,[_ink(d,3,"#ffdf67") for d in SMALL],-47)
    chars="".join(row for provider in providers[1:] for row in provider["chars"])
    assert len(chars)==len(set(chars))==119
    files["assets/axoria/font/vitals.json"]=json.dumps({"providers":providers},separators=(",",":")).encode()
    # The source ZIP still declares only 26.3. Preserve the existing versioned party overlays.
    meta=json.loads(files["pack.mcmeta"].decode("utf-8-sig"))
    if meta["pack"].get("max_format")==[97,1]:
        meta["pack"]["max_format"]=[104,0]
        meta["pack"]["description"]="Axoria • Minecraft Java 26.3 / 26.4"
    files["pack.mcmeta"]=json.dumps(meta,ensure_ascii=False,indent=2).encode()
    print("Verified Axoria vitals font, 80 fill levels and 47 player HUD replacements")
