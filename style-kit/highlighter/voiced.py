"""Voiced highlighter video (Rich in Life motivational, 61-70 s).

Same look as make.py (grainy paper, yellow marker, punch cards, toggles), timed to a voiceover,
with the spoken sign-off appended and the music bed underneath, optionally sped up (spec "speed", default 1.0).

usage: python3 voiced.py spec.json voice.mp3 signoff.mp3 out_dir
       python3 voiced.py spec.json - - out_dir   (SHORT: text + music only; each scene needs "seconds", no "say")
spec: {"scenes": [{"type": "paper"|"punch"|"toggles"|"clock"|"picture" (pic: arms|summit|stairs|road, text: "LINE\\nLINE"), "say": "...", <make.py fields>}, ...],
       "tracks" = split track (left: "Plan loop", right: "One done"; keep labels under ~11 characters)
       "disclaimer": ""   (optional; "" hides the bottom line for life/motivation videos),
       "music": 0.16      (optional; music volume under the voice)}
Each scene's "say" is the voice text for it; scene lengths come from pauses in the voice.
The sign-off scene (paper card with the sign-off lines) is added automatically at the end.
Writes out_dir/final.mp4 (post this) and out_dir/thumb.jpg.
"""
import os, sys, re, json, subprocess
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make  # noqa: E402

SIGN_LINES = ["Follow for lessons", "every day.", "Keep learning.", "Stay smarter.", "Act accordingly."]
SPEED = 1.0  # spec "speed" overrides; Dan already talks fast


# ---- pictures: original silhouettes drawn in code (no stock images, no logos) ----
from PIL import Image, ImageDraw, ImageFont
import math
import numpy as np

def _spot():
    W, H = make.W, make.H
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x - W / 2) / (W * 0.8)) ** 2 + ((y - H * 0.45) / (H * 0.5)) ** 2)
    base = np.clip(1.02 - 0.8 * d ** 2.3, 0.06, 1)[..., None] * np.array([1, 1, 1])
    return Image.fromarray((base * 255).astype(np.uint8))

def _limb(d, a, b, w, c):
    d.line([a, b], fill=c, width=int(w))
    for p in (a, b):
        d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=c)

def person(d, x, y, h, pose="arms", c=(10, 10, 10), step=0.0):
    """Feet at (x, y), height h. pose: arms (arms raised), stand, walk, climb."""
    hr = h * 0.075; neck = (x, y - h * 0.80); hip = (x, y - h * 0.47)
    d.ellipse([x - hr, y - h * 0.80 - 2.1 * hr, x + hr, y - h * 0.80 - 0.1 * hr], fill=c)
    sw, hw = h * 0.13, h * 0.08
    d.polygon([(x - sw, y - h * 0.77), (x + sw, y - h * 0.77), (x + hw, y - h * 0.47), (x - hw, y - h * 0.47)], fill=c)
    lw = h * 0.075; aw = h * 0.055
    sh_l, sh_r = (x - sw * 0.9, y - h * 0.75), (x + sw * 0.9, y - h * 0.75)
    if pose == "wide":  # arms stretched out to the sides, a bit up
        _limb(d, sh_l, (x - h * 0.30, y - h * 0.86), aw, c); _limb(d, (x - h * 0.30, y - h * 0.86), (x - h * 0.52, y - h * 0.94), aw * 0.9, c)
        _limb(d, sh_r, (x + h * 0.30, y - h * 0.86), aw, c); _limb(d, (x + h * 0.30, y - h * 0.86), (x + h * 0.52, y - h * 0.94), aw * 0.9, c)
        _limb(d, (x - hw * .6, hip[1]), (x - h * 0.12, y), lw * 1.15, c); _limb(d, (x + hw * .6, hip[1]), (x + h * 0.12, y), lw * 1.15, c)
    elif pose == "arms":
        _limb(d, sh_l, (x - h * 0.36, y - h * 1.08), aw, c); _limb(d, sh_r, (x + h * 0.36, y - h * 1.08), aw, c)
        _limb(d, (x - hw * .6, hip[1]), (x - h * 0.16, y), lw, c); _limb(d, (x + hw * .6, hip[1]), (x + h * 0.16, y), lw, c)
    elif pose == "stand":
        _limb(d, sh_l, (x - h * 0.2, y - h * 0.45), aw, c); _limb(d, sh_r, (x + h * 0.2, y - h * 0.45), aw, c)
        _limb(d, (x - hw * .6, hip[1]), (x - h * 0.08, y), lw, c); _limb(d, (x + hw * .6, hip[1]), (x + h * 0.08, y), lw, c)
    else:  # walk / climb
        s = math.sin(step * math.pi * 2) * (0.22 if pose == "walk" else 0.12)
        lift = h * 0.12 if pose == "climb" else 0
        _limb(d, sh_l, (x - h * 0.22 - h * s, y - h * 0.5), aw, c); _limb(d, sh_r, (x + h * 0.22 + h * s, y - h * 0.5), aw, c)
        _limb(d, (x, hip[1]), (x + h * s * 1.2, y - (lift if s > 0 else 0)), lw, c)
        _limb(d, (x, hip[1]), (x - h * s * 1.2, y - (lift if s <= 0 else 0)), lw, c)

def scene_picture(pic, text, dur):
    """White spotlight, black silhouette, bold text. pic: arms | summit | stairs | road."""
    W, H = make.W, make.H
    base = _spot()
    f = ImageFont.truetype(make.ANTON, 120)
    lines = text.split("\n") if text else []
    def draw(i, t):
        S = 2
        img = base.resize((W * S, H * S))
        d = ImageDraw.Draw(img)
        K = (10, 10, 10)
        e = make.ease(t / 0.5)
        if pic == "wide":
            person(d, W * S / 2, H * S * (0.78 if SQUARE else 0.9), H * S * (0.30 if SQUARE else 0.36) * (0.96 + 0.04 * e), "wide", K)
        elif pic == "arms":
            person(d, W * S / 2, H * S * (0.76 if SQUARE else 0.86), H * S * (0.24 if SQUARE else 0.30) * (0.94 + 0.06 * e), "arms", K)
        elif pic == "summit":
            d.polygon([(-50, H * S), (W * S * 0.55, H * S * 0.62), (W * S + 50, H * S)], fill=K)
            d.polygon([(W * S * 0.2, H * S), (W * S * 0.8, H * S * 0.74), (W * S + 50, H * S)], fill=(40, 40, 40))
            person(d, W * S * 0.55, H * S * 0.622, H * S * 0.09, "arms", K)
        elif pic == "stairs":
            n = 7; sw_, shh = W * S / n, H * S * 0.05
            for k in range(n):
                d.rectangle([k * sw_, H * S - (k + 1) * shh - H * S * 0.08, W * S, H * S], fill=K)
            pos = min(n - 1.0, 1 + t / max(dur, 0.1) * (n - 3))
            k = int(pos)
            person(d, (k + 0.5) * sw_, H * S - (k + 1) * shh - H * S * 0.08, H * S * 0.14, "climb", K, step=t * 1.2)
        elif pic == "doors":  # two doors (ChatGPT/Claude visual test, Jan 2027): left shut, right opens; the figure walks to the right one
            fy = H * S * (0.80 if SQUARE else 0.88)
            dw, dh = W * S * 0.24, H * S * (0.30 if SQUARE else 0.34)
            d.rectangle([0, fy, W * S, H * S], fill=(40, 40, 40))
            for cx, opened in ((W * S * 0.28, False), (W * S * 0.72, True)):
                x0, x1, y0 = cx - dw / 2, cx + dw / 2, fy - dh
                d.rectangle([x0 - 22, y0 - 22, x1 + 22, fy], fill=K)
                if opened:
                    o = make.ease((t - 0.3) / 1.2)
                    d.rectangle([x0, y0, x1, fy], fill=(250, 246, 225))
                    d.polygon([(x0, y0), (x0 + dw * (1 - 0.75 * o), y0 + dh * 0.06 * o), (x0 + dw * (1 - 0.75 * o), fy - dh * 0.06 * o), (x0, fy)], fill=(60, 60, 60))
                else:
                    d.rectangle([x0, y0, x1, fy], fill=(55, 55, 55))
                    d.ellipse([x1 - dw * 0.16, y0 + dh * 0.5, x1 - dw * 0.08, y0 + dh * 0.5 + dw * 0.08], fill=(150, 150, 150))
            px = W * S * (0.5 + 0.18 * make.ease(t / max(dur, 0.1)))
            person(d, px, fy, dh * 0.62, "walk", K, step=t * 1.3)
        elif pic == "road":
            hz = H * S * 0.6
            d.polygon([(W * S * 0.47, hz), (W * S * 0.53, hz), (W * S * 0.95, H * S), (W * S * 0.05, H * S)], fill=K)
            d.rectangle([0, hz, W * S, hz + 6], fill=K)
            person(d, W * S / 2, H * S * 0.80 - t * 40, H * S * 0.12, "walk", (235, 235, 230), step=t * 1.4)
        img = img.resize((W, H), Image.LANCZOS)
        if lines:
            dr = ImageDraw.Draw(img)
            p = make.ease((t - 0.15) / 0.3)
            for li, ln in enumerate(lines if p > 0.02 else []):
                tw = dr.textlength(ln, font=f)
                dr.text(((W - tw) / 2, (500 if SQUARE else 260) + li * 140 - (1 - p) * 30), ln, font=f, fill=(12, 12, 12))
        return img
    return draw, dur


def scene_tracks(dur, left="Plan loop", right="One done"):
    """Split track (idea: ChatGPT, 14 Dec 2026): the left dot keeps looping back to the start, the right one only moves forward."""
    W, H = make.W, make.H
    f = ImageFont.truetype(make.SANS, 52)
    RED, GREEN, GREY = (214, 69, 61), (52, 199, 89), (70, 70, 74)
    top, bot = H // 2 - 300, H // 2 + 300
    def draw(i, t):
        S = 2
        img = Image.new("RGB", (W * S, H * S), (8, 8, 8))
        d = ImageDraw.Draw(img)
        lx, rx, r = W * S * 0.28, W * S * 0.72, 120 * S
        y0, y1 = (top + 110) * S, bot * S
        d.rounded_rectangle([lx - r, y0, lx + r, y1], radius=r, outline=GREY, width=22 * S)
        d.line([rx, y0, rx, y1], fill=GREY, width=22 * S)
        # left: round and round, about one lap a second
        a = t * 2 * math.pi * 0.9
        sx, sy = math.cos(a), math.sin(a)
        straight = (y1 - y0) / 2 - r
        cx, cy = lx + (r - 11 * S) * sx, (y0 + y1) / 2 + (r - 11 * S) * sy + straight * max(-1, min(1, sy * 1.6))
        d.ellipse([cx - 34 * S, cy - 34 * S, cx + 34 * S, cy + 34 * S], fill=RED)
        # right: one push, bottom to top, and it stays there
        p = make.ease((t - 0.5) / max(dur - 1.2, 0.4))
        ry = y1 - (y1 - y0) * p
        d.line([rx, y1, rx, ry], fill=GREEN, width=22 * S)
        d.ellipse([rx - 34 * S, ry - 34 * S, rx + 34 * S, ry + 34 * S], fill=GREEN)
        if p > 0.98:
            d.line([(rx - 17 * S, ry), (rx - 4 * S, ry + 14 * S), (rx + 18 * S, ry - 13 * S)], fill=(255, 255, 255), width=8 * S, joint="curve")
        img = img.resize((W, H), Image.LANCZOS)
        dr = ImageDraw.Draw(img)
        for x, lab in ((W * 0.28, left), (W * 0.72, right)):
            dr.text((x - dr.textlength(lab, font=f) / 2, top - 40), lab, font=f, fill=(225, 225, 225))
        return img
    return draw, dur


SQUARE = False   # spec "frame": "square" -> square panel in the middle, black above and below (like Norman's reference clip)
WHIP = 0.14      # seconds of sideways motion blur at the end of each scene


def whip(scene):
    draw, dur = scene
    def d2(i, t):
        img = draw(i, t)
        k = (t - (dur - WHIP)) / WHIP
        if k > 0:
            from PIL import Image as _I
            f = max(2, int(1 + 22 * k))
            W, H = img.size
            img = img.resize((max(8, W // f), H), _I.BILINEAR).resize((W, H), _I.BILINEAR)
        return img
    return d2, dur


def probe(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())


def audio(spec, voice, signoff, out):
    tr = os.path.join(out, "voice_trim.wav")
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", voice, "-af",
                           "areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse,apad=pad_dur=0.25", tr])
    full = os.path.join(out, "voice_full.wav")
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", tr, "-i", signoff, "-filter_complex",
                           "[0:a]aresample=44100,aformat=channel_layouts=mono[a];[1:a]aresample=44100,aformat=channel_layouts=mono[b];"
                           "[a][b]concat=n=2:v=0:a=1[o]", "-map", "[o]", full])
    L, total = probe(tr), probe(full)
    log = subprocess.run(["ffmpeg", "-i", tr, "-af", "silencedetect=noise=-35dB:d=0.18", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    mids = [(a + b) / 2 for a, b in zip(st, en)]
    says = [s["say"] for s in spec["scenes"]]
    tot = sum(map(len, says)); cum = 0; cuts = [0.0]
    for s in says[:-1]:
        cum += len(s); g = cum / tot * L
        m = min(mids, key=lambda x: abs(x - g)) if mids else g
        cuts.append(round(max(m if abs(m - g) < 2.0 else g, cuts[-1] + 1.0), 2))
    if spec.get("cuts"):  # exact scene starts (e.g. from ElevenLabs word timings) beat pause-guessing
        cuts = [float(c) for c in spec["cuts"]][:len(says)]
    cuts += [round(L, 2), round(total, 2)]
    return full, cuts


def build(spec, cuts):
    scenes = []
    for i, s in enumerate(spec["scenes"]):
        dur = cuts[i + 1] - cuts[i]
        k = s["type"]
        if k == "paper":
            nw = sum(len(l.split()) for l in s["lines"])
            pw = s.get("per_word", min(0.32, max(0.12, dur * 0.6 / max(nw, 1))))
            scenes.append(make.scene_paper(s["lines"], dur, per_word=pw, size=s.get("size", 96 if SQUARE else 78)))
        elif k == "punch":
            scenes.append(make.scene_punch(s["text"], dur))
        elif k == "toggles":
            scenes.append(make.scene_toggles(dur, s.get("off", "Motivation"), s.get("on", "Discipline")))
        elif k == "clock":
            scenes.append(make.scene_clock(dur, s.get("text", "If not now, when?")))
        elif k == "tracks":
            scenes.append(scene_tracks(dur, s.get("left", "Plan loop"), s.get("right", "One done")))
        elif k == "picture":
            scenes.append(scene_picture(s.get("pic", "arms"), s.get("text", ""), dur))
        else:
            raise ValueError(k)
    sd = cuts[-1] - cuts[-2] + 0.3
    sl = spec.get("sign_lines", SIGN_LINES)  # hype videos: e.g. ["Follow for more.", "Now move."]
    nw = max(sum(len(l.split()) for l in sl), 1)
    scenes.append(make.scene_paper(sl, sd, per_word=min(0.5, sd * 0.75 / nw), size=72 if len(sl) > 3 else 96))
    return scenes


def render_one(i):
    make.render(i)


if __name__ == "__main__":
    spec_path, voice, signoff, out = sys.argv[1:5]
    spec = json.load(open(spec_path))
    os.makedirs(out, exist_ok=True)
    make.OUT = out
    make.DISCLAIMER = spec.get("disclaimer", "")
    SQUARE = spec.get("frame") == "square"
    SPEED = spec.get("speed", SPEED)
    short = voice == "-"
    if short:  # text + music only: scene lengths from "seconds", outro card at the end
        cuts = [0.0]
        for sc in spec["scenes"]:
            cuts.append(round(cuts[-1] + sc["seconds"], 2))
        cuts.append(round(cuts[-1] + spec.get("outro_seconds", 2.6), 2))
        full = None
        make.SCENES[:] = build(spec, cuts)[:-1] + [make.scene_outro(cuts[-1] - cuts[-2])]
    else:
        full, cuts = audio(spec, voice, signoff, out)
        make.SCENES[:] = build(spec, cuts)
    make.SCENES[:] = [whip(x) for x in make.SCENES[:-1]] + make.SCENES[-1:]
    with Pool(min(6, os.cpu_count() or 2)) as p:
        p.map(render_one, range(len(make.SCENES)))
    with open(os.path.join(out, "list.txt"), "w") as fh:
        fh.writelines(f"file 's{i}.mp4'\n" for i in range(len(make.SCENES)))
    silent = os.path.join(out, "silent.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(out, "list.txt"), "-c", "copy", silent], check=True)
    music = os.path.join(os.path.dirname(os.path.abspath(__file__)), spec.get("music_file", "hype_bed.mp3"))
    vol = spec.get("music", 0.16)
    SQ = "crop=1080:1100:0:410,pad=1080:1920:0:410:black," if SQUARE else ""
    # keep the file under ~9.5 MB so it can go through the GitHub web upload (10 MB limit per upload call)
    vb = int(9.3 * 8192 / (cuts[-1] / SPEED + 0.5) - 170)
    final = os.path.join(out, "final.mp4")
    if short:
        full = os.path.join(out, "silence.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", str(cuts[-1]), full], check=True)
        vol = spec.get("music", 1.0)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", full, "-stream_loop", "-1", "-i", music, "-filter_complex",
                    f"[2:a]volume={vol}[m];[1:a][m]amix=inputs=2:duration=first:normalize=0[a];"
                    f"[0:v]{SQ}setpts=PTS/{SPEED}[v];[a]atempo={SPEED},loudnorm=I=-14:TP=-1.5:LRA=11[a2]",
                    "-map", "[v]", "-map", "[a2]", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-b:v", f"{vb}k", "-maxrate", f"{int(vb*1.4)}k", "-bufsize", f"{vb*2}k",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", final], check=True)
    th = os.path.join(out, "thumb.jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(spec.get("thumb_at", 1.2)), "-i", final, "-frames:v", "1", "-q:v", "3", th], check=True)
    print(final, round(probe(final), 1), "cuts", cuts)
