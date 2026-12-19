"""Generate Axoria's three dungeon teammate portrait slots, independent of the GUI scale."""
from io import BytesIO
import json
from PIL import Image, ImageDraw

# Five rows of three bits each. All status digits and labels advance by four.
LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_'
PIXELS = [
    (2,5,7,5,5),(6,5,6,5,6),(3,4,4,4,3),(6,5,5,5,6),(7,4,6,4,7),(7,4,6,4,4),
    (3,4,5,5,3),(5,5,7,5,5),(7,2,2,2,7),(7,1,1,5,2),(5,5,6,5,5),(4,4,4,4,7),
    (5,7,7,5,5),(5,7,7,7,5),(2,5,5,5,2),(6,5,6,4,4),(2,5,5,7,3),(6,5,6,5,5),
    (3,4,2,1,6),(7,2,2,2,2),(5,5,5,5,7),(5,5,5,5,2),(5,5,7,7,5),(5,5,2,5,5),
    (5,5,2,2,2),(7,1,2,4,7),
    (7,5,5,5,7),(2,6,2,2,7),(6,1,2,4,7),(6,1,2,1,6),(5,5,7,1,1),
    (7,4,6,1,6),(3,4,7,5,7),(7,1,2,2,2),(7,5,7,5,7),(7,5,7,1,6),(0,0,0,0,7)
]

def _glyphs(rows, width=3):
    image = Image.new("RGBA", (len(rows)*width, 5))
    for index, pattern in enumerate(rows):
        for y, bits in enumerate(pattern):
            for x in range(width):
                if bits & (1 << (width-1-x)):
                    image.putpixel((index*width+x,y), (255,255,255,255))
        assert image.crop((index*width,0,(index+1)*width,5)).getbbox()[2] == width
    return image

def _frame(fallen):
    image=Image.new("RGBA",(38,46))
    pen=ImageDraw.Draw(image)
    edge = '#8b90a0' if fallen else '#c053cf'
    pen.rounded_rectangle((0,0,37,8),radius=3,fill='#100e20ee',outline=edge)
    pen.rectangle((5,9,32,36),fill='#140f21fa',outline=edge)
    pen.rectangle((7,11,30,34),fill=(0,0,0,0))
    pen.rectangle((1,1,2,2),fill='#ffce62' if fallen else '#ffe3ff')
    return image

def _label():
    image=Image.new("RGBA",(66,9))
    ImageDraw.Draw(image).rounded_rectangle((0,0,65,8),radius=3,fill='#100f21e0')
    return image

def add_party_hud(files):
    providers=[{"type":"space","advances":{chr(0xe500+i):i for i in range(-160,161)}}]
    def bitmap(name, image, top, chars):
        path = 'assets/axoria/textures/font/party/'+name+'.png'
        if path not in files:
            out=BytesIO()
            image.save(out,format="PNG")
            files[path]=out.getvalue()
        providers.append({"type":"bitmap","file":"axoria:font/party/"+name+".png",
                          "height":image.height,"ascent":7-top,"chars":[chars]})

    for slot in range(3):
        base=0xe100+slot*256
        top=35+slot*51
        def letters(start,count):
            return ''.join(chr(base+start+i) for i in range(count))
        for fallen in range(2):
            bitmap("frame"+str(fallen),_frame(fallen),top,chr(base+fallen))
        bitmap("symbols",_glyphs([(10,31,31,14,4),(31,10,4,10,31)],5),top+2,letters(2,2))
        bitmap("seconds",_glyphs([(0,3,6,1,6)]),top+2,chr(base+4))
        bitmap("strip",_label(),top+37,chr(base+5))
        bitmap("digits",_glyphs(PIXELS[26:36]),top+2,letters(16,10))
        bitmap("names",_glyphs(PIXELS),top+39,letters(32,len(LETTERS)))
        for y in range(8):
            # One glyph per run length avoids sending repeated RGB components.
            for run in range(1,9):
                tile=Image.new("RGBA",(3*run,3),"white")
                bitmap('run'+str(run),tile,top+11+3*y,chr(base+96+y*8+run-1))
    chars=''.join(row for p in providers[1:] for row in p['chars'])
    assert len(chars)==len(set(chars))==3*(6+10+len(LETTERS)+64)
    files['assets/axoria/font/dungeon_party.json']=json.dumps({'providers':providers},separators=(',',':')).encode()
    # Restrict the optional left-edge correction to known text pipeline versions.
    # Other clients still render a left-of-centre HUD via the font alone.
    metadata=json.loads(files['pack.mcmeta'].decode('utf-8-sig'))
    overlays=metadata.setdefault("overlays",{}).setdefault("entries",[])
    for version, lit in [([97,1],'!defined(IS_GUI) && !defined(IS_SEE_THROUGH)'),
                         ([104,0],'defined(AFFECTED_BY_FOG_AND_LIGHT)')]:
        folder='axoria_party_'+str(version[0])
        overlays.append({'min_format':version,'max_format':version,'directory':folder})
        files[folder+'/assets/minecraft/shaders/core/text.vsh']=_vertex(lit)
    files['pack.mcmeta']=json.dumps(metadata,ensure_ascii=False,indent=2).encode()
    print("Verified 3 party portrait slots, including labels, HP, respawn and 8x8 faces")

def _vertex(lit):
    # Keep the stage interface matched to each release, including lit world text.
    return ("""#version 330
#extension GL_ARB_separate_shader_objects : require
#include <minecraft:projection.glsl>
#include <minecraft:dynamictransforms.glsl>
#if LIT_TEXT_CONDITION
#define AXORIA_LIT
#include <minecraft:sample_lightmap.glsl>
#include <minecraft:fog.glsl>
layout(location=3) in ivec2 UV2;
uniform sampler2D Sampler2;
layout(location=1) out float cylindricalVertexDistance;
layout(location=0) out float sphericalVertexDistance;
#endif
layout(location=1) in vec4 Color;
layout(location=0) in vec3 Position;
layout(location=2) in vec2 UV0;
layout(location=3) out vec2 texCoord0;
layout(location=2) out vec4 vertexColor;

void main() {
    vec4 projected = ProjMat * (ModelViewMat * vec4(Position, 1.0));
    vec4 tint = Color;
#ifdef AXORIA_LIT
    cylindricalVertexDistance = fog_cylindrical_distance(Position);
    sphericalVertexDistance = fog_spherical_distance(Position);
    tint *= sample_lightmap(Sampler2, UV2);
#else
    // The font centres each panel at mid-screen - 120 GUI units. Bring its
    // centre to 44 units from the left, without touching ordinary GUI text.
    ivec3 rgb = ivec3(round(255.0 * Color.rgb));
    if (all(equal(rgb & ivec3(15), ivec3(7,11,9))) && ProjMat[3][3] == 1.0) {
        float unitX = abs(ProjMat[0][0]);
        float relativeX = projected.x / unitX;
        if (relativeX > -185.0 && relativeX < -55.0) {
            projected.x += floor(164.0 - 1.0 / unitX + 0.5) * unitX;
            tint.rgb = vec3(rgb >> 4) / 15.0;
        }
    }
#endif
    gl_Position = projected;
    texCoord0 = UV0;
    vertexColor = tint;
}
""".replace('LIT_TEXT_CONDITION',lit)).encode()
