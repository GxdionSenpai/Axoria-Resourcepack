"""Original 64x64 Minecraft role skins for Axoria's story residents. No external skin downloads."""
from PIL import Image, ImageDraw
from io import BytesIO
import random

PALETTES={
 'guard':[(55,65,84),(66,81,62),(93,55,67)],
 'noble':[(103,42,96),(32,64,108),(109,54,39)],
 'scholar':[(54,82,94),(95,63,122),(62,104,75)],
 'smith':[(94,61,44),(72,74,78),(106,80,54)],
 'sailor':[(39,88,111),(102,79,59),(46,99,94)],
 'villager':[(103,80,57),(77,92,55),(93,62,81)]}

def _shift(c,d):return tuple(max(0,min(255,x+d)) for x in c)+(255,)
def skin(role,variant):
 rng=random.Random(role+str(variant));im=Image.new('RGBA',(64,64),(0,0,0,0));d=ImageDraw.Draw(im)
 cloth=PALETTES[role][variant];skin_color=[(221,173,127),(183,126,87),(135,88,64)][variant];hair=[(65,40,33),(104,72,45),(38,33,38)][variant];boots=(46,40,44);metal=(132,141,151);gold=(214,170,70)
 def tex(x,y,w,h,col):
  for yy in range(y,y+h):
   for xx in range(x,x+w):im.putpixel((xx,yy),_shift(col,rng.choice([-8,-4,0,0,3,7])))
 # cuboid UV net; x,y are side strip top-left origin minus depth
 def cuboid(x,y,w,h,depth,col):
  tex(x+depth,y,w,depth,col);tex(x+depth+w,y,w,depth,_shift(col,-12)[:3]);
  for off,ww,shade in [(0,depth,-8),(depth,w,0),(depth+w,depth,-12),(2*depth+w,w,-5)]:tex(x+off,y+depth,ww,h,_shift(col,shade)[:3])
 # base layers standard wide model
 cuboid(0,0,8,8,8,skin_color)
 for x in (0,8,16,24):
  d.rectangle((x,8,x+7,9),fill=_shift(hair,0))
  if x!=8:d.rectangle((x,10,x+7,14),fill=_shift(hair,-6))
 d.rectangle((8,0,15,7),fill=_shift(hair,0));d.rectangle((8,10,8,12),fill=_shift(hair,-7));d.rectangle((15,10,15,12),fill=_shift(hair,-7));d.point((10,12),fill=(34,29,25,255));d.point((13,12),fill=(34,29,25,255));d.point((11,14),fill=_shift(skin_color,-30));d.point((12,14),fill=_shift(skin_color,-30))
 if role=='guard':
  d.rectangle((8,8,15,10),fill=_shift(metal,-20));d.rectangle((8,0,15,7),fill=_shift(metal,-8));d.line((8,8,15,8),fill=_shift(gold,-25))
 elif role=='noble':
  d.line((8,10,15,10),fill=_shift(gold,0),width=1);d.point((11,9),fill=_shift(gold,25));d.point((13,9),fill=_shift(gold,25))
 elif role=='scholar':
  d.rectangle((8,8,15,9),fill=_shift(cloth,16));d.rectangle((8,0,15,7),fill=_shift(cloth,-8))
 cuboid(16,16,8,12,4,cloth)
 for y in range(20,32):
  # front tunic trim and belt
  d.point((20,y),fill=_shift(cloth,-25));d.point((27,y),fill=_shift(cloth,-25))
 d.line((20,27,27,27),fill=_shift(boots,8));d.rectangle((23,26,24,28),fill=_shift(gold,0))
 if role in ('guard','noble','scholar'):
  d.line((20,20,23,23),fill=_shift(gold if role!='guard' else metal,4),width=1);d.line((27,20,24,23),fill=_shift(gold if role!='guard' else metal,4),width=1);d.line((23,23,23,26),fill=_shift(gold,0))
 if role=='smith':d.rectangle((21,23,26,31),fill=_shift((87,60,45),4));d.line((21,23,21,30),fill=_shift((118,84,53),0))
 if role=='sailor':
  for y in (22,25):d.line((21,y,26,y),fill=_shift(cloth,42))
 for x,y in [(40,16),(32,48)]:
  cuboid(x,y,4,12,4,cloth)
  for off in (0,4,8,12):
   tex(x+off,y+13,4,3,skin_color);d.line((x+off,y+12,x+off+3,y+12),fill=_shift(gold if role=='noble' else cloth,20))
 for x,y in [(0,16),(16,48)]:
  cuboid(x,y,4,12,4,_shift(cloth,-25)[:3]);
  for off in (0,4,8,12):tex(x+off,y+12,4,4,boots)
 # Overlay shoulders / shoulder cape for royal and guard uniforms.
 if role in ('noble','guard','scholar'):
  accent=gold if role=='noble' else metal if role=='guard' else _shift(cloth,35)[:3]
  for x,y in ((40,32),(48,48)):
   for off in (0,4,8,12):tex(x+off,y+4,4,3,accent)
   tex(x+4,y,4,4,accent)
  if role=='noble':tex(32,36,8,10,_shift(cloth,20)[:3]);d.line((32,45,39,45),fill=_shift(gold,0))
 result=BytesIO();im.save(result,format='PNG',optimize=True);return result.getvalue()

def add_story_skins(files):
 for role in PALETTES:
  for variant in range(3):files[f'assets/axoria/textures/entity/player/wide/story_{role}_{variant}.png']=skin(role,variant)

if __name__=='__main__':
 files={};add_story_skins(files);assert len(files)==18
 for name,data in files.items():
  im=Image.open(BytesIO(data));assert im.size==(64,64) and im.mode=='RGBA';im.verify()
 print('18 validated original role skin textures')
