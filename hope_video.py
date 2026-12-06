"""Optional Hope memorial film. Source must be provided by the server owner."""
import json,subprocess,tempfile,zlib
from pathlib import Path
from io import BytesIO
from PIL import Image,ImageDraw

MAX_SECONDS=60
def add_hope_video(files):
    source=Path(__file__).resolve().parent/"video"/"hope.mp4"
    if not source.is_file():
        print("Hope memorial: no source video supplied; playback disabled")
        return "hope_video=0\nhope_video_gui=0\n"
    # Wide 224x126 logical cinema canvas, centred over the 176px chest.
    # Its extra width is rendered beyond the vanilla inventory border.
    # Two equal glyphs keep texture cells within the client's font atlas.
    # The complete ZIP is also committed to GitHub: stay below its 100 MiB
    # file limit, reserving room for audio, font JSON and ZIP overhead.
    base_size=sum(len(zlib.compress(content))+2*len(path.encode())+150
                  for path,content in files.items())
    budget=94*1024*1024-base_size
    def render(W,H,palette,FPS):
        margin=max(4,W//112)
        inner_w,inner_h=W-2*margin,H-2*margin
        vf=(f"fps={FPS},scale={inner_w}:{inner_h}:flags=lanczos:"
            "force_original_aspect_ratio=decrease,unsharp=5:5:0.25:5:5:0.0,"
            f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black,setsar=1")
        raw=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",str(source),"-an","-vf",vf,
            "-frames:v",str(FPS*MAX_SECONDS+1),"-f","rawvideo","-pix_fmt","rgb24","pipe:1"],
            check=True,stdout=subprocess.PIPE).stdout
        size=W*H*3
        assert len(raw)%size==0
        count=len(raw)//size
        if not 1<=count<=FPS*MAX_SECONDS:
            raise ValueError("Hope video must be between 0.1 and 60 seconds; trim source first")
        providers=[{"type":"space","advances":{chr(0xe000):-1,chr(0xe001):-32}}]
        textures={}
        used=0
        black=Image.new("RGB",(W,H))
        for i in range(count):
            frame=Image.frombytes("RGB",(W,H),raw[i*size:(i+1)*size])
            # Fade from/to black within the original runtime; audio stays
            # synchronized, and the last picture is fully black.
            opacity=min(1.0,i/(0.3*FPS),(count-1-i)/(0.5*FPS)) if count>1 else 1.0
            if opacity<1:
                frame=Image.blend(black,frame,opacity)
            # A subtle frame around the black matte makes the title glyphs
            # a single cinema screen rather than individual inventory slots.
            ImageDraw.Draw(frame).rectangle((0,0,W-1,H-1),outline=(42,42,46),width=max(1,W//224))
            if palette:
                frame=frame.quantize(colors=256,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.FLOYDSTEINBERG if palette==1 else Image.Dither.NONE)
            png=BytesIO()
            frame.save(png,format="PNG",compress_level=6)
            name=f"font/hope_video/f{i}"
            path="assets/axoria/textures/"+name+".png"
            data=png.getvalue()
            used+=len(data)+2*len(path.encode())+150
            if used>budget:
                print("Hope canvas exceeds pack budget:",FPS,"FPS",W,H,"palette",palette)
                return None
            textures[path]=data
            providers.append({"type":"bitmap","file":"axoria:"+name+".png",
                "height":126,"ascent":24,"chars":[chr(0xe100+2*i)+chr(0xe101+2*i)]})
        return count,textures,providers
    # The server can show at most one frame per tick (20 FPS at full TPS).
    # Keep 20 FPS for the existing shader overlay and audio timing.
    # Higher resolution is more important than dithering tiny pixels.
    # 224x252 glyph cells (two halves) still fit a 256x256 font atlas.
    for FPS,W,H,palette in ((20,448,252,0),(20,448,252,2),
                            (20,384,216,0),(20,384,216,2),
                            (20,320,180,0),(20,320,180,1),(20,320,180,2),
                            (15,320,180,0),(15,320,180,1),(15,320,180,2),
                            (10,384,216,0),(10,320,180,0),(10,320,180,1)):
        rendered=render(W,H,palette,FPS)
        if rendered is not None:
            break
    else:
        raise ValueError("Hope canvas cannot fit the resourcepack size budget")
    count,textures,providers=rendered
    files.update(textures)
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
    print("Hope memorial:",count,"frames,",FPS,"FPS",f"{W}x{H}","palette" if palette else "24-bit RGB","224x126 cinema canvas")
    return f"hope_video=0\nhope_video_gui={count}\nhope_video_fps={FPS}\n"
