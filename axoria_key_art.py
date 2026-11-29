"""Key sprites reconstructed on the pixel grid of the supplied inventory reference."""
from PIL import Image
from io import BytesIO

ART={
  "normal": [
    "...............",
    "........AAA....",
    ".......ABCCD...",
    "......ABCDAED..",
    "......AFD.DED..",
    "......AFDDAED..",
    ".....AEFABBD...",
    ".....AGHDDD....",
    "....AGHD.......",
    "...AFHD........",
    "..DCAD.........",
    ".DBAEED........",
    ".DBAAFCD.......",
    "..DDHHD........",
    "....DD........."
  ],
  "legendary": [
    "...............",
    ".......AAAA....",
    "......BCDDEA...",
    "......BDBAACA..",
    "......BFG.ACA..",
    "......BFGGBCA..",
    ".....BCEBHHBA..",
    ".....BDHGGGG...",
    "....HFHG.......",
    "...HDHG........",
    ".AAEBG.........",
    ".AEAHHG........",
    ".ACAADEG.......",
    "..GGBBG........",
    "....GG........."
  ],
  "epic": [
    "..........AAAB.",
    ".........ACCCB.",
    "......BBABCCCB.",
    "......BCBBDEEB.",
    "......ACBDEEA..",
    "......AEEAAF...",
    "......AEBBF....",
    "...AAADBFF.....",
    "...ABDBF.......",
    "...AEBF........",
    ".BBCBF.........",
    ".BCBGGF........",
    ".BCBBHHF.......",
    "..AAGGF........",
    "....AA........."
  ],
  "mythical": [
    ".....AAA.......",
    ".....ABCAAA....",
    ".....ACBDDDA...",
    "......ADECFGA..",
    "....AAADCHFGA..",
    "....ABBHFFFGA..",
    ".....AIBHHGA...",
    "..AAAAGCAAA....",
    "..ABBDCA.......",
    "...ADCA........",
    "..AGAA.........",
    ".ABCBBA........",
    ".ABCCDBA.......",
    "..AABBA........",
    "....AA........."
  ]
}
PALETTES={
  "normal": [
    "#421a26",
    "#57392a",
    "#8d5950",
    "#250f15",
    "#773a31",
    "#b06c62",
    "#cfb5ac",
    "#704139"
  ],
  "legendary": [
    "#532916",
    "#6f4721",
    "#db7300",
    "#fce939",
    "#fcaf00",
    "#eefcd7",
    "#321915",
    "#a45b00"
  ],
  "epic": [
    "#411e6f",
    "#6f4097",
    "#b18cf0",
    "#fcfcfc",
    "#f0c9fc",
    "#280a37",
    "#7568b6",
    "#c761d8"
  ],
  "mythical": [
    "#321127",
    "#a02b73",
    "#62264f",
    "#ed5db9",
    "#ffd1ee",
    "#230b20",
    "#b93f9a",
    "#ff9fda",
    "#742b64"
  ]
}

def render_key(tier):
    rows=ART[tier]
    assert len(rows)==15 and all(len(row)==15 for row in rows)
    colors=PALETTES[tier]
    im=Image.new("RGBA",(16,16),(0,0,0,0))
    for y,row in enumerate(rows):
        for x,c in enumerate(row):
            if c!=".":
                rgb=colors[ord(c)-65].lstrip("#")
                im.putpixel((x,y),tuple(int(rgb[i:i+2],16) for i in (0,2,4))+(255,))
    im=im.resize((64,64),Image.Resampling.NEAREST)
    assert {p[3] for p in im.getdata()}=={0,255}
    out=BytesIO()
    im.save(out,format="PNG",optimize=True)
    return out.getvalue()
