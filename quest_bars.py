"""Axoria quest/event bar bitmap font, original seasonal designs."""
from PIL import Image,ImageDraw
from io import BytesIO
import json
from dungeon_party import PIXELS
from vitals_hud import _ink
W=182
# edge, empty, light, body, shadow: dungeon, story, guardian, advent, event, complete
THEMES=[("#59402d","#211923","#ffe1a0","#e6a244","#a96932"),
("#563879","#20152e","#ecb6ff","#aa55e9","#6a2aab"),
("#16627c","#102633","#b6fbff","#36b6d2","#1d6e8d"),
("#a53c45","#231b27","#fff3d4","#bc3546","#7e232e"),
("#673e75","#23182e","#f4c2ff","#bd65dd","#773d9a"),
("#316b51","#142b25","#c6ffca","#54c789","#287953")]
TEXTURES="assets/axoria/textures/font/quest_bar/"
ALPHABET="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/|-!?:.+,()ÄÖÜß…"
def png(im):
 b=BytesIO();im.save(b,format="PNG");return b.getvalue()
def panel(i,n):
 edge,empty,light,body,dark=THEMES[i]
 im=Image.new("RGBA",(W,9));d=ImageDraw.Draw(im)
 d.rounded_rectangle((0,0,W-1,8),radius=2,fill="#0b0917")
 d.rectangle((2,1,W-3,7),fill=empty)
 d.line((2,1,W-3,1),fill=edge)
 if n:
  x=min(W-3,2+round((W-5)*n/90));d.rectangle((2,2,x,6),fill=body);d.line((2,2,x,2),fill=light);d.line((2,6,x,6),fill=dark)
  if i==3:
   # Festive alternating snow-white ribbon stripes on a cranberry bar.
   for xx in range(7,x-1,13):
    d.line((xx,3,min(xx+3,x),6),fill="#f3d9b8",width=1)
 for xx in (0,W-4):
  d.rectangle((xx+1,2,xx+2,6),fill=light)
 return im
def header(i):
 edge,empty,light,body,dark=THEMES[i]
 im=Image.new("RGBA",(W,9));d=ImageDraw.Draw(im)
 d.rounded_rectangle((0,0,W-1,8),radius=2,fill="#100d1de8")
 d.line((3,0,W-4,0),fill=edge)
 for side in (4,W-5):
  if i==3: # pixel snowflake/small red-green holiday ornament
   d.line((side-2,4,side+2,4),fill="#fff6e6")
   d.line((side,2,side,6),fill="#fff6e6")
   d.point((side-1,3),fill="#76df9b");d.point((side+1,5),fill="#76df9b")
  else:d.polygon([(side,1),(side+2,4),(side,7),(side-2,4)],fill=light)
 return im
def add_quest_bars(files):
 providers=[{"type":"space","advances":{chr(0xf400+n):n for n in range(-256,257)}}]
 def bitmap(name,code,icons,top,columns=None):
  w,h=icons[0].size;columns=columns or len(icons);assert len(icons)%columns==0
  atlas=Image.new("RGBA",(w*columns,h*(len(icons)//columns)));chars=[]
  for i,im in enumerate(icons):
   assert im.size==(w,h) and im.getbbox()[2]==w,(name,i,im.getbbox())
   atlas.paste(im,((i%columns)*w,(i//columns)*h))
   if i%columns==0:chars.append("")
   chars[-1]+=chr(code+i)
  files[TEXTURES+name+".png"]=png(atlas)
  providers.append({"type":"bitmap","file":"axoria:font/quest_bar/"+name+".png","height":h,"ascent":7-top,"chars":chars})
 for i in range(len(THEMES)):
  bitmap("bar"+str(i),0xe900+96*i,[panel(i,n) for n in range(91)],8,13)
  bitmap("header"+str(i),0xec00+i,[header(i)],-1)
 patterns=PIXELS[:36]+[(1,1,2,4,4),(2,2,2,2,2),(0,0,7,0,0),(2,2,2,0,2),(6,1,2,0,2),(0,2,0,2,0),(0,0,0,0,2),(0,2,7,2,0),(0,0,0,2,4),(1,2,2,2,1),(4,2,2,2,4),PIXELS[0],PIXELS[14],PIXELS[20],PIXELS[1],(0,0,0,0,7)]
 assert len(patterns)==len(ALPHABET),(len(patterns),len(ALPHABET))
 letters=[_ink(p,3,"#fff4dd") for p in patterns]
 for im in letters:
  if im.getbbox()[2]<im.width:im.putpixel((im.width-1,im.height-1),(0,0,0,1))
 bitmap("text",0xec20,letters,1)
 files["assets/axoria/font/quest_bars.json"]=json.dumps({"providers":providers},separators=(",",":")).encode()
 print("Verified 6 quest/event themes and 91 levels per theme")
