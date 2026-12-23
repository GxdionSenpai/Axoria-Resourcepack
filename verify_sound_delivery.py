"""Check both sound registries in the actual final published ZIP."""
import json,re,zipfile
with zipfile.ZipFile("axoria-resourcepack.zip") as pack:
    assert pack.testzip() is None
    ax=json.loads(pack.read("assets/axoria/sounds.json"))
    mc=json.loads(pack.read("assets/minecraft/sounds.json"))
    def short(defs,event,preload=False):
        for sound in defs[event]["sounds"]:
            assert sound["stream"] is False,event
            if preload:assert sound["preload"] is True,event
            ns,asset=sound["name"].split(":",1)
            assert pack.read(f"assets/{ns}/sounds/{asset}.ogg").startswith(b"OggS"),event
    short(ax,"advent.santa_greeting",True)
    short(mc,"axoria.advent.santa_greeting",True)
    for i in range(1,25):
        event=f"guardian.gxdion_quest_{i:02d}"
        short(ax,event);short(mc,"axoria."+event)
    for event in ("guardian.elder_intro","guardian.elder_death"):
        short(ax,event)
    for i in range(1,5):short(ax,f"guardian.earthquake_{i}")
    for event in ("pet.meaw.cry","pet.umbra.cry"):short(ax,event,True)
    story=[e for e in ax if re.fullmatch(r"story\.voice\.[0-9a-f]{24}",e)]
    assert len(story)==34
    for event in story:
        short(ax,event);short(mc,"axoria."+event)
    resume=[e for e in ax if e.startswith("voice_resume.")]
    assert resume
    for event in resume:short(ax,event)
    for event in ("story.music.journey","story.music.neria","story.music.rhea","story.music.ilyra"):
        assert all(s["stream"] is True for s in ax[event]["sounds"]),event
    for event in ax:
        if event.startswith("guardian.live.music_"):
            assert all(s["stream"] is True for s in ax[event]["sounds"]),event
    print(f"Verified published audio: Santa, 24 Guardian voices, 34 story voices, {len(resume)} resume clips, earthquake and pets; music streaming intact.")
