"""Generate original, deterministic location music; attach to the published pack.
No external recordings, samples, or licensed compositions are used.
"""
import hashlib
import io
import json
import math
from pathlib import Path
import subprocess
import tempfile
import zipfile
import numpy as np

RATE=22050
# (scale, bpm, lead instrument colour, chord progression)
THEMES={
    'royal':([0,2,4,5,7,9,11],82,'harp',[0,4,5,3]),
    'pastoral':([0,2,4,5,7,9,11],76,'flute',[0,3,5,4]),
    'desert':([0,1,4,5,7,8,11],70,'oud',[0,3,1,4]),
    'forest':([0,2,3,5,7,9,10],68,'flute',[0,5,3,4]),
    'swamp':([0,2,3,5,7,8,10],59,'bell',[0,5,1,6]),
    'cavern':([0,2,3,5,7,8,10],56,'bell',[0,3,5,4]),
    'fire':([0,1,3,5,7,8,10],83,'oud',[0,1,5,4]),
    'coast':([0,2,4,5,7,9,11],65,'harp',[0,5,3,4]),
    'ancient':([0,2,3,5,7,9,10],75,'oud',[0,3,6,4]),
    'jungle':([0,2,4,7,9,12,14],93,'harp',[0,2,1,3]),
    'mushroom':([0,2,4,6,7,9,11],68,'bell',[0,3,5,1]),
    'winter':([0,2,3,5,7,8,10],57,'bell',[0,5,3,4]),
    'mystic':([0,2,3,6,7,8,11],61,'bell',[0,3,5,4]),
    'hills':([0,2,4,5,7,9,11],67,'flute',[0,4,3,5]),
    'savanna':([0,2,4,7,9,12,14],79,'oud',[0,2,3,1]),
    'taiga':([0,2,3,5,7,9,10],62,'harp',[0,3,5,4]),
    'end':([0,2,3,6,7,9,10],54,'bell',[0,3,5,6]),
    'battle':([0,2,3,5,7,8,10],108,'oud',[0,5,6,4]),
}
def compose(track,theme):
    seed=int.from_bytes(hashlib.sha256(track.encode()).digest()[:8],'big')
    rng=np.random.default_rng(seed)
    scale,bpm,lead,prog=THEMES[theme]
    bpm+=int(rng.integers(-4,5))
    beat=60/bpm
    length=beat*40 # ten bars: two varied phrases + turnaround
    n=round(length*RATE)
    stereo=np.zeros((n,2),dtype=np.float32)
    tonic=int(rng.choice([43,45,46,48,50,53]))
    def degree(k):return tonic+scale[k%7]+12*(k//7)
    def note(midi,start,duration,amp,voice,pan):
        at=round(start*RATE); count=min(round(duration*RATE),n-at)
        if count<=0:return
        t=np.arange(count,dtype=np.float32)/RATE
        freq=440*2**((midi-69)/12); ph=2*np.pi*freq*t
        if voice=='pad':
            attack=.65;release=.9
            wave=(np.sin(ph+.07*np.sin(2*np.pi*.26*t))+.23*np.sin(2*ph+.2)+.18*np.sin(ph*1.0019))*.52
            env=np.minimum(t/attack,1)*np.minimum((count/RATE-t)/release,1)
        elif voice=='flute':
            wave=(np.sin(ph+.16*np.sin(2*np.pi*4.8*t))+.21*np.sin(2*ph))*.75
            env=np.minimum(t/.12,1)*np.minimum((count/RATE-t)/.3,1)*np.exp(-.4*t)
        else:
            ratios=(1,2.01,3.98) if voice=='bell' else (1,2,3)
            wave=sum(a*np.sin(ph*r)*np.exp(-d*t) for a,r,d in zip([.7,.22,.11],ratios,[.8,2.0,4.0]))
            env=np.minimum(t/.012,1)*np.minimum((count/RATE-t)/.24,1)
            if voice=='oud':env*=np.exp(-1.7*t)
        v=wave*env*amp
        stereo[at:at+count,0]+=v*math.sqrt((1-pan)/2)
        stereo[at:at+count,1]+=v*math.sqrt((1+pan)/2)
    variation=int(rng.integers(0,3))
    progression=list(prog)+list(prog);progression[5]=int(rng.choice([1,3,5]));progression.extend([4,0])
    motif=rng.choice([0,1,2,3,4,5,6],size=5,replace=False).tolist()
    for bar,root in enumerate(progression):
        start=bar*4*beat
        chord=[degree(root+i) for i in [0,2,4]]
        note(chord[0]-12,start,4.5*beat,.075,'pad',-.15)
        for i,k in enumerate(chord):
            note(k+12,start,4.35*beat,.041,'pad',(-.5,0,.5)[i])
        order=[0,2,1,2] if variation==0 else [0,1,2,1] if variation==1 else [2,0,1,2]
        for j,index in enumerate(order):
            note(chord[index]+12+(12 if j==3 and bar%2==0 else 0),start+j*beat,beat*1.45,.055,lead,(-.35 if j%2==0 else .35))
        if bar%2==0 or theme=='battle':
            for j,offset in enumerate([.5,1.5,2.75]):
                k=degree(root+motif[(bar+j)%5])+12
                note(k,start+offset*beat,1.2*beat,.048,lead,.12)
        if theme=='battle':
            for j in [0,2]:note(chord[0]-12,start+j*beat,beat*.8,.06,'oud',0)
    # A quiet, stereo echo and smooth boundaries. No abrupt cut or loud peaks.
    for delay,gain in [(int(RATE*.22),.15),(int(RATE*.43),.075)]:
        stereo[delay:]+=stereo[:-delay,::-1]*gain
    fade=min(RATE//2,n//2)
    stereo[:fade]*=np.linspace(0,1,fade,dtype=np.float32)[:,None]
    stereo[-fade:]*=np.linspace(1,0,fade,dtype=np.float32)[:,None]
    peak=float(np.max(np.abs(stereo)))
    assert peak>0.015 and np.isfinite(peak)
    stereo*=.72/max(peak,.72)
    raw=np.clip(stereo*32767,-32768,32767).astype('<i2').tobytes()
    ogg=subprocess.run(['ffmpeg','-nostdin','-v','error','-f','s16le','-ar',str(RATE),'-ac','2','-i','pipe:0','-c:a','libvorbis','-q:a','0','-f','ogg','pipe:1'],input=raw,stdout=subprocess.PIPE,check=True).stdout
    assert ogg.startswith(b'OggS') and len(ogg)>10000
    # Match the decoded playback length, just as existing story voice manifest.
    decoded=subprocess.run(['ffmpeg','-nostdin','-v','error','-i','pipe:0','-f','s16le','-ac','1','-ar','16000','pipe:1'],input=ogg,stdout=subprocess.PIPE,check=True).stdout
    millis=(len(decoded)*1000+31999)//32000
    assert 18000<millis<65000,(track,millis)
    return ogg,millis

def main():
    catalog=json.loads(Path('story_ambience_catalog.json').read_text())
    tracks={**{'place_'+k:v for k,v in catalog['places'].items()},**{'biome_'+k:v for k,v in catalog['biomes'].items()},**catalog['special']}
    pack=Path('axoria-resourcepack.zip'); manifest=Path('pack-info.properties')
    target=pack.with_suffix('.ambience.tmp')
    sound_path='assets/minecraft/sounds.json'
    with zipfile.ZipFile(pack) as src,zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as dst:
        definitions=json.loads(src.read(sound_path))
        for info in src.infolist():
            if info.filename==sound_path or info.filename.startswith('assets/minecraft/sounds/axoria/story_ambience/'):continue
            dst.writestr(info,src.read(info))
        for k in list(definitions):
            if k.startswith('axoria.story.music.ambient_'):del definitions[k]
        entries=[]
        for track,theme in sorted(tracks.items()):
            raw,ms=compose(track,theme)
            event='story.music.ambient_'+track
            asset='axoria/story_ambience/'+track
            dst.writestr('assets/minecraft/sounds/'+asset+'.ogg',raw,compress_type=zipfile.ZIP_STORED)
            definitions['axoria.'+event]={'sounds':[{'name':'minecraft:'+asset,'stream':True,'attenuation_distance':256}]}
            entries.append(event+':'+str(ms))
            print('Atmosphere:',track,ms,'ms',len(raw),'bytes',flush=True)
        dst.writestr(sound_path,json.dumps(definitions,separators=(',',':')))
    assert target.stat().st_size<95_000_000,'Pack too large for GitHub blob'
    target.replace(pack)
    lines=manifest.read_text().splitlines()
    for i,line in enumerate(lines):
        if line.startswith('voice_resume='):
            old=[x for x in line[len('voice_resume='):].split(',') if not x.startswith('story.music.ambient_')]
            lines[i]='voice_resume='+','.join(old+entries);break
    else:raise RuntimeError('Missing voice_resume manifest')
    manifest.write_text('\n'.join(lines)+'\n')
    print('Verified',len(entries),'unique original ambient tracks;',pack.stat().st_size,'bytes')

if __name__=='__main__':main()
