"""Axoria's original medieval character collection.
Native 64x64 CLASSIC Minecraft UVs, professionally layered 1-pixel artwork.
Every role has 8 clothing/hat silhouettes, 4 distinct editions, and independent
faces. No scraped skins, client mods or runtime downloads.
"""
from io import BytesIO
from PIL import Image, ImageDraw
import random

VARIANTS = 32  # Keep the existing paths intact for older plugins.
GENDERED_VARIANTS = 64
ROLES = ("guard","noble","scholar","smith","sailor","villager","farmer","merchant","healer","miner")

def rgb(s):
    return tuple(int(s[i:i+2],16) for i in (0,2,4))

# cloth, accent, trousers, undershirt. Deliberately separate hues and values.
PALETTES = {
 "guard": ("293a55 d9b46b 303849 8c9ea4", "344b42 bcc8b2 353b38 8c927d", "722f41 e3ba67 34323d d1c4aa", "26394a 92bbca 283038 7b8893"),
 "noble": ("5d355d ebc16c 37283e ebd5b9", "2c446c edcf85 282f46 c2d8d1", "873e3c f0c19a 472b35 ebd4bb", "3e6965 e7d1a2 2b4143 e2dfc5"),
 "scholar": ("4d426c c8abdf 34344b d1c7c0", "304b5e e0b969 283342 bbc9c2", "6b5042 d6b781 403633 e1d2b1", "47644e e5ca87 303d3b c2cfaf"),
 "smith": ("68514a d0b07e 373237 aaa599", "3e5961 d0bfa1 2e4247 8a9b91", "654239 b8beb4 3d3230 c3a287", "46464e c88c5d 303036 7c9298"),
 "sailor": ("274d68 e2d5a5 2b3846 d0d4c3", "376c6b e6c581 32454a d1c0a3", "855344 e1b87b 473a36 d8d4b8", "454c72 b9d8db 2c334a c8c9bb"),
 "villager": ("586d44 e0c68f 3c4938 c7c5a2", "854e54 d6b597 4d353e dcd0b6", "496788 e5c384 34465f c1d0d1", "906540 e1c7a2 554033 e1cfab"),
 "farmer": ("5d7543 e9c780 46513a d5ccab", "915d39 d4b978 55412f e3d9b7", "4c7562 c8d391 354a39 d1dbc0", "735748 e8cd99 4b3830 d8bda0"),
 "merchant": ("74394d e9b968 3b2e46 ebd1ae", "2f676c d9d19a 303e4d b9d5d3", "765394 e9c9de 46364d d7d2c5", "996843 edcf8a 513b31 ead7b4"),
 "healer": ("4e7666 dce4bd 394b43 e8e1c6", "786a9b cbe3e1 4b4264 e8dfdd", "987545 e8dba8 594932 ece2c4", "4f7383 cadddf 344957 dde0ce"),
 "miner": ("3c5664 e1b269 333d44 96abb0", "665044 d7ad6d 3e3434 bba389", "557251 cfcb82 384539 a5b2a1", "53515e bbc5c8 35343f 9c9da7"),
}
SKINS = [rgb(x) for x in ("f3c7a3","e2ad84","cf956e","b77850","9b6447","794a37","efb9a5","c58b74","a86c55","e8ba91")]
HAIRS = [rgb(x) for x in ("382a2a","70462d","bf8951","252d34","8a4031","bcb3a0","635064","4e3734","d1aa68","74777b","3b252b","956d45")]
EYES = [rgb(x) for x in ("66503a","4c7f85","63804d","9c7041","506a98","553b35","8d798b","4e5e56")]
LEATHER = rgb("62402e"); BOOT = rgb("3b2b29"); STEEL = rgb("8999a6")
DARK = rgb("252832"); LIGHT = rgb("ebdfc6")

def mix(a,b,t):
    return tuple(round(x+(y-x)*t) for x,y in zip(a,b))

def shade(c,k):
    # Warm light and cool shadows, not random RGB noise.
    return mix(c,(255,239,210),k) if k>=0 else mix(c,(25,25,40),-k)

def opacity(c): return (*c[:3],255)

class Face:
    def __init__(self,img,x,y,w,h):
        self.img=img; self.x=x;self.y=y;self.w=w;self.h=h
    def p(self,x,y,c):
        if 0<=x<self.w and 0<=y<self.h:self.img.putpixel((self.x+x,self.y+y),opacity(c))
    def box(self,x,y,x2,y2,c):
        for j in range(max(y,0),min(y2,self.h-1)+1):
            for i in range(max(x,0),min(x2,self.w-1)+1):self.p(i,j,c)
    def row(self,y,x1,x2,c): self.box(x1,y,x2,y,c)
    def col(self,x,y1,y2,c): self.box(x,y1,x,y2,c)
    def line(self,x,y,x2,y2,c):
        dx=abs(x2-x);dy=-abs(y2-y);sx=1 if x<x2 else -1;sy=1 if y<y2 else -1;err=dx+dy
        while True:
            self.p(x,y,c)
            if x==x2 and y==y2:break
            e=2*err
            if e>=dy:err+=dy;x+=sx
            if e<=dx:err+=dx;y+=sy
    def clear(self,x,y):
        if 0<=x<self.w and 0<=y<self.h:self.img.putpixel((self.x+x,self.y+y),(0,0,0,0))
    def fabric(self,c,kind="cloth",brightness=0,phase=0):
        # Deliberately contiguous shapes and small high-frequency weave; keep
        # cloth folds, metal planes, leather grain and hair locks distinct.
        for y in range(self.h):
            for x in range(self.w):
                if kind=="skin":
                    k=.07 if x<self.w/2 else -.035
                    k-=.11 if y>=self.h-1 else 0
                elif kind=="metal":
                    k=(.22 if y in (0,1) else -.12 if y>=self.h-2 else .035)
                    k+=.12 if x==1 else -.07 if x==self.w-1 else 0
                    k+=.03*((x+y+phase)%3-1)
                elif kind=="hair":
                    k=([-.10,.10,.01,-.14,.11,.025,-.07,.06][(x+phase)%8])
                    k+=.09 if y<=2 else -.06 if y>=self.h-2 else 0
                elif kind=="leather":
                    k=.12 if x==1 else -.14 if x==self.w-1 else -.035
                    k+=.09 if y%5==1 else 0
                else:
                    # Folds run along the fabric; a small diagonal weave.
                    k=[-.15,.065,.09,-.07,-.12,.08,.04,-.11][(x+(y//5)+phase)%8]
                    k+=.055 if y<2 else -.07 if y>=self.h-2 else 0
                    k+=.025 if (x+y+phase)%4==0 else 0
                self.p(x,y,shade(c,max(-.65,min(.65,k+brightness))))
    def stitching(self,x,y1,y2,c):
        for y in range(y1,y2+1,2):self.p(x,y,c)

def uv(img,x,y,w,h,d):
    return {"top":Face(img,x+d,y,w,d),"bottom":Face(img,x+d+w,y,w,d),
            "right":Face(img,x,y+d,d,h),"front":Face(img,x+d,y+d,w,h),
            "left":Face(img,x+d+w,y+d,d,h),"back":Face(img,x+2*d+w,y+d,w,h)}

def paint(net,c,kind="cloth",phase=0):
    for side,f in net.items():
        f.fabric(c,kind,{"top":.12,"bottom":-.22,"right":-.04,"front":0,"left":-.095,"back":-.045}[side],phase)

def crest(f,x,y,c,shape,shadow=None):
    if shadow is None:shadow=shade(c,-.44)
    shapes=(
      ("010","111","010"), # cross
      ("101","111","010"), # lily
      ("010","101","010"), # diamond
      ("110","011","110"), # runic knot
      ("111","101","111"), # buckle/seal
      ("100","111","001"), # lightning
      ("010","111","101"), # crown
      ("101","010","101"), # stars
    )
    for j,row in enumerate(shapes[shape%len(shapes)]):
        for i,v in enumerate(row):
            if v=="1":f.p(x+i,y+j,c if j<2 else shadow)

def rim(f,y,c):
    f.row(y,0,f.w-1,shade(c,.25)); f.row(y+1,0,f.w-1,shade(c,-.30))

def band(f,y,c,metal=False):
    f.row(y,0,f.w-1,shade(c,.10));f.row(y+1,0,f.w-1,shade(c,-.29))
    if metal:
        for x in range(0,f.w,3):f.p(x,y,shade(c,.44))

def buckle(f,x,y,c):
    f.box(x,y,x+2,y+2,shade(c,-.30))
    f.row(y,x,x+2,shade(c,.34));f.p(x,y+1,shade(c,.18));f.p(x+2,y+1,c)
    f.p(x+1,y+1,shade(LEATHER,-.30));f.p(x+1,y+2,shade(c,.10))

def pocket(f,x,y,w,c,trim):
    f.box(x,y,x+w-1,y+3,shade(c,-.27));f.row(y,x,x+w-1,shade(c,.22))
    f.row(y+2,x+1,x+w-1,c);f.row(y+3,x,x+w-1,shade(c,-.42))
    f.p(x+w//2,y+1,trim)

def hair_head(base,outer,skin,hair,eye,hstyle,beard,features,role,cloth,accent,style,presentation=None,edition=0):
    paint(base,skin,"skin")
    face=base["front"]; hat=outer["front"]
    paint({"top":base["top"]},hair,"hair",hstyle)
    # Back and sides: shaved, flowing, braided, bob, fringe, curly, tied.
    long=hstyle in (2,4,6,9)
    for side in ("left","right","back"):
        f=base[side]; o=outer[side]
        height=7 if side=="back" or long else 3+(hstyle in (1,5,7))
        for y in range(height+1):
            for x in range(8):
                if side!="back" and y>=4 and not long and x in (4,5):continue
                k=[-.15,.03,.17,-.05,-.10,.10,.025,-.18][(x+hstyle+y//3)%8]
                f.p(x,y,shade(hair,k-.08*(y==height)))
                if (y<3 or long and (x+y+hstyle)%3!=0 or side=="back" and x%3!=1):
                    o.p(x,y,shade(hair,k+.06))
        if side!="back" and not long:
            f.box(4,4,5,5,shade(skin,-.17));f.p(4,4,shade(skin,.13))
    # Hairline on front: expressive hand-designed 8-pixel silhouettes.
    fringes=(
     ("11111111","11011111","10000001"),("11111111","11111111","11100111"),
     ("11111111","11100111","11000011"),("11111111","11111110","11000000"),
     ("11111111","11001111","10000111"),("11111111","10111011","10000001"),
     ("11111111","11000011","11000011"),("11111111","11110111","00010001"),
     ("11111111","11111111","00011000"),("11111111","11011011","10000001"))
    for y,row in enumerate(fringes[hstyle%len(fringes)]):
        for x,ch in enumerate(row):
            if ch=="1":
                v=shade(hair,[.13,.03,-.12,.13,-.06,.08,.01,-.15][(x+hstyle)%8]-(.08 if y==2 else 0))
                face.p(x,y,v);hat.p(x,y,shade(v,.04))
    for x in (0,7):
        if long:
            for y in range(3,8):
                face.p(x,y,shade(hair,-.08));hat.p(x,y,shade(hair,.02 if y%3 else .18))
        elif hstyle in (1,3,7): face.p(x,3,shade(hair,-.08))
    # Real eyes with sclera, iris, brows and bridge of the nose.
    face.p(1,3,shade(hair,-.22));face.p(2,3,shade(skin,-.27))
    face.p(5,3,shade(skin,-.27));face.p(6,3,shade(hair,-.22))
    face.p(1,4,shade(LIGHT,-.04));face.p(2,4,shade(eye,-.30))
    face.p(5,4,shade(eye,-.30));face.p(6,4,shade(LIGHT,-.04))
    face.p(3,4,shade(skin,.14));face.p(4,4,shade(skin,-.06))
    face.p(3,5,shade(skin,.09));face.p(4,5,shade(skin,-.20))
    face.p(1,5,mix(skin,rgb("ba645e"),.17));face.p(6,5,mix(skin,rgb("ba645e"),.17))
    face.p(3,6,shade(skin,-.35));face.p(4,6,shade(skin,-.30))
    face.row(7,2,5,shade(skin,-.11));face.p(0,6,shade(skin,-.16));face.p(7,6,shade(skin,-.18))
    if beard in (1,2,3):
        for y in range(5,8):
            for x in range(8):
                if (y==5 and x in (0,1,6,7)) or (y==6 and (x<3 or x>4 or beard==3)) or (y==7 and (beard!=2 or 2<=x<=5)):
                    face.p(x,y,shade(hair,.06 if x%3==0 else -.10));hat.p(x,y,shade(hair,.04 if y==6 else -.12))
        if beard==3:
            hat.p(2,6,shade(hair,.13));hat.p(5,6,shade(hair,.13));hat.clear(3,6);hat.clear(4,6)
    if features=="scar": face.p(6,2,shade(skin,-.33));face.p(6,3,shade(skin,-.22));face.p(5,5,shade(skin,-.18))
    if features=="freckles":
        for x,y in ((1,5),(2,5),(5,5),(6,5)):face.p(x,y,mix(skin,rgb("8c563e"),.33))
    if features=="elder":
        face.p(0,4,shade(skin,-.27));face.p(7,4,shade(skin,-.27));face.p(1,6,shade(skin,-.18));face.p(6,6,shade(skin,-.18))
    if presentation=="female":
        # A visible open face instead of a beard/moustache. Vary lashes,
        # brows, lip shape, earrings and freckles at native pixel scale.
        lash=shade(hair,-.25)
        for x in (1,6):face.p(x,3,lash)
        face.p(2,3,shade(hair,-.04));face.p(5,3,shade(hair,-.04))
        face.p(1,4,shade(LIGHT,.16));face.p(6,4,shade(LIGHT,.16))
        face.p(2,4,shade(eye,-.18));face.p(5,4,shade(eye,-.18))
        # No heavy shadow under the nose/chin (it reads as facial hair at
        # Minecraft's small scale). Keep the face clear and express the mouth
        # with two softly coloured pixels.
        face.p(3,5,shade(skin,.07));face.p(4,5,shade(skin,-.06))
        lip=mix(skin,rgb("b45b70"),.40+(edition%3)*.07)
        face.p(3,6,shade(lip,.10));face.p(4,6,shade(lip,-.02))
        face.row(7,2,5,shade(skin,-.04))
        if features!="freckles":
            for x in (1,6):face.p(x,5,mix(skin,rgb("c97776"),.24))
        if edition%3==0:
            hat.p(0,6,shade(accent,.24));hat.p(7,6,shade(accent,.24))
        # Fringe/top highlights are more legible than a flat cap.
        for x,y in ((2,0),(3,1),(5,0)):hat.p(x,y,shade(hair,.18))
    elif presentation=="male":
        # Distinct brows and nose; a large part of the male collection remains clean-shaven.
        if edition%2==0:
            face.p(1,3,shade(hair,-.28));face.p(2,3,shade(hair,-.10))
            face.p(5,3,shade(hair,-.10));face.p(6,3,shade(hair,-.28))
        if beard==0 and edition%4==3:
            for x in (1,2,5,6):face.p(x,7,mix(skin,hair,.28))
    # Role-specific headwear (on the hat layer), designed around visible eyes.
    headwear={
        "guard":("helmet","helmet","band","helmet","hood","helmet","circlet","fur"),
        "noble":("circlet","hairpin","circlet","hood","hairpin","circlet","band","fur"),
        "scholar":("hood","spectacles","hood","circlet","spectacles","hood","band","hairpin"),
        "smith":("band","goggles","hairpin","cap","band","goggles","cap","band"),
        "sailor":("bandana","cap","bandana","hood","cap","bandana","fur","hairpin"),
        "villager":("hairpin","cap","band","hood","hairpin","bandana","fur","spectacles"),
        "farmer":("straw","bandana","straw","cap","hairpin","straw","hood","band"),
        "merchant":("band","cap","hairpin","circlet","spectacles","hood","bandana","fur"),
        "healer":("hood","hairpin","band","spectacles","hood","hairpin","circlet","cap"),
        "miner":("lamp","goggles","cap","lamp","bandana","lamp","fur","goggles")
    }[role][style]
    if presentation=="female":
        # Leave plenty of distinctly styled hair visible, including on warriors
        # and artisans; alternate practical protective headwear with open faces.
        if headwear in ("hood","cap","fur","straw","helmet","lamp") and edition%8 not in (3,6):
            headwear=("hairpin","band","circlet","bandana")[style%4]
        if headwear=="hairpin" and edition%3==0:headwear="circlet"
    elif presentation=="male" and headwear in ("hood","helmet","fur","cap") and edition%4==1:
        headwear="band"
    if headwear in ("helmet","hood","cap","straw","lamp","fur"):
        material={"helmet":STEEL,"hood":cloth,"cap":shade(cloth,-.13),"straw":rgb("bb9350"),
                  "lamp":shade(LEATHER,.04),"fur":rgb("a29685")}[headwear]
        k="metal" if headwear=="helmet" else "leather" if headwear in ("cap","lamp") else "cloth"
        outer["top"].fabric(material,k,.06,style)
        for side in ("left","right","back"):
            f=outer[side]; h=7 if headwear in ("hood","helmet","fur") else 2
            for y in range(h+1):
                for x in range(8):
                    sz=.1 if x in (1,2,5) else -.12 if x in (0,7) else 0
                    f.p(x,y,shade(material,sz-(.13 if y==h else 0)))
            if headwear=="hood": f.col(0,2,7,shade(accent,-.22))
            if headwear=="helmet":
                f.row(2,0,7,shade(STEEL,.27));f.row(7,0,7,shade(STEEL,-.26));f.p(1,5,shade(accent,.24))
            if headwear in ("cap","lamp","straw"): f.row(2,0,7,shade(LEATHER,-.25))
            if headwear=="fur": f.row(3,0,7,shade(LIGHT,-.16))
        hat.row(0,0,7,shade(material,.16));hat.row(1,0,7,material)
        if headwear=="helmet":
            rim(hat,2,STEEL)
            # eyebrows and eyes remain open under a decorated brow plate.
            for x in (0,7):hat.col(x,3,7,shade(STEEL,-.15))
            for x in (1,6):hat.p(x,2,shade(accent,.2))
            if style in (0,5):hat.p(3,0,shade(accent,.4));hat.p(3,1,accent);hat.p(4,1,shade(accent,-.12))
            if style==3:hat.col(3,2,5,shade(STEEL,.13));hat.clear(4,3)
        elif headwear=="hood":
            for x in (0,7):hat.col(x,2,7,shade(cloth,-.20))
            hat.p(1,2,shade(accent,-.12));hat.p(6,2,shade(accent,-.12))
            hat.row(7,0,1,shade(cloth,.12));hat.row(7,6,7,shade(cloth,.12))
        elif headwear=="lamp":
            hat.row(2,0,7,shade(LEATHER,-.32))
            hat.box(2,0,5,2,shade(accent,-.35));hat.row(0,2,5,shade(accent,.30))
            hat.p(3,1,rgb("fff2b0"));hat.p(4,1,rgb("ffdb83"));hat.p(3,2,shade(accent,.22));hat.p(4,2,shade(accent,-.18))
        elif headwear=="straw":
            hat.row(2,0,7,shade(LEATHER,-.25));hat.row(1,0,7,shade(material,.22))
            for x in (1,4,6):hat.p(x,0,shade(material,-.17))
        elif headwear=="fur":
            for x in range(8):hat.p(x,2,shade(LIGHT,-.05 if x%2==0 else -.22))
            hat.col(0,3,6,shade(material,-.09));hat.col(7,3,6,shade(material,-.17))
        else:
            hat.row(2,0,7,shade(material,-.28));hat.p(1,1,shade(accent,.2));hat.p(6,1,shade(accent,.2))
    elif headwear in ("band","bandana","circlet","hairpin"):
        if headwear=="hairpin":
            hat.p(1,1,accent);hat.p(2,1,shade(accent,.33));hat.p(2,2,shade(accent,-.08))
        elif headwear=="circlet":
            hat.row(2,0,7,shade(accent,-.1));hat.p(1,1,shade(accent,.29));hat.p(3,1,shade(accent,.29));hat.p(4,0,shade(accent,.4));hat.p(6,1,shade(accent,.29));hat.p(4,2,shade(cloth,.15))
            for side in ("left","right","back"):outer[side].row(2,0,7,shade(accent,-.16))
        else:
            c=accent if headwear=="band" else shade(cloth,.15)
            hat.row(1,0,7,shade(c,.19));hat.row(2,0,7,shade(c,-.13))
            for side in ("left","right","back"):
                outer[side].row(1,0,7,shade(c,.10));outer[side].row(2,0,7,shade(c,-.15))
            if headwear=="bandana":outer["back"].box(3,3,4,5,shade(c,-.13))
    elif headwear in ("goggles","spectacles"):
        frame=shade(LEATHER,-.15) if headwear=="spectacles" else shade(accent,-.22)
        y=3
        for x in (0,3,4,7):hat.p(x,y,frame)
        hat.row(y,1,2,shade(frame,.26));hat.row(y,5,6,shade(frame,.26));hat.p(3,y+1,frame);hat.p(4,y+1,frame)
        if headwear=="goggles":
            for x in (0,3,4,7):hat.p(x,y+1,frame)
            hat.row(y+2,1,2,shade(frame,-.10));hat.row(y+2,5,6,shade(frame,-.10))
        for side in ("left","right"):outer[side].row(y,0,7,shade(frame,-.1))

# Distinct construction rather than just recolours. Each role has eight
# silhouettes with role-specific insignia, closures and protective gear.
GARMENTS={
 "guard":("plate","tabard","brigandine","plate","leather","mail","tabard","fur"),
 "noble":("embroidered","gown","doublet","cloak","embroidered","doublet","gown","fur"),
 "scholar":("robe","vest","robe","embroidered","vest","cloak","robe","doublet"),
 "smith":("apron","workcoat","apron","vest","workcoat","apron","brigandine","vest"),
 "sailor":("striped","coat","vest","cloak","doublet","striped","fur","coat"),
 "villager":("tunic","vest","gown","cloak","doublet","tunic","fur","vest"),
 "farmer":("overalls","tunic","apron","vest","gown","overalls","workcoat","tunic"),
 "merchant":("doublet","coat","embroidered","gown","vest","cloak","doublet","fur"),
 "healer":("robe","apron","embroidered","vest","cloak","gown","robe","workcoat"),
 "miner":("overalls","workcoat","brigandine","apron","vest","overalls","fur","workcoat"),
}

def body(base,layer,cloth,accent,pants,under,skin,hair,role,style,variant,hstyle):
    garment=GARMENTS[role][style]; f=base["front"]; o=layer["front"]; back=base["back"]; b=layer["back"]
    paint(base,cloth,"cloth",variant%4)
    # A true collar, neck opening, and shoulder seams.
    f.row(0,2,5,shade(under,.17));f.row(0,3,4,shade(skin,-.12));f.p(3,1,shade(skin,-.05));f.p(4,1,shade(skin,-.12))
    f.line(1,0,3,2,shade(cloth,-.37));f.line(6,0,4,2,shade(cloth,-.37))
    f.line(2,1,3,2,accent);f.line(5,1,4,2,shade(accent,-.17))
    # Collar and lapel in second layer, silhouette follows the texture.
    o.p(1,0,shade(accent,.20));o.p(6,0,accent);o.p(2,1,shade(accent,.08));o.p(5,1,shade(accent,-.15))
    # Different fabrics and working gear.
    if garment in ("plate","mail","brigandine"):
        metal=STEEL if garment!="brigandine" else shade(LEATHER,.18)
        if garment=="mail":
            for y in range(1,9):
                for x in range(8):
                    f.p(x,y,shade(STEEL,[.02,-.26,.14,-.10][(x+2*y)%4]))
        else:
            # Angular breastplate, side leather, rivets and sculpted highlights.
            for y in range(1,8):
                start=0 if y<5 else 1
                for x in range(start,8-start):
                    k=.25 if x in (1,2) and y in (2,3,4) else -.18 if x in (0,7) or y>=6 else .03
                    o.p(x,y,shade(metal,k))
            o.row(5,1,6,shade(metal,-.27));o.row(6,1,6,shade(metal,.13))
            for x in (1,6):o.p(x,2,shade(accent,.30));o.p(x,4,shade(accent,.1))
            if garment=="brigandine":
                for y in (2,4,6):
                    for x in (2,5):o.p(x,y,shade(STEEL,.18))
        for side in ("left","right"):
            s=layer[side];s.box(0,1,3,6,shade(metal,-.13));s.row(4,0,3,shade(metal,-.30));s.p(1,2,shade(accent,.15))
        crest(o,2,2,accent,style)
        f.row(8,0,7,shade(cloth,-.23));f.row(10,0,7,shade(accent,-.18))
    elif garment=="tabard":
        for y in range(1,12):
            o.row(y,2,5,shade(cloth,.09 if y<6 else -.03));o.p(1,y,shade(accent,.07));o.p(6,y,shade(accent,-.2))
        crest(o,2,3,shade(accent,.20),style);crest(b,2,4,accent,style)
    elif garment in ("apron","overalls"):
        leather=shade(LEATHER,.15 if style%3==0 else -.02) if role in ("smith","miner") else shade(cloth,-.11)
        # Asymmetric seam + straps with square buckles + practical pocket.
        for x in (1,6):
            o.col(x,1,6,shade(leather,.10));o.p(x,3,shade(accent,.22));o.p(x,4,shade(accent,-.20))
        for y in range(4,12):
            for x in range(1,7):
                o.p(x,y,shade(leather,[.07,.12,-.10,-.04,.02,-.17][x-1]-(.09 if y>=10 else 0)))
        o.stitching(1,5,11,shade(accent,-.17));o.stitching(6,5,11,shade(accent,-.31))
        pocket(o,2,7,4,shade(leather,.14),accent)
        if garment=="overalls":
            f.row(2,2,5,shade(under,.12));f.row(4,0,7,shade(cloth,-.26));o.row(5,2,5,shade(leather,.25))
        for x in (1,6):b.line(x,0,7-x,6,shade(leather,.06))
    elif garment in ("robe","cloak","embroidered","gown"):
        # Long layered tunic with contrasting fabric, lapels and decorative hem.
        for y in range(1,11):
            a=1 if y<4 else 2; z=6 if y<4 else 5
            o.p(a,y,shade(accent,.12 if y%3==0 else -.07));o.p(z,y,shade(accent,-.14 if y%3 else .12))
            if y>=4:
                f.p(3,y,shade(cloth,.12));f.p(4,y,shade(cloth,-.13))
        if garment=="cloak":
            for x in (0,6):
                o.box(x,0,x+1,7,shade(cloth,-.20 if x==6 else .08))
            o.row(0,0,7,shade(cloth,.14));o.row(1,1,6,shade(accent,.08))
            buckle(o,1,1,accent)
            b.box(0,0,7,10,shade(cloth,-.10))
            for x in (1,3,5,7):b.col(x,1,10,shade(cloth,.16 if x in (1,5) else -.21))
        elif garment=="gown":
            o.row(3,2,5,shade(under,-.12));o.row(4,1,6,accent)
            o.line(1,7,0,11,shade(accent,.04));o.line(6,7,7,11,shade(accent,-.16))
            for x in (2,5):o.p(x,9,shade(accent,.25));o.p(x,11,shade(accent,.10))
        else:
            crest(o,2,3,shade(accent,.19),style+(role=="healer"))
            for y in (3,5,7):o.p(3,y,shade(accent,.20));o.p(4,y,shade(accent,-.19))
        for x in range(8):
            if x%2==0:o.p(x,11,shade(accent,.22))
            else:o.p(x,11,shade(accent,-.17))
        for x in (0,7):b.col(x,1,11,shade(accent,-.12))
        if garment=="embroidered":crest(b,2,4,accent,style+1)
    elif garment in ("coat","doublet","vest","tunic","workcoat","leather","fur","striped"):
        vest=garment in ("vest","doublet","leather")
        if vest:
            for y in range(2,10):
                for x in (0,1,2,5,6,7):o.p(x,y,shade(cloth,.09 if x in (1,6) else -.15))
                f.row(y,3,4,shade(under,.13 if y%3==0 else -.08))
        if garment=="striped":
            for y in (2,5,8,11):f.row(y,0,7,shade(under,.10 if y<8 else -.07))
        if garment=="fur":
            for x in range(8):
                o.p(x,0,shade(LIGHT,.08 if x%2 else -.22));o.p(x,1,shade(LIGHT,-.08 if x%2==0 else -.27))
            o.col(0,2,7,shade(LIGHT,-.18));o.col(7,2,7,shade(LIGHT,-.23))
        if garment in ("coat","workcoat","fur"):
            o.col(2,1,7,shade(accent,.08));o.col(5,1,7,shade(accent,-.19))
            pocket(o,0,6,3,shade(cloth,.08),accent);pocket(o,5,5,3,shade(cloth,-.03),accent)
            for x in (0,7):b.col(x,1,11,shade(cloth,-.28))
        if garment=="doublet":
            for x in (1,6):o.stitching(x,2,9,shade(accent,.14))
        if garment in ("tunic","leather"):
            for y in (2,4,6):o.p(3,y,shade(accent,.16));o.p(4,y+1,shade(accent,-.10))
        else:
            for y in (3,5,7):o.p(3,y,shade(accent,.29));o.p(4,y,shade(accent,-.18))
        if role in ("merchant","sailor"):
            for y in range(1,8):o.p(min(7,y),y,shade(LEATHER,.19));o.p(min(7,y+1),y,shade(LEATHER,-.20))
            pocket(o,5,7,3,shade(LEATHER,.13),accent)
        if role=="healer":crest(o,1,3,shade(accent,.32),0);pocket(o,5,7,3,shade(under,.05),accent)
    # Belt passes continuously through all faces, embossed buckle + strap.
    for side in ("front","back","left","right"):
        f0=base[side];f1=layer[side]
        if garment in ("gown","robe","cloak"):
            band(f1,8,shade(accent,-.16))
        else:band(f1,8,shade(LEATHER,.06))
        if side=="front":buckle(f1,3,7,accent)
        if side=="back":f0.row(11,0,7,shade(cloth,-.20))
        if side in ("left","right"):
            f0.col(0,2,7,shade(cloth,-.27))
            if role in ("miner","smith","merchant","healer","sailor"):pocket(f1,1,8,3,shade(LEATHER,.09),accent)
    # Braids / hair fall behind shoulders for long hairstyles.
    if hstyle in (2,4,6,9) and garment not in ("plate","fur"):
        for x in (1,6):
            b.col(x,0,3+(style%3),shade(hair,-.06));b.col(x+(1 if x==1 else -1),1,3,shade(hair,.12))
    return garment

def arm(base,outer,cloth,accent,under,skin,role,style,garment,side):
    bare=role in ("smith","farmer","villager","sailor") and style in (0,2,5)
    paint(base,cloth,"cloth",side)
    for f in base.values():
        if f.h==12:
            end=5 if bare else 8
            for y in range(end+1,12):
                for x in range(4): f.p(x,y,shade(skin,.10 if x==1 else -.09 if x==3 else .01))
            f.row(end,0,3,shade(under,.15));f.row(end-1,0,3,shade(cloth,-.25))
            f.p(1,10,shade(skin,.09));f.p(2,11,shade(skin,-.13))
        elif f.h==4:f.fabric(cloth if f is base["top"] else skin,"cloth" if f is base["top"] else "skin")
    # Layered cuffs, pauldrons, gloves, sleeve embroidery.
    if garment in ("plate","mail","brigandine","tabard"):
        material=STEEL if garment in ("plate","mail") else shade(cloth,-.06)
        outer["top"].fabric(material,"metal" if garment in ("plate","mail") else "cloth",.10,side)
        for name,f in outer.items():
            if f.h!=12:continue
            for y in range(0,4):
                for x in range(4):f.p(x,y,shade(material,.20 if x==1 and y<2 else -.19 if y==3 or x==3 else .01))
            f.row(3,0,3,shade(accent,-.16));f.p(1,1,shade(accent,.24))
            f.box(0,7,3,9,shade(material,-.09));rim(f,7,material);f.p(1,9,shade(accent,.15))
            for y in (10,11):f.row(y,0,3,shade(LEATHER,-.09))
    else:
        for name,f in outer.items():
            if f.h!=12:continue
            if garment in ("robe","cloak","embroidered","gown","fur","coat"):
                c=shade(LIGHT,-.13) if garment=="fur" else accent
                f.row(0,0,3,shade(c,.19));f.row(1,0,3,shade(c,-.23));f.p(1,2,shade(c,.12))
            if garment=="striped":
                for y in (2,5):base[name].row(y,0,3,shade(under,.04))
            end=5 if bare else 8
            rim(f,end-1,accent if role in ("noble","merchant","healer","scholar") else shade(LEATHER,.17))
            f.p(1,end-1,shade(accent,.27))
            if role in ("smith","miner") or garment=="workcoat":
                f.box(0,7,3,9,shade(LEATHER,.04));f.row(7,0,3,shade(LEATHER,.28));f.p(1,8,shade(accent,.21))
                if style in (1,3,4,6):f.box(0,9,3,11,shade(LEATHER,-.08))
        if role in ("noble","merchant","healer","scholar"):
            crest(outer["front"],0,3,shade(accent,.17),style+side)
    # Visible asymmetry e.g. miner's working glove and merchant's clasp.
    if role in ("smith","miner") and side==1 and style%2==0:
        for f in outer.values():
            if f.h==12:f.box(0,9,3,11,shade(LEATHER,-.04));f.row(9,0,3,shade(LEATHER,.18))

def leg(base,outer,pants,cloth,accent,role,style,garment,side):
    paint(base,pants,"cloth",side)
    long=garment in ("robe","gown","cloak","tabard","fur")
    for name,f in base.items():
        if f.h!=12:
            if name=="bottom":f.fabric(BOOT,"leather",-.20)
            continue
        boot=shade(BOOT,.13 if role in ("noble","merchant") else 0)
        for y in range(7,12):
            for x in range(4):
                f.p(x,y,shade(boot,.14 if x==1 and y<10 else -.16 if x==3 or y==11 else .03))
        f.row(7,0,3,shade(boot,.25));f.row(11,0,3,shade(boot,-.32));f.p(1,9,shade(boot,.19))
        # Boot leather on overlay makes an actual separate raised cuff and sole.
        q=outer[name];band(q,7,shade(LEATHER,.03));q.row(11,0,3,shade(BOOT,-.09));q.p(1,8,shade(accent,.06))
        if style in (1,4,6):q.p(1,9,shade(accent,-.15));q.p(2,10,shade(accent,-.27))
        if long:
            end=6 if garment!="gown" else 8
            for y in range(end+1):
                for x in range(4):
                    q.p(x,y,shade(cloth,.08 if x==1 else -.14 if x==3 else .01))
            q.row(end,0,3,shade(accent,.08));q.p(side,end-1,shade(accent,.24))
        elif role in ("guard","miner","smith") and style in (0,2,3,5,6):
            c=STEEL if role=="guard" else shade(LEATHER,.16)
            q.box(0,4,3,6,shade(c,-.08));rim(q,4,c);q.p(1,5,shade(c,.25))
        else:
            f.col(0,1,6,shade(pants,-.25));f.p(1,5,shade(pants,.21));f.p(2,6,shade(pants,-.18))
    if role=="farmer" and style in (0,2,5):pocket(outer["front"],0,2,3,shade(cloth,.05),accent)

def skin(role,variant):
    if role not in ROLES or not 0<=variant<VARIANTS:raise ValueError((role,variant))
    n=ROLES.index(role); style=variant//4; edition=variant%4
    rng=random.Random("Axoria-story-v3-%s-%d"%(role,variant))
    palette=PALETTES[role][(edition+style*3)%4]
    cloth,accent,pants,under=map(rgb,palette.split())
    cloth=shade(cloth,[-.06,.035,.02,-.03][style%4])
    skin_tone=SKINS[(edition*3+style*7+n*2)%len(SKINS)]
    hair=HAIRS[(edition*7+style*5+n*3)%len(HAIRS)]
    eye=EYES[(edition*5+style+n)%len(EYES)]
    hstyle=(style*3+edition*7+n)%10
    beard=0 if hstyle in (2,4,6,9) or (edition+style+n)%3 else 1+(edition+n+style)%3
    features=("none","freckles","scar","elder","none","freckles","none","none")[(style+edition*2+n)%8]
    if features=="elder":hair=mix(hair,rgb("b5b3ab"),.72)
    im=Image.new("RGBA",(64,64),(0,0,0,0))
    head=uv(im,0,0,8,8,8); hat=uv(im,32,0,8,8,8)
    hair_head(head,hat,skin_tone,hair,eye,hstyle,beard,features,role,cloth,accent,style)
    garment=body(uv(im,16,16,8,12,4),uv(im,16,32,8,12,4),cloth,accent,pants,under,skin_tone,hair,role,style,variant,hstyle)
    arm(uv(im,40,16,4,12,4),uv(im,40,32,4,12,4),cloth,accent,under,skin_tone,role,style,garment,0)
    arm(uv(im,32,48,4,12,4),uv(im,48,48,4,12,4),cloth,accent,under,skin_tone,role,style,garment,1)
    leg(uv(im,0,16,4,12,4),uv(im,0,32,4,12,4),pants,cloth,accent,role,style,garment,0)
    leg(uv(im,16,48,4,12,4),uv(im,0,48,4,12,4),pants,cloth,accent,role,style,garment,1)
    # All required base UV pixels must be opaque; no filling unused skin areas.
    for net in (head,uv(im,16,16,8,12,4),uv(im,40,16,4,12,4),uv(im,32,48,4,12,4),uv(im,0,16,4,12,4),uv(im,16,48,4,12,4)):
        for f in net.values():
            assert all(im.getpixel((f.x+x,f.y+y))[3]==255 for y in range(f.h) for x in range(f.w)),(role,variant,f.x,f.y)
    result=BytesIO();im.save(result,format="PNG",optimize=True);return result.getvalue()

def gendered_skin(role,presentation,variant):
    """Native 64x64 skin. Female designs use the actual slim-arm UV net;
    male designs use the classic wide-arm net. Both have varied hair, ages,
    colours, and practical medieval outfits in every profession."""
    if role not in ROLES or presentation not in ("female","male") or not 0<=variant<GENDERED_VARIANTS:
        raise ValueError((role,presentation,variant))
    n=ROLES.index(role); style=variant//8; edition=variant%8
    rng=random.Random(f"Axoria-story-v4:{role}:{presentation}:{variant}")
    cloth,accent,pants,under=map(rgb,PALETTES[role][(edition+style*3)%4].split())
    # Eight colour editions per outfit, not just changes to the face.
    if edition>=4:
        cloth=mix(cloth,rgb(("273a59","803e5d","4a7660","a27446")[style%4]),.48)
        accent=mix(accent,rgb(("f3e5b4","a9d8e6","e6a99b","c5c6e8")[edition%4]),.52)
        pants=shade(pants,-.16 if style%2 else .12)
    cloth=shade(cloth,[-.06,.035,.02,-.03][style%4])
    skin_tone=SKINS[rng.randrange(len(SKINS))]
    hair=HAIRS[rng.randrange(len(HAIRS))]
    eye=EYES[rng.randrange(len(EYES))]
    if presentation=="female":
        # Most characters have long, bobbed, braided or tied hair; some have
        # short practical cuts, and some wear helmets or hoods.
        hstyle=(2,4,6,9,2,4,6,7)[(edition+style+n)%8]
        beard=0
        # Avoid skin-coloured hair, which makes the distinct hair silhouette
        # disappear in bright shaders. Retain the full variety of skin tones.
        if sum(abs(a-b) for a,b in zip(skin_tone,hair))<115:
            hair=rgb("34232e") if sum(skin_tone)>360 else rgb("d9b670")
        features=("none","freckles","none","scar","none","freckles","elder","none")[(edition+style*3+n)%8]
    else:
        hstyle=(0,1,3,5,7,8,2,9)[(edition+style*3+n)%8]
        beard=(0,0,1,2,0,3,0,1)[(edition+style+n)%8]
        features=("none","scar","freckles","none","elder","none","scar","none")[(edition+style+n)%8]
    if features=="elder":hair=mix(hair,rgb("b5b3ab"),.72)
    im=Image.new("RGBA",(64,64),(0,0,0,0))
    head=uv(im,0,0,8,8,8); hat=uv(im,32,0,8,8,8)
    hair_head(head,hat,skin_tone,hair,eye,hstyle,beard,features,role,cloth,accent,style,presentation,edition)
    torso=uv(im,16,16,8,12,4); jacket=uv(im,16,32,8,12,4)
    garment=body(torso,jacket,cloth,accent,pants,under,skin_tone,hair,role,style,variant,hstyle)
    if presentation=="female" and hstyle in (2,4,6,9):
        # Actual second-layer strands, side braids or ponytails with variable
        # lengths, extending from the head onto the front/back of the costume.
        front=jacket["front"]; back=jacket["back"]
        length=3+(variant%5)
        # Keep characteristic side locks/braids on the front, even on guards.
        # The outer jacket layer makes them a raised, rather than flat,
        # silhouette. One- and two-sided designs are deliberately different.
        sides=(0,7) if hstyle in (2,4) else (0,) if hstyle==6 else (7,)
        for x in sides:
            inner=1 if x==0 else 6
            for y in range(length):
                front.p(x,y,shade(hair,.16 if y%3==0 else -.10))
                if y<length-2:front.p(inner,y,shade(hair,-.08 if y%3==0 else .09))
            front.p(x,length-1,shade(accent,.24))
            if length>4:front.p(x,length,shade(hair,-.13))
        if hstyle in (4,9):
            for y in range(length+1):
                x=(3 if hstyle==9 else 5)+(y%3==1)
                back.p(x,y,shade(hair,.15 if y%3==1 else -.10));back.p(x-1,y,shade(hair,-.11))
            back.row(length,2 if hstyle==9 else 4,3 if hstyle==9 else 5,shade(accent,.16))
    width=3 if presentation=="female" else 4
    right=uv(im,40,16,width,12,4);left=uv(im,32,48,width,12,4)
    arm(right,uv(im,40,32,width,12,4),cloth,accent,under,skin_tone,role,style,garment,0)
    arm(left,uv(im,48,48,width,12,4),cloth,accent,under,skin_tone,role,style,garment,1)
    rleg=uv(im,0,16,4,12,4);lleg=uv(im,16,48,4,12,4)
    leg(rleg,uv(im,0,32,4,12,4),pants,cloth,accent,role,style,garment,0)
    leg(lleg,uv(im,0,48,4,12,4),pants,cloth,accent,role,style,garment,1)
    for net in (head,torso,right,left,rleg,lleg):
        for f in net.values():
            assert all(im.getpixel((f.x+x,f.y+y))[3]==255 for y in range(f.h) for x in range(f.w)),(role,presentation,variant,f.x,f.y)
    result=BytesIO();im.save(result,format="PNG",optimize=True);return result.getvalue()

def add_story_skins(files):
    for role in ROLES:
        for variant in range(VARIANTS):
            files[f"assets/axoria/textures/entity/player/wide/story_{role}_{variant}.png"]=skin(role,variant)
        for presentation,model in (("female","slim"),("male","wide")):
            for variant in range(GENDERED_VARIANTS):
                files[f"assets/axoria/textures/entity/player/{model}/story_{presentation}_{role}_{variant}.png"]=gendered_skin(role,presentation,variant)

if __name__=="__main__":
    files={};add_story_skins(files)
    assert len(files)==len(ROLES)*(VARIANTS+2*GENDERED_VARIANTS)
    assert len(set(files.values()))==len(files),"Duplicated skins"
    for name,data in files.items():
        with Image.open(BytesIO(data)) as im:
            assert im.size==(64,64) and im.mode=="RGBA"
            im.verify()
    print(f"{len(files)} distinct original 64x64 skins ({len(ROLES)*2*GENDERED_VARIANTS} gendered), complete base UVs, slim/wide models and detailed outer layers")
