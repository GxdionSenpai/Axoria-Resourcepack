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
def legacy_skin(role,variant):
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

# Different silhouettes, skin tones, hairstyles, outfits and occupational accessories.
NEW_ROLES={
 'farmer':[(101,112,54),(133,91,47),(71,109,91)],
 'merchant':[(134,69,55),(55,78,123),(120,83,142)],
 'healer':[(70,117,105),(120,118,155),(158,121,73)],
 'miner':[(70,84,102),(115,77,50),(88,105,66)]}
ROLES=list(PALETTES)+list(NEW_ROLES)
TONES=[(241,197,158),(213,158,111),(183,126,87),(142,92,67),(101,65,50),(229,183,148),(173,110,79)]
HAIR=[(49,33,27),(107,68,35),(188,141,72),(40,37,43),(129,59,39),(179,174,166),(72,45,65)]
EYES=[(51,43,38),(46,86,92),(66,101,58),(108,73,43)]
def skin(role,variant):
 if role in PALETTES and variant<3:return legacy_skin(role,variant)
 rng=random.Random(f"axoria-v2-{role}-{variant}")
 im=Image.new("RGBA",(64,64));d=ImageDraw.Draw(im)
 palettes=PALETTES.get(role,NEW_ROLES.get(role))
 cloth=tuple(max(28,min(190,x+rng.randint(-22,25))) for x in palettes[variant%3])
 skin_color=TONES[(variant+ROLES.index(role)*2)%len(TONES)]
 hair=HAIR[(variant*3+ROLES.index(role))%len(HAIR)]
 eye=EYES[(variant+ROLES.index(role))%len(EYES)]
 trim=(219,184,100) if role in ("noble","merchant") else (151,171,184) if role in ("guard","miner") else (210,201,170) if role in ("healer","scholar","sailor") else (91,57,38)
 leather=(87,57,42);boots=(53,43,39);hair_style=variant%6
 def rect(x,y,x2,y2,c):d.rectangle((x,y,x2,y2),fill=_shift(c,0))
 def pix(x,y,c):d.point((x,y),fill=_shift(c,0))
 def line(x,y,x2,y2,c):d.line((x,y,x2,y2),fill=_shift(c,0))
 def tex(x,y,w,h,c):
  for yy in range(y,y+h):
   for xx in range(x,x+w):pix(xx,yy,_shift(c,rng.choice([-8,-4,0,0,3,7]))[:3])
 def cuboid(x,y,w,h,dep,c):
  tex(x+dep,y,w,dep,c);tex(x+dep+w,y,w,dep,_shift(c,-12)[:3])
  for off,ww,shade in [(0,dep,-8),(dep,w,0),(dep+w,dep,-12),(2*dep+w,w,-5)]:tex(x+off,y+dep,ww,h,_shift(c,shade)[:3])
 cuboid(0,0,8,8,8,skin_color)
 tex(8,0,8,8,hair)
 for x in (0,8,16,24):
  end=9+(hair_style in (1,3))
  rect(x,8,x+7,end,hair)
  if x!=8:rect(x,end+1,x+7,15 if hair_style in (2,4,5) else 12,hair)
 if hair_style==1:rect(8,10,10,11,hair)
 if hair_style==2:rect(8,10,8,14,hair);rect(15,10,15,14,hair)
 if hair_style==3:rect(13,10,15,11,hair)
 if hair_style==4:rect(8,10,9,13,hair);rect(14,10,15,12,hair)
 if hair_style==5:rect(8,10,8,13,hair);rect(15,10,15,13,hair)
 pix(10,12,eye);pix(13,12,eye);pix(11,14,_shift(skin_color,-30)[:3]);pix(12,14,_shift(skin_color,-30)[:3])
 if variant%4==0:rect(9,14,14,15,hair);pix(8,13,hair);pix(15,13,hair)
 if variant%5==1:pix(9,13,_shift(skin_color,-24)[:3]);pix(14,13,_shift(skin_color,-24)[:3])
 # Hat, hood, headband, spectacles or helmet is on the outer layer.
 if role=="guard":
  tex(40,0,8,8,trim);rect(40,8,47,10,_shift(trim,-20)[:3]);rect(32,8,39,14,trim);rect(48,8,55,14,trim);rect(56,8,63,14,trim)
  line(40,8,47,8,(205,167,76));pix(43,9,(205,167,76))
 elif role=="farmer":
  straw=(183,147,72);tex(40,0,8,8,straw)
  for x in (32,40,48,56):rect(x,8,x+7,9,straw);line(x,10,x+7,10,leather)
 elif role in ("scholar","healer") and variant%2==0:
  tex(40,0,8,8,cloth)
  for x in (32,40,48,56):rect(x,8,x+7,9,cloth)
  rect(40,10,40,15,cloth);rect(47,10,47,15,cloth)
 elif role=="miner":
  tex(40,0,8,8,leather);rect(40,8,47,9,leather);rect(42,9,45,10,(238,192,95))
 elif role=="noble":line(40,10,47,10,trim);pix(43,9,trim);pix(44,8,trim)
 elif role=="sailor" or variant%3==0:
  for x in (32,40,48,56):line(x,10,x+7,10,trim)
 elif variant%3==1:
  line(41,12,46,12,leather);pix(41,13,leather);pix(46,13,leather)
 cuboid(16,16,8,12,4,cloth)
 for y in range(20,32):
  pix(20,y,_shift(cloth,-24)[:3]);pix(27,y,_shift(cloth,-24)[:3])
 line(20,27,27,27,leather);rect(23,26,24,28,trim)
 if role in ("smith","farmer","miner"):
  apron=_shift(leather,12+variant%3*12)[:3];rect(21,23,26,31,apron);line(21,20,21,24,leather);line(26,20,26,24,leather);rect(22,28,25,29,_shift(apron,20)[:3])
 elif role in ("merchant","sailor"):
  line(20,20,27,27,trim);rect(25,27,27,30,leather)
  if role=="sailor":line(21,24,25,24,trim)
 elif role in ("guard","noble","scholar","healer"):
  line(20,20,23,23,trim);line(27,20,24,23,trim);line(23,23,23,26,trim);pix(24,25,trim)
 else:
  if variant%2:line(21,21,26,21,trim);line(21,25,26,25,trim)
  else:line(20,20,24,24,trim);line(27,20,24,24,trim)
 for x,y in [(40,16),(32,48)]:
  cuboid(x,y,4,12,4,cloth)
  for off in (0,4,8,12):
   tex(x+off,y+13,4,3,skin_color);line(x+off,y+12,x+off+3,y+12,trim)
  if role in ("guard","miner","smith"):rect(x+4,y+12,x+7,y+14,leather if role!="guard" else trim)
 for x,y in [(0,16),(16,48)]:
  cuboid(x,y,4,12,4,_shift(cloth,-35)[:3])
  for off in (0,4,8,12):tex(x+off,y+12,4,4,boots)
 if role in ("guard","noble","healer","scholar") or variant%4==2:
  for x,y in ((40,32),(48,48)):
   tex(x+4,y,4,4,trim)
   for off in (0,4,8,12):tex(x+off,y+4,4,2,trim)
  if role in ("noble","scholar","healer"):tex(32,36,8,10,_shift(cloth,17)[:3]);line(32,45,39,45,trim)
 result=BytesIO();im.save(result,format="PNG",optimize=True);return result.getvalue()

def add_story_skins(files):
 for role in ROLES:
  for variant in range(12):files[f'assets/axoria/textures/entity/player/wide/story_{role}_{variant}.png']=skin(role,variant)

if __name__=="__main__":
 files={};add_story_skins(files);assert len(files)==120;assert len(set(files.values()))==120
 for role in PALETTES:
  for i in range(3):assert files[f"assets/axoria/textures/entity/player/wide/story_{role}_{i}.png"]==legacy_skin(role,i)
 for name,data in files.items():
  im=Image.open(BytesIO(data));assert im.size==(64,64) and im.mode=="RGBA";im.verify()
 print("120 unique original role skin textures; 18 legacy textures preserved")
