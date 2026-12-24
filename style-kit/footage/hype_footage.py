"""Hype motivation Shorts over real footage (Rich in Life, Dec 2026).

Re-cuts an already-voiced hype video (M21v-M26v) over Pexels B-roll:
fast cuts (2-3 shots per line), punch-in zoom on every shot, white flash +
shake on the big lines, words popping on screen, whoosh/boom/hit SFX and a
yellow progress bar. Keeps the original audio (voice + hype bed + sign-off),
so no ElevenLabs credits are spent.

usage: python3 hype_footage.py SPEC.json OLD_VIDEO.mp4 OUT_DIR CLIPS_DIR SHOTS_KEY
Clips: clips.tsv (name, mp4 url, photographer, source page) downloaded to CLIPS_DIR/<name>.mp4
"""
import json, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "..", "highlighter", "fonts", "Anton-Regular.ttf")
W, H, FPS = 1080, 1920, 30
YELLOW = (255, 214, 0)
SIGNOFF_LEN = 2.69  # style-kit/highlighter/signoff_hype.mp3

THEMES = {
    "gym": "gym1 bench gymlow1 gymlow2 lift1 lift2 barbell dumbbell pushup1 pushup2 pushup3 bag1 bag2".split(),
    "run": "runcity runroad runbridge rainrun rainmarathon sprintprep hurdle tracknight stairs1 stairs2 stairs3 stairs4".split(),
    "phone": "phonesad phonehand phoneman phonehome".split(),
    "work": "laptop latework typing construct construct2 skyconstruct".split(),
    "time": "clock1 clock2 gears watch alarm alarmphone".split(),
    "road": "roadsil roadfog roadsunset mtnsnow mtnmist".split(),
    "city": "nighttraffic citynight melb".split(),
}
# clips.tsv: name, mp4 url, photographer, source page, theme. New clips only need a row there.
for _l in open(os.path.join(HERE, "clips.tsv")):
    _r = _l.rstrip("\n").split("\t")
    if len(_r) >= 5 and _r[0] not in {c for cs in THEMES.values() for c in cs}:
        THEMES.setdefault(_r[4], []).append(_r[0])
THEME_OF = {c: t for t, cs in THEMES.items() for c in cs}
LEDGER = os.path.join(HERE, "used_clips.json")  # clip -> videos it appeared in, so each video gets fresh footage


def ledger():
    try:
        return json.load(open(LEDGER))
    except Exception:
        return {}


def pick(theme, used_here, rnd, led, fallback=("gym", "run", "sport")):
    """Least-used clip of a theme (then of the fallback themes) not yet used in this video."""
    for th in [theme, *fallback]:
        pool = [c for c in THEMES.get(th, []) if c not in used_here]
        if pool:
            low = min(len(led.get(c, [])) for c in pool)
            return rnd.choice([c for c in pool if len(led.get(c, [])) == low])
    return rnd.choice([c for cs in THEMES.values() for c in cs if c not in used_here])

# main shot per line (+ sign-off). The second shot in each line comes from the same theme.
SHOTS = {
    "M21v": "alarm roadfog gymlow1 clock1 rainrun stairs2 sprintprep construct latework gym1 | tracknight".split(),
    "M22v": "dumbbell phonehome pushup2 roadsil rainmarathon stairs4 bag1 clock2 lift1 | runcity".split(),
    "M23v": "phoneman typing roadsunset dumbbell laptop bag2 mtnmist gears hurdle | bench".split(),
    "M24v": "lift2 phonehand phonesad pushup1 latework citynight skyconstruct watch runbridge | gymlow1".split(),
    "M25v": "phonehand phonesad construct2 laptop phoneman nighttraffic runroad clock1 gym1 | pushup3".split(),
    "M26v": "melb alarmphone nighttraffic barbell stairs1 roadfog mtnsnow clock2 bench | stairs3".split(),
}


KEYWORDS = [
    ("phone", "phone scroll screen scrolling instagram tiktok"),
    ("time", "clock alarm o'clock morning"),
    ("work", "work job boss skill learn build building shift side plan laptop business"),
    ("road", "nobody alone road walk path silence quiet coming"),
    ("city", "rent bills money landlord city robbed bank"),
    ("run", "run step steps move go up climb stairs chase start"),
]


def auto_shots(spec, key):
    """Pick a main clip per line from its words (theme), rotating so no clip repeats in a video."""
    rnd = random.Random(key + "-auto")
    led = ledger()
    used, out = set(), []
    for i, sc in enumerate(spec["scenes"]):
        words = " ".join([sc.get("text", ""), " ".join(sc.get("lines", [])), sc.get("say", ""), sc.get("off", ""), sc.get("on", "")]).lower()
        theme = sc.get("theme") or ("time" if sc["type"] == "clock" else None) or next((t for t, kw in KEYWORDS if any(k in words.split() or k in words for k in kw.split())), "gym" if i % 2 == 0 else "run")
        if sc["type"] == "punch" and theme in ("city", "road", "time"): theme = "gym"
        c = pick(theme, used, rnd, led); used.add(c); out.append(c)
    so = pick("sport" if spec.get("signoff") == "lesson" else "gym", used, rnd, led)
    return out + ["|", so]


def sh(cmd):
    subprocess.run(cmd, check=True)


def probe(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())


def font(sz):
    return ImageFont.truetype(FONT, sz)


def wrap(words, f, maxw):
    lines, cur = [], []
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    for w in words:
        t = " ".join(cur + [w])
        if cur and d.textlength(t, font=f) > maxw:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur: lines.append(cur)
    return lines


def text_png(path, rows, size=150, y_center=880, full=None):
    """rows: list of (text, style) with style 'white' | 'yellowbox' | 'strike' | 'yellow'.
    full: optional full text per row, so a partly revealed line keeps its final position."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = font(size)
    lh = int(size * 1.18)
    y = y_center - lh * len(rows) // 2
    for r, (text, style) in enumerate(rows):
        ref = full[r] if full else text
        x = (W - d.textlength(ref, font=f)) / 2
        tw = d.textlength(text, font=f)
        if not text:
            y += lh; continue
        if style == "yellowbox":
            d.rectangle([x - 22, y + size * 0.12, x + tw + 22, y + lh - size * 0.02], fill=YELLOW + (255,))
            d.text((x, y), text, font=f, fill=(10, 10, 10))
        else:
            fill = YELLOW if style == "yellow" else (255, 255, 255)
            d.text((x, y), text, font=f, fill=fill, stroke_width=9, stroke_fill=(0, 0, 0))
            if style == "strike":
                d.line([x - 10, y + lh * 0.55, x + tw + 10, y + lh * 0.48], fill=(230, 30, 30), width=18)
        y += lh
    img.save(path)


def captions(scene, dur, out, idx):
    """Returns list of (png, start, end) relative to scene start: words pop in one by one."""
    k = scene["type"]
    pngs = []
    if k == "toggles":
        off, on = scene.get("off", "Excuses").upper(), scene.get("on", "Action").upper()
        half = dur * 0.45
        p1 = f"{out}/t{idx}_a.png"; text_png(p1, [(off, "white")], 170)
        p2 = f"{out}/t{idx}_b.png"; text_png(p2, [(off, "strike")], 170)
        p3 = f"{out}/t{idx}_c.png"; text_png(p3, [(off, "strike"), (on, "yellowbox")], 170, 940)
        return [(p1, 0, half * 0.5), (p2, half * 0.5, half), (p3, half, dur)], [("hit", half * 0.5), ("boom", half)]
    raw = scene["lines"] if k == "paper" else scene.get("text", "").split("\n")
    size = 150 if k in ("punch", "picture") else 130
    f = font(size)
    lines = []
    for ln in raw:
        ws = ln.upper().split()
        best = wrap(ws, f, 960)
        if len(best) > 1 and min(len(l) for l in best) < 2:  # no lonely last word
            for w in range(920, 500, -40):
                alt = wrap(ws, f, w)
                if min(len(l) for l in alt) >= 2:
                    best = alt; break
        lines += best
    while max(ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(" ".join(l), font=f) for l in lines) > 1000:
        size -= 10; f = font(size)
    words = [w for l in lines for w in l]
    n = len(words)
    reveal = min(dur * 0.55, 0.22 * n + 0.1)
    step = reveal / max(n, 1)
    shown, sfx = [], []
    flat = [(li, w) for li, ln in enumerate(lines) for w in ln]
    for i in range(n):
        rows = []
        for li, ln in enumerate(lines):
            vis = [w for j, (lj, w) in enumerate(flat) if lj == li and j <= i]
            if not vis: continue
            last_line = li == len(lines) - 1
            style = "yellowbox" if (last_line and len(lines) > 1 and k != "clock") else ("yellow" if k == "clock" else "white")
            rows.append((" ".join(vis), style))
        # keep layout stable: pad with empty rows for lines not yet shown
        while len(rows) < len(lines): rows.append(("", "white"))
        p = f"{out}/t{idx}_{i}.png"; text_png(p, rows, size, full=[" ".join(l) for l in lines])
        st = i * step
        en = (i + 1) * step if i < n - 1 else dur
        shown.append((p, st, en))
    if k == "punch": sfx.append(("boom", 0.0))
    elif k == "clock": sfx += [("tick", t) for t in (0.0, 0.5, 1.0, 1.5) if t < dur]
    else: sfx.append(("hit", 0.0))
    return shown, sfx


_LUMA = {}
def luma(src):
    if src not in _LUMA:
        r = subprocess.run(["ffmpeg", "-v", "info", "-ss", "1", "-i", src, "-t", "4", "-vf", "fps=2,scale=270:480,signalstats,metadata=print:key=lavfi.signalstats.YAVG",
                            "-f", "null", "-"], capture_output=True, text=True).stderr
        v = [float(x.split("=")[1]) for x in r.split() if x.startswith("lavfi.signalstats.YAVG=")]
        _LUMA[src] = sum(v) / len(v) if v else 90.0
    return _LUMA[src]


def shot(src, start, length, out, punch_in=True, flash=False, shake=False):
    br = max(-0.08, min(0.22, (85 - luma(src)) / 255 * 0.9))
    z = ("min(1.12,1+0.12*t/%.3f)" % length) if punch_in else ("max(1,1.12-0.12*t/%.3f)" % length)  # clamp: a frame past `length` must not shrink below the crop
    vf = (f"scale=w='trunc({W}*({z})/2)*2':h='trunc({H}*({z})/2)*2':eval=frame:force_original_aspect_ratio=increase,"
          f"crop={W}:{H}:x='(iw-{W})/2+{'28*sin(70*t)*lt(t,0.22)' if shake else '0'}':y='(ih-{H})/2',"
          f"eq=contrast=1.15:saturation=0.75:brightness={br:.3f},vignette=PI/5,fps={FPS},setsar=1")
    if flash: vf += ",fade=t=in:st=0:d=0.14:color=white"
    sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.2f}", "-i", src, "-t", f"{length:.3f}", "-vf", vf,
        "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
        # same colour tags on every shot, or the final overlay pass re-inits mid-video and fails
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", out])


def main():
    spec_path, old_video, out, clips, key = sys.argv[1:6]
    spec = json.load(open(spec_path))
    os.makedirs(out, exist_ok=True)
    rnd = random.Random(key)
    led = ledger()
    lesson = spec.get("signoff") == "lesson"
    SIG = 3.16 if lesson else SIGNOFF_LEN
    D = probe(old_video)
    cuts = [float(c) for c in spec["cuts"]][:len(spec["scenes"])] + [D - SIG, D]
    mains = SHOTS.get(key) or auto_shots(spec, key)
    assert mains[-2] == "|" and len(mains) - 2 == len(spec["scenes"]), (len(mains), len(spec["scenes"]))
    mains = mains[:-2] + [mains[-1]]
    used = set(mains)
    clipdur = {}

    def cd(c):
        if c not in clipdur: clipdur[c] = probe(f"{clips}/{c}.mp4")
        return clipdur[c]

    pos = {}
    def take(c, length):
        dd = cd(c)
        s = pos.get(c, rnd.uniform(0, max(0.0, dd - length - 0.2) * 0.4))
        if s + length > dd - 0.1: s = rnd.uniform(0, max(0.0, dd - length - 0.1))
        pos[c] = s + length + 0.3
        return s

    seg_files, overlays, sfx = [], [], []
    scenes = spec["scenes"] + [{"type": "signoff"}]
    for i, sc in enumerate(scenes):
        t0, t1 = cuts[i], cuts[i + 1]
        dur = t1 - t0
        A = mains[i]
        B = pick(sc.get("theme") or THEME_OF[A], used, rnd, led); used.add(B)
        if sc["type"] == "signoff":
            C = pick("run", used, rnd, led); used.add(C)
            seq = [A, B, C, A, B, C]
            n = max(3, round(dur / 0.45))
        else:
            n = max(1, round(dur / 1.25))
            seq = [A if j % 2 == 0 else B for j in range(n)]
        bounds = [t0 + dur * j / n for j in range(n + 1)]
        for j in range(n):
            L = bounds[j + 1] - bounds[j]
            c = seq[j % len(seq)]
            f = f"{out}/s{i:02d}_{j}.mp4"
            big = sc["type"] in ("punch", "toggles", "signoff")
            shot(f"{clips}/{c}.mp4", take(c, L), L, f, punch_in=(j % 2 == 0), flash=(j == 0 and big), shake=(j == 0 and sc["type"] == "punch"))
            seg_files.append(f)
            if j > 0: sfx.append(("whoosh", bounds[j] - 0.12))
        if sc["type"] == "signoff":
            p1 = f"{out}/so_a.png"; text_png(p1, [("FOLLOW FOR MORE.", "white")], 130)
            p2 = f"{out}/so_b.png"; text_png(p2, [("FOLLOW FOR MORE.", "white"), ("LESSONS EVERY DAY." if lesson else "NOW MOVE.", "yellowbox")], 120 if lesson else 130)
            overlays += [(p1, t0, t0 + dur * 0.45), (p2, t0 + dur * 0.45, t1 + 1)]
            sfx += [("hit", t0), ("boom", t0 + dur * 0.45)]
        else:
            caps, s2 = captions(sc, dur, out, i)
            overlays += [(p, t0 + a, t0 + b) for p, a, b in caps]
            sfx += [(n_, t0 + a) for n_, a in s2]

    with open(f"{out}/list.txt", "w") as fh:
        fh.writelines(f"file '{os.path.basename(f)}'\n" for f in seg_files)
    silent = f"{out}/silent.mp4"
    sh(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{out}/list.txt", "-c", "copy", silent])

    # captions + progress bar
    inputs = ["-i", silent]
    for p, _, _ in overlays: inputs += ["-i", p]
    fc, last = [], "0:v"
    for k, (p, a, b) in enumerate(overlays, start=1):
        fc.append(f"[{last}][{k}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[v{k}]")
        last = f"v{k}"
    # progress bar as a sliding colour strip (drawbox with a t-based width fails to configure on ffmpeg 6.1)
    fc.append(f"color=c=0xFFD600:s={W}x12:r={FPS}:d={D:.3f}[bar]")
    fc.append(f"[{last}][bar]overlay=x='-w+w*t/{D:.3f}':y=0:eof_action=pass,trim=0:{D:.3f}[vout]")
    # audio: original track + sfx
    ain = ["-i", old_video]
    sfx = [(n_, max(0.0, t)) for n_, t in sfx if t < D - 0.05]
    for n_, _ in sfx: ain += ["-i", os.path.join(HERE, f"{n_}.wav")]
    base = 1 + len(overlays)
    vol = {"whoosh": 0.35, "hit": 0.55, "boom": 0.6, "tick": 0.35}
    for k, (n_, t) in enumerate(sfx):
        ms = int(t * 1000)
        fc.append(f"[{base + 1 + k}:a]volume={vol[n_]},adelay={ms}|{ms}[x{k}]")
    mix = "".join(f"[x{k}]" for k in range(len(sfx)))
    fc.append(f"[{base}:a]{mix}amix=inputs={len(sfx) + 1}:duration=first:normalize=0,alimiter=limit=0.95[aout]")
    vb = int(9.3 * 8192 / (D + 0.5) - 170)
    final = f"{out}/final.mp4"
    sh(["ffmpeg", "-v", "error", "-y", *inputs, *ain, "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
        "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-b:v", f"{vb}k", "-maxrate", f"{int(vb * 1.4)}k", "-bufsize", f"{vb * 2}k",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", final])
    sh(["ffmpeg", "-v", "error", "-y", "-ss", "0.9", "-i", final, "-frames:v", "1", "-q:v", "3", f"{out}/thumb.jpg"])
    # credits for the post description (Pexels asks for photographer credit)
    meta = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(os.path.join(HERE, "clips.tsv"))}
    used_clips = sorted({c for c in used})
    with open(f"{out}/credits.txt", "w") as fh:
        fh.write("Footage: Pexels - " + ", ".join(sorted({meta[c][2] for c in used_clips})) + "\n")
    led = ledger()
    for c in used:
        if key not in led.setdefault(c, []): led[c].append(key)
    json.dump(led, open(LEDGER, "w"), indent=0, sort_keys=True)
    print(final, round(probe(final), 1), "shots", len(seg_files), "sfx", len(sfx))


if __name__ == "__main__":
    main()
