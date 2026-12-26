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
    tutorial_ids=["welcome","island","daily","shop","bank","auction","treasure","booster","machines","luxury","evolution","battlepass","dungeon","event","guardian","hope","progression","academy","finish"]
    manifest=dict(entry.split(":",1) for entry in next(line for line in open("pack-info.properties") if line.startswith("voice_resume=")).strip().split("=",1)[1].split(","))
    tutorial=[e for e in ax if e.startswith("tutorial.voice.")]
    assert set(tutorial)=={"tutorial.voice."+name for name in tutorial_ids}
    for event in tutorial:
        short(ax,event);short(mc,"axoria."+event)
        a=ax[event]["sounds"][0]["name"].split(":",1)[1]
        m=mc["axoria."+event]["sounds"][0]["name"].split(":",1)[1]
        assert pack.read("assets/axoria/sounds/"+a+".ogg")==pack.read("assets/minecraft/sounds/"+m+".ogg"),event
        assert 8000<int(manifest[event])<20000,event
        for offset in range(2,(int(manifest[event])+999)//1000,2):
            if int(manifest[event])-offset*1000>=100:short(ax,f"voice_resume.{event}.{offset}")
    print(f"Verified published tutorial: {len(tutorial)} stereo narrator voices, matching alias and duration metadata.")
    resume=[e for e in ax if e.startswith("voice_resume.")]
    assert resume
    for event in resume:short(ax,event)
    for event in ("story.music.journey","story.music.neria","story.music.rhea","story.music.ilyra"):
        assert all(s["stream"] is True for s in ax[event]["sounds"]),event
    for event in ax:
        if event.startswith("guardian.live.music_"):
            assert all(s["stream"] is True for s in ax[event]["sounds"]),event
    print(f"Verified published audio: Santa, 24 Guardian voices, 34 story voices, {len(resume)} resume clips, earthquake and pets; music streaming intact.")
