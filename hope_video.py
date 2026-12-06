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
        return "hope_video=0\n"
    # Exactly six 54px GUI tiles, covering the 9x6 chest grid.
    # Black letterbox preserves source aspect ratio.
    vf="fps=10,scale=162:108:force_original_aspect_ratio=decrease,pad=162:108:(ow-iw)/2:(oh-ih)/2:black,setsar=1"
    raw=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",str(source),"-an","-vf",vf,
        "-frames:v",str(FPS*MAX_SECONDS+1),"-f","rawvideo","-pix_fmt","rgb24","pipe:1"],
        check=True,stdout=subprocess.PIPE).stdout
    size=162*108*3
    assert len(raw)%size==0
    count=len(raw)//size
    if not 1<=count<=FPS*MAX_SECONDS:
        raise ValueError("Hope video must be between 0.1 and 60 seconds; trim source first")
    atlas_path="assets/minecraft/atlases/items.json"
    atlas=json.loads(files.get(atlas_path,b'{"sources":[]}'))
    # Reuse identical frame tiles by content hash, keeping atlas size bounded.
    import hashlib
    added=set()
    for i in range(count):
        frame=Image.frombytes("RGB",(162,108),raw[i*size:(i+1)*size])
        for tile in range(6):
            x=(tile%3)*54;y=(tile//3)*54
            img=frame.crop((x,y,x+54,y+54)).resize((64,64),Image.Resampling.NEAREST)
            digest=hashlib.sha256(img.tobytes()).hexdigest()[:24]
            sprite="axoria:item/hope_video/"+digest
            if digest not in added:
                png=BytesIO();img.save(png,format="PNG")
                files["assets/axoria/textures/item/hope_video/"+digest+".png"]=png.getvalue()
                atlas.setdefault("sources",[]).append({"type":"minecraft:single","resource":sprite,"sprite":sprite})
                added.add(digest)
                # Model size in GUI: 16 * 3.375 = 54 logical pixels.
                model={"gui_light":"front","ambientocclusion":False,"textures":{"screen":sprite,"particle":sprite},
                    "display":{"gui":{"rotation":[0,0,0],"translation":[0,0,0],"scale":[3.375,3.375,1]}},
                    "elements":[{"from":[0,0,8],"to":[16,16,8.01],"shade":False,
                    "faces":{"south":{"texture":"#screen","uv":[0,0,16,16]}}}]}
                files["assets/axoria/models/item/hope_video/"+digest+".json"]=json.dumps(model,separators=(",",":")).encode()
            name=f"hope_video/f{i}_{tile}"
            files["assets/axoria/items/"+name+".json"]=json.dumps({"model":{"type":"minecraft:model","model":"axoria:item/hope_video/"+digest}},separators=(",",":")).encode()
    files[atlas_path]=json.dumps(atlas,separators=(",",":")).encode()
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
    print("Hope memorial:",count,"frames,",len(added),"unique tiles")
    return f"hope_video={count}\n"
