"""Optional Hope memorial film. Source must be provided by the server owner."""
import json,subprocess,tempfile
from pathlib import Path
from io import BytesIO
from PIL import Image

FPS=10
MAX_SECONDS=60
def add_hope_video(files):
    source=Path(__file__).resolve().parent/"video"/"hope.mp4"
    if not source.is_file():
        print("Hope memorial: no source video supplied; playback disabled")
        return "hope_video=0\nhope_video_gui=0\n"
    # Bitmap font graphics avoid the modern item-slot clipping.
    # A 320x180 source is displayed at 160x90 logical GUI pixels.
    W,H=320,180
    vf=f"fps={FPS},scale={W}:{H}:flags=lanczos:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black,setsar=1"
    raw=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",str(source),"-an","-vf",vf,
        "-frames:v",str(FPS*MAX_SECONDS+1),"-f","rawvideo","-pix_fmt","rgb24","pipe:1"],
        check=True,stdout=subprocess.PIPE).stdout
    size=W*H*3
    assert len(raw)%size==0
    count=len(raw)//size
    if not 1<=count<=FPS*MAX_SECONDS:
        raise ValueError("Hope video must be between 0.1 and 60 seconds; trim source first")
    # Two 160x180 glyphs fit the font renderer's glyph atlas. A negative
    # one-pixel advance joins both halves without a visible gap.
    providers=[{"type":"space","advances":{chr(0xe000):-1}}]
    for i in range(count):
        frame=Image.frombytes("RGB",(W,H),raw[i*size:(i+1)*size])
        frame=frame.quantize(colors=256,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.FLOYDSTEINBERG)
        png=BytesIO();frame.save(png,format="PNG",optimize=True)
        name=f"font/hope_video/f{i}"
        files["assets/axoria/textures/"+name+".png"]=png.getvalue()
        providers.append({"type":"bitmap","file":"axoria:"+name+".png",
            "height":90,"ascent":-5,"chars":[chr(0xe100+2*i)+chr(0xe101+2*i)]})
    files["assets/axoria/font/hope_video.json"]=json.dumps({"providers":providers},ensure_ascii=False,separators=(",",":")).encode()
    # Optional audio: mix silence if source lacks a soundtrack.
    with tempfile.TemporaryDirectory() as temp:
        output=Path(temp)/"hope.ogg"
        cmd=["ffmpeg","-nostdin","-v","error","-y","-i",str(source),"-map","0:a:0","-vn","-af","apad","-t",str(count/FPS),"-ac","2","-c:a","libvorbis","-q:a","4",str(output)]
        result=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        if result.returncode!=0:
            # Distinguish missing audio from other ffmpeg errors.
            if b"matches no streams" not in result.stderr:raise RuntimeError(result.stderr.decode(errors="replace"))
            subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-t",str(count/FPS),"-c:a","libvorbis",str(output)],check=True)
        files["assets/axoria/sounds/video/hope.ogg"]=output.read_bytes()
    defs=json.loads(files.get("assets/axoria/sounds.json",b"{}"))
    defs["video.hope"]={"sounds":[{"name":"axoria:video/hope","stream":True}]}
    files["assets/axoria/sounds.json"]=json.dumps(defs).encode()
    print("Hope memorial:",count,"frames, 320x180 bitmap font video")
    return f"hope_video=0\nhope_video_gui={count}\n"
