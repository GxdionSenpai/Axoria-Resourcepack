"""Opt-in Hope cinema overlay, Minecraft 26.3. Never replaces the public pack."""
import hashlib
import io
import json
import subprocess
import urllib.request
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parent
FPS=60
W,H=224,126
GROUP=3
MANIFEST="https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"

def fetch(url):
    with urllib.request.urlopen(url,timeout=120) as response:
        return response.read()

def vanilla_assets():
    manifest=json.loads(fetch(MANIFEST))
    version=next(v for v in manifest["versions"] if v["id"]=="26.3")
    meta=json.loads(fetch(version["url"]))
    client=meta["downloads"]["client"]
    data=fetch(client["url"])
    assert hashlib.sha1(data).hexdigest()==client["sha1"]
    with zipfile.ZipFile(io.BytesIO(data)) as jar:
        shader=jar.read("assets/minecraft/shaders/core/text.vsh").decode()
    # The published base pack already has working 26.3 format metadata.
    with zipfile.ZipFile(ROOT/"axoria-resourcepack.zip") as base:
        pack={"pack":json.loads(base.read("pack.mcmeta"))["pack"]}
    return shader,pack

def main():
    props=dict(line.split("=",1) for line in (ROOT/"pack-info.properties").read_text().splitlines() if "=" in line)
    count=int(props["hope_video_gui"])
    assert props["hope_video_fps"]=="20" and 1<=count<=1200, "20 FPS base pack required"
    shader,meta=vanilla_assets()
    target="    texCoord0 = UV0;"
    assert shader.count(target)==1
    # FontTexture uses a 256x256 atlas. Glyph vertices are TL, BL, BR, TR.
    # A 224x252 glyph contains three 112x126 half-frames and a black spare.
    # Only the exact opt-in GUI text colour enters this branch.
    shader=shader.replace("#include <minecraft:projection.glsl>","#include <minecraft:projection.glsl>\n#include <minecraft:globals.glsl>")
    shader=shader.replace(target,target+"""
#if defined(IS_GUI) && !defined(IS_GRAYSCALE)
    if (all(equal(ivec3(round(Color.rgb * 255.0)), ivec3(254,252,250)))) {
        int corner = gl_VertexIndex & 3;
        vec2 side = vec2((corner >= 2) ? 1.0 : 0.0,
                         (corner == 1 || corner == 2) ? 1.0 : 0.0);
        // Vanilla insets atlas UVs by 0.01 texels at the glyph edges.
        vec2 origin = round(UV0 * 256.0 - side * vec2(224.0,252.0));
        int subframe = min(2, int(fract(GameTime * 24000.0) * 3.0));
        vec2 tile = vec2(float(subframe & 1),float(subframe >> 1));
        texCoord0 = (origin + tile * vec2(112.0,126.0)
                    + mix(vec2(0.5),vec2(111.5,125.5),side)) / 256.0;
        vertexColor = vec4(1.0,1.0,1.0,Color.a);
    }
#endif
""")
    # Keep metadata version fields from the actual vanilla client.
    meta["pack"]["description"]="Axoria Hope Cinema – experimental 60 FPS shader (26.3 only)"
    vf=("fps=60,scale=216:118:flags=lanczos:force_original_aspect_ratio=decrease,unsharp=5:5:0.3:5:5:0.0,"
        "pad=224:126:(ow-iw)/2:(oh-ih)/2:black,setsar=1,tpad=stop_mode=clone:stop_duration=0.2")
    command=["ffmpeg","-nostdin","-v","error","-i",str(ROOT/"video/hope.mp4"),"-an","-vf",vf,
             "-frames:v",str(count*GROUP),"-f","rawvideo","-pix_fmt","rgb24","pipe:1"]
    providers=[{"type":"space","advances":{chr(0xe000):-1,chr(0xe001):-32}}]
    black=Image.new("RGB",(W,H))
    out=ROOT/"Axoria-Hope-Shader-Test.zip"
    with zipfile.ZipFile(out,"w",compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("pack.mcmeta",json.dumps(meta))
        z.writestr("assets/minecraft/shaders/core/text.vsh",shader)
        proc=subprocess.Popen(command,stdout=subprocess.PIPE)
        try:
            for group in range(count):
                packed=Image.new("RGB",(448,252))
                for sub in range(GROUP):
                    idx=group*GROUP+sub
                    raw=proc.stdout.read(W*H*3)
                    if len(raw)!=W*H*3: raise RuntimeError("Missing video frame "+str(idx))
                    frame=Image.frombytes("RGB",(W,H),raw)
                    fade=min(1.,idx/18,(count*GROUP-1-idx)/30)
                    if fade<1: frame=Image.blend(black,frame,fade)
                    ImageDraw.Draw(frame).rectangle((0,0,W-1,H-1),outline=(42,42,46))
                    for half in range(2):
                        packed.paste(frame.crop((half*112,0,(half+1)*112,H)),(half*224+(sub%2)*112,(sub//2)*126))
                # The overlay is distributed as a release asset, not a Git blob.
                # Preserve all RGB colours; a shared 256-colour palette across
                # three frames creates banding and loses fine subtitle detail.
                png=io.BytesIO();packed.save(png,format="PNG",compress_level=6)
                name=f"font/hope_shader/f{group}"
                z.writestr("assets/axoria/textures/"+name+".png",png.getvalue())
                providers.append({"type":"bitmap","file":"axoria:"+name+".png","height":126,"ascent":24,
                                  "chars":[chr(0xe100+2*group)+chr(0xe101+2*group)]})
            if proc.wait()!=0: raise RuntimeError("ffmpeg failed")
        finally:
            if proc.poll() is None: proc.kill();proc.wait()
            proc.stdout.close()
        z.writestr("assets/axoria/font/hope_shader.json",json.dumps({"providers":providers},ensure_ascii=False))
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None
        assert len(providers)==count+1
    print(f"Shader overlay: {count} groups, {count*GROUP} frames at 60 FPS, lossless 24-bit RGB, {out.stat().st_size/1048576:.1f} MiB")
    print("Source may have fewer unique frames than the 60 FPS output.")

if __name__=="__main__":
    main()
