import subprocess
S = "/tmp/claude-0/s/334755274653/scratchpad/nec"
C = "/home/user/Claude-yt/videos/no_es_comino/clips"
OUT = "/home/user/Claude-yt/videos/no_es_comino"
SRC = "/root/.claude/uploads/77514645-81fe-5219-9ca7-25a322ab36e1/6240dbb7-META_01_ES_-_Senales_de_hongos_candida_19_anuncios_-_S119.mp4"
Y = r"{\c&H00D7FF&}"; W = r"{\c&HFFFFFF&}"
V = "scale=720:1280:flags=lanczos,fps=30,format=yuv420p,setsar=1"
REAL = "unsharp=5:5:0.8,eq=saturation=1.05,"
OFF = 0.12

def run(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))

# (kind, source, narration idx or None, captions [(text, t_in_narration)], extra)
plan = [
    ("ai", "c1", 1, [("LE DICEN", 0.10), (f"{Y}COMINO NEGRO…{W}", 0.94)]),
    ("ai", "c2", 2, [("PERO NI SIQUIERA", 0.02), (f"ES PARIENTE DEL {Y}COMINO{W}", 0.88)]),
    ("ai", "c3", 3, [("ES LA SEMILLA DE UNA FLOR", 0.06), (f"QUE SE CULTIVA EN {Y}ETIOPÍA{W}", 1.94)]),
    ("ai", "c4", 4, [("CUANDO LA VAINA SE SECA,", 0.02), (f"SE {Y}COSECHA{W}", 1.54)]),
    ("ai", "c5", 5, [(f"SE {Y}PRENSA…{W}", 0.08), (f"Y SALE UN {Y}ACEITE{W} OSCURO", 1.30)]),
    ("realB", None, 6, [("ESE ACEITE VA DENTRO", 0.04), (f"DE UNA {Y}CÁPSULA BLANDA{W}", 1.30)]),
    ("realA", None, 7, [(f"{Y}PURELY NUTRIENT{W}", 0.04), (f"COMINO NEGRO DE {Y}ETIOPÍA{W}", 1.58)]),
    ("ai", "c8", 8, [("Y DE ALLÁ…", 0.04), (f"HASTA UNA PUERTA EN {Y}LIMA{W}", 1.06)]),
    ("talk", "c9", None, [(f"¿{Y}ETIOPÍA{W}?", 0.06), (f"¡HA VIAJADO MÁS QUE YO, {Y}HIJITA!{W}", 1.40)]),
]

segs = []
for i, (kind, src, n, caps) in enumerate(plan):
    out = f"{S}/seg{i}.mp4"
    if kind == "talk":
        d = 3.35
        run("-ss", "0", "-t", f"{d}", "-i", f"{C}/{src}.mp4", "-vf", V, "-af", "aresample=48000,afade=t=out:st=3.2:d=0.15", "-ac", "2",
            "-c:v", "libx264", "-crf", "17", "-c:a", "aac", "-b:a", "192k", out)
        segs.append((out, d, caps, 0.0)); continue
    nd = dur(f"{S}/n{n}.wav")
    d = round(nd + OFF + 0.3, 2)
    ms = int(OFF * 1000)
    if kind == "ai":
        vin = ["-i", f"{C}/{src}.mp4"]
        vf = f"[0:v]{V},tpad=stop_mode=clone:stop_duration=1[v]"
        amb = f"[0:a]aresample=48000,volume=0.22,apad[amb];"
        mix = f"[1:a]adelay={ms}|{ms},apad[nar];[amb][nar]amix=inputs=2:normalize=0,atrim=0:{d}[a]"
    else:
        if kind == "realB":
            ss, srcd, crop = 37.0, 3.05, "crop=256:456:100:184"
        else:
            ss, srcd, crop = 28.0, 3.2, "crop=244:434:32:204"
        k = srcd / d
        vin = ["-ss", f"{ss}", "-t", f"{srcd}", "-i", SRC]
        vf = f"[0:v]{crop},setpts=PTS/{k:.4f},{REAL}{V},tpad=stop_mode=clone:stop_duration=1[v]"
        amb = ""
        mix = f"[1:a]adelay={ms}|{ms},apad,atrim=0:{d}[a]"
    run(*vin, "-i", f"{S}/n{n}.wav", "-filter_complex", vf + ";" + amb + mix,
        "-map", "[v]", "-map", "[a]", "-t", f"{d}", "-c:v", "libx264", "-crf", "17", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out)
    segs.append((out, d, caps, OFF))

def ts(t): return f"0:{int(t//60):02d}:{t%60:05.2f}"
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,52,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,5,2,2,40,40,450,1
Style: Hook,Inter Black,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,6,2,8,40,40,230,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
t0 = 0; cuts = []
for path, d, caps, off in segs:
    for j, (txt, st) in enumerate(caps):
        en = caps[j + 1][1] + off if j + 1 < len(caps) else d
        ass += f"Dialogue: 0,{ts(t0+st+off)},{ts(t0+en)},Cap,,0,0,0,,{{\\fad(40,0)}}{txt}\n"
    t0 += d; cuts.append(t0)
ass += f"Dialogue: 1,{ts(0)},{ts(2.2)},Hook,,0,0,0,,{{\\fad(0,150)}}¿COMINO {Y}NEGRO{W}?\n"
total = t0; cuts = cuts[:-1]
open(f"{S}/nec.ass", "w").write(ass)
open(f"{S}/list.txt", "w").write("".join(f"file '{p}'\n" for p, *_ in segs))
run("-f", "concat", "-safe", "0", "-i", f"{S}/list.txt", "-c:v", "libx264", "-crf", "17", "-c:a", "aac", "-b:a", "192k", f"{S}/joined.mp4")
# music: loop to length, quiet bed
run("-stream_loop", "1", "-i", f"{S}/music.mp3", "-af", "loudnorm=I=-31:TP=-9:LRA=11,aresample=48000", "-t", f"{total}", "-ac", "2", f"{S}/music_bed.wav")
run("-f", "lavfi", "-i", "anoisesrc=color=pink:d=0.35:a=0.5", "-af",
    "highpass=f=400,lowpass=f=4000,afade=t=in:d=0.2,afade=t=out:st=0.2:d=0.15,volume=0.25", "-ar", "48000", "-ac", "2", f"{S}/whoosh.wav")
inp = ["-i", f"{S}/joined.mp4", "-i", f"{S}/music_bed.wav"]; parts = []; labs = ["[0:a]"]
for k, c in enumerate(cuts):
    inp += ["-i", f"{S}/whoosh.wav"]; dl = int(max(0, c - 0.2) * 1000)
    parts.append(f"[{k+2}:a]adelay={dl}|{dl}[w{k}]"); labs.append(f"[w{k}]")
fo = round(total - 0.8, 2)
fc = (";".join(parts) + f";[1:a]afade=t=in:d=0.4,afade=t=out:st={fo}:d=0.8[m];"
      + "".join(labs) + f"amix=inputs={len(labs)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[vox];"
      + "[vox][m]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89[a];"
      + f"[0:v]ass={S}/nec.ass[v]")
f916 = f"{OUT}/no_es_comino_9x16.mp4"
run(*inp, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", f916)
run("-i", f916, "-vf", "crop=720:900:0:190", "-c:v", "libx264", "-crf", "18", "-c:a", "copy", "-movflags", "+faststart",
    f"{OUT}/no_es_comino_4x5.mp4")
print("total", round(total, 2), "cuts", [round(c, 2) for c in cuts])
