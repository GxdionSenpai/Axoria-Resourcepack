"""Original, deliberately soft cinematic scores for Neria, Rhea and Ilyra.
No samples from external compositions; notes and harmonies are authored for Axoria.
Uses the same General MIDI instrument soundfont as the existing project score."""
import ctypes as C, ctypes.util, math, wave, subprocess
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
lib=C.CDLL(ctypes.util.find_library("fluidsynth"))
def api(name, restype, *args):
    f=getattr(lib,name);f.restype=restype;f.argtypes=list(args);return f
ptr=C.c_void_p; I=C.c_int; D=C.c_double; S=C.c_char_p
new_settings=api("new_fluid_settings",ptr)
setnum=api("fluid_settings_setnum",I,ptr,S,D);setint=api("fluid_settings_setint",I,ptr,S,I)
new_synth=api("new_fluid_synth",ptr,ptr);sfload=api("fluid_synth_sfload",I,ptr,S,I)
program=api("fluid_synth_program_select",I,ptr,I,I,I,I);cc=api("fluid_synth_cc",I,ptr,I,I,I)
noteon=api("fluid_synth_noteon",I,ptr,I,I,I);noteoff=api("fluid_synth_noteoff",I,ptr,I,I)
write=api("fluid_synth_write_float",I,ptr,I,ptr,I,I,ptr,I,I)
delete_synth=api("delete_fluid_synth",None,ptr);delete_settings=api("delete_fluid_settings",None,ptr)
sr=32000
# Bass, voiced harmony, unique melodic cells. All pitch lists are original arrangements.
scores={
 "neria": {
  "bpm":66, "instruments":[0,42,49,46], "pan":[58,44,74,84],
  "chords":[(40,[55,59,64,67]),(48,[55,60,64,67]),(43,[55,59,62,67]),(45,[57,60,64,69]),(47,[54,59,63,66]),(40,[55,59,64,67]),(45,[57,60,64,69]),(47,[57,59,63,66])],
  "motifs":[[(0,67,1.35),(1.6,64,.7),(2.6,59,1.1)],[(.1,64,1.65),(2,67,.85),(3,69,.65)],[(0,71,1.8),(2.15,67,1.5)],[(0,69,1.15),(1.5,64,.8),(2.6,60,1.2)],[(0,63,1.5),(1.8,66,1.7)],[(0,67,.95),(1.3,64,2.2)],[(.1,69,1.5),(1.8,72,.65),(2.7,69,1)],[(0,66,1.55),(2,63,1.25),(3.3,64,.5)]],
  "order":[0,1,2,3,0,1,4,5,0,1,3,4,5,6,7,0,1,2,3,4,5,6,7,0,1,4,5,5],
 },
 "rhea": {
  "bpm":72, "instruments":[0,42,48,41], "pan":[48,60,77,85],
  "chords":[(47,[54,59,62,66]),(43,[50,55,59,62]),(50,[54,57,62,66]),(45,[52,57,61,64]),(40,[52,55,59,64]),(42,[54,58,61,66]),(47,[54,59,62,66]),(42,[54,57,61,66])],
  "motifs":[[(0,62,1.75),(2,66,.85),(3,64,.75)],[(0,62,1.1),(1.5,59,2.2)],[(0,66,1.7),(2.1,69,1.4)],[(0,64,1.5),(1.85,61,1.6)],[(0,64,1.1),(1.4,67,1.2),(3,66,.7)],[(0,66,1.45),(1.9,70,.8),(3,69,.8)],[(0,71,1.9),(2.2,66,1.5)],[(0,69,1.4),(1.65,66,.9),(2.8,61,1)]],
  "order":[0,1,2,3,0,1,4,5,0,4,1,5,0,1,4,5,6,5,1,7,0,4,1,5,6,7,0,1,5,6],
 },
 "ilyra": {
  "bpm":64, "instruments":[8,42,89,46], "pan":[68,43,78,40],
  "chords":[(45,[57,60,64,69]),(41,[53,57,60,65]),(48,[55,60,64,67]),(43,[55,59,62,67]),(50,[53,57,62,65]),(40,[52,56,59,64]),(45,[57,60,64,69]),(48,[55,60,64,72])],
  "motifs":[[(0,72,1.45),(1.7,69,.7),(2.65,64,1.1)],[(0,69,1.15),(1.5,72,1.2),(3,76,.7)],[(0,76,1.75),(2.1,74,.65),(3,72,.7)],[(.25,71,1.5),(2.1,67,1.35)],[(0,74,1.45),(1.8,77,.7),(2.65,76,1.05)],[(0,71,1.4),(1.7,68,.8),(2.7,64,1.05)],[(0,69,2.6),(3.1,72,.6)],[(0,76,.95),(1.35,79,.9),(2.6,72,1.2)]],
  "order":[0,1,2,3,0,1,4,5,0,1,2,3,4,5,6,7,0,1,4,5,6,7,1,5,6,7,6],
 }
}
def render(name,spec):
    bpm=spec["bpm"];beat=60/bpm;ev=[];order=spec["order"]
    def n(ch,k,t,d,v):
        ev.extend([(round(t*beat*sr),1,ch,k,int(v)),(round((t+d)*beat*sr),0,ch,k,0)])
    for bar,idx in enumerate(order):
        start=bar*4;bass,voicing=spec["chords"][idx];last=bar==len(order)-1
        # A gentle shared entry mood, then each character's distinct arc.
        intensity=min(1,max(0,(bar-3)/10))
        if bar>len(order)-5:intensity*=max(.15,(len(order)-bar)/5)
        if name=="neria":
            n(1,bass-12,start,3.8,34+12*intensity)
            for k in voicing[:3]:n(2,k-12 if k==voicing[0] else k,start+.08,3.75,29+9*intensity)
            for j,off in enumerate([0,.9,1.85,2.9]):
                n(0,voicing[[0,2,1,3][j]],start+off,.76,42+7*intensity)
            if bar>=5 and not last:
                for off,k,d in spec["motifs"][idx]:n(0,k,start+off,d*.85,49+9*intensity)
            if 10<=bar<=19:n(3,voicing[2]+12,start+2.35,.8,33)
        elif name=="rhea":
            # Low strings and a measured pulse: tension without loud percussion.
            n(1,bass-12,start,3.78,39+12*intensity)
            for j,k in enumerate(voicing[:3]):n(2,k,start+.09*j,3.72,31+13*intensity)
            for j,off in enumerate([0,1,2,3]):
                n(0,voicing[[1,0,2,0][j]]-12,start+off,.58,39+9*intensity)
            if 4<=bar<=24 and not last:
                for off,k,d in spec["motifs"][idx]:n(3,k,start+off,d*.9,47+11*intensity)
            if 9<=bar<=21:
                for off in [0,1.5,2.5]:n(1,bass,start+off,.35,32+9*intensity)
        else:
            # Luminous harp/celesta and airy pad. Widely spaced chimes and
            # softer sustained strings, not Neria's piano melody transposed.
            n(1,bass-12,start,3.9,30+8*intensity)
            for j,k in enumerate(voicing[:3]):n(2,k,start+.12*j,3.68,25+9*intensity)
            for j,off in enumerate([0,.6,1.65,2.8]):
                n(3,voicing[[0,1,3,2][j]]+12,start+off,.5,34+6*intensity)
            if bar>=4 and not last:
                for off,k,d in spec["motifs"][idx]:n(0,k,start+off,d*.75,42+8*intensity)
            if 11<=bar<=20:n(3,voicing[2]+12,start+3.35,.4,34)
        if last:
            n(0,voicing[0]+12,start,3.85,40);n(2,voicing[1],start+.4,3.4,30)
    settings=new_settings();setnum(settings,b"synth.sample-rate",sr);setnum(settings,b"synth.gain",.6)
    setint(settings,b"synth.reverb.active",1);setint(settings,b"synth.chorus.active",1)
    synth=new_synth(settings);sf=sfload(synth,b"/usr/share/sounds/sf2/TimGM6mb.sf2",1);assert sf>=0
    for ch,(prg,pan) in enumerate(zip(spec["instruments"],spec["pan"])):
        program(synth,ch,sf,0,prg);cc(synth,ch,10,pan);cc(synth,ch,7,[82,72,65,68][ch]);cc(synth,ch,91,[55,54,74,68][ch])
    ev.sort();length=round((len(order)*4*beat+4.0)*sr);audio=np.zeros((length,2),np.float32);pos=0
    def advance(stop):
        nonlocal pos
        frames=stop-pos
        if frames>0:
            addr=audio.ctypes.data+pos*8
            write(synth,frames,addr,0,2,addr,1,2);pos=stop
    for at,on,ch,key,vel in ev:
        advance(at)
        if on:noteon(synth,ch,key,vel)
        else:noteoff(synth,ch,key)
    advance(length);delete_synth(synth);delete_settings(settings)
    mono=audio.mean(1)
    for delay,amp in [(0.081,.08),(.143,.045),(.227,.035)]:
        d=round(delay*sr);audio[d:,0]+=mono[:-d]*amp;audio[d+7:,1]+=mono[:-d-7]*amp*.8
    fadein=round(sr*2);fadeout=round(sr*4.4)
    audio[:fadein]*=np.linspace(0,1,fadein,dtype=np.float32)[:,None]
    audio[-fadeout:]*=np.linspace(1,0,fadeout,dtype=np.float32)[:,None]
    rms=np.sqrt(np.mean(audio**2));peak=np.max(np.abs(audio))
    # Consistent and deliberately modest source loudness; the plugin applies
    # a separate very low playback gain so voices take priority.
    audio*=min(.52/max(peak,1e-8),.085/max(rms,1e-8))
    out=root/(name+".wav")
    with wave.open(str(out),"wb") as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((audio*32767).astype("<i2").tobytes())
    dest=root.parent/"audio/story_music"/(name+".ogg")
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(out),"-c:a","libvorbis","-b:a","48k",str(dest)],check=True)
    print(name,round(length/sr,2),"s",dest.stat().st_size,"bytes; rms",round(float(20*np.log10(np.sqrt(np.mean(audio**2)))),2),"dBFS",flush=True)
for name,spec in scores.items():render(name,spec)
