#!/usr/bin/env python3
"""Rich in Life long-form renderer (16:9, 1920x1080, 30 fps) for 2-3 minute YouTube videos.

usage: python3 longform.py spec.json voice.mp3 out_dir      (voice = ElevenLabs Oliver mp3)
       python3 longform.py spec.json - out_dir              (test render: silent track, timings estimated)

spec = {"slug", "title", "disclaimer", "beats": [{"say": "...", "card": {...}}, ...]}
card kinds:
  {"kind": "title", "text": "...", "sub": "..."}                    big opening/section title
  {"kind": "big", "text": "...", "sub": "...", "c": "green|red|yellow|white"}
  {"kind": "number", "value": "£1,000", "label": "...", "c": "green"}
  {"kind": "list", "title": "...", "items": ["...", "..."]}        items appear one by one
  {"kind": "versus", "a": ["label", "value"], "b": ["label", "value"]}
  {"kind": "question", "text": "...", "options": ["A", "B"]}
The spoken sign-off (assets/signoff_owen.mp3) and an end card are added after the last beat.
Beat lengths come from the voice: best fit of beat lengths to the pauses in the voice (see align).
Output: out_dir/final.mp4 (loudness-normalised to -14 LUFS) and out_dir/thumb.jpg.
"""
import json, os, re, subprocess, sys
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.path.dirname(HERE), "style-kit", "highlighter", "fonts")
W, H, FPS = 1920, 1080, 30
BG, BG2 = (9, 14, 28), (20, 30, 56)
COL = dict(white=(241, 245, 249), muted=(148, 163, 184), green=(34, 197, 94), red=(239, 68, 68), yellow=(250, 204, 21), card=(30, 43, 78))
_fc = {}


def font(name, size):
    k = (name, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(os.path.join(FONTS, name), size)
    return _fc[k]


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def probe(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())


_base = None


def base():
    global _base
    if _base is None:
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        for y in range(0, H, 6):
            k = y / H
            d.rectangle([0, y, W, y + 6], fill=tuple(int(BG2[i] * (1 - k) + BG[i] * k) for i in range(3)))
        d.text((80, 60), "RICH IN LIFE", font=font("Anton-Regular.ttf", 40), fill=COL["muted"])
        _base = im
    return _base.copy()


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def ctext(d, y, text, f, fill, alpha=1.0, maxw=1600, gap=1.15):
    if alpha <= 0.01:
        return y
    lines = wrap(d, text, f, maxw)
    lh = f.size * gap
    c = tuple(int(fill[i] * alpha + BG[i] * (1 - alpha)) for i in range(3))
    for l in lines:
        d.text((W / 2, y), l, font=f, fill=c, anchor="mm")
        y += lh
    return y


def draw_card(d, card, t, dur):
    k = card["kind"]
    a = ease(t / 0.4)
    big = font("Anton-Regular.ttf", 120)
    mid = font("DejaVuSans.ttf", 52)
    if k == "title":
        ctext(d, 440, card["text"].upper(), font("Anton-Regular.ttf", 140), COL["yellow"], a)
        if card.get("sub"):
            ctext(d, 640, card["sub"], mid, COL["white"], ease((t - 0.4) / 0.4))
    elif k == "big":
        y = ctext(d, 460 if card.get("sub") else 520, card["text"], big, COL[card.get("c", "white")], a)
        if card.get("sub"):
            ctext(d, y + 30, card["sub"], mid, COL["muted"], ease((t - 0.5) / 0.4))
    elif k == "number":
        ctext(d, 470, card["value"], font("Anton-Regular.ttf", 220), COL[card.get("c", "green")], a)
        ctext(d, 650, card.get("label", ""), mid, COL["white"], ease((t - 0.4) / 0.4))
    elif k == "list":
        ctext(d, 230, card["title"], font("Anton-Regular.ttf", 80), COL["yellow"], a)
        n = len(card["items"])
        for i, it in enumerate(card["items"]):
            s = 0.3 + i * max(0.6, (dur - 1.0) / max(n, 1))
            al = ease((t - s) / 0.35)
            if al <= 0.01:
                continue
            y = 360 + i * 115
            d.rounded_rectangle([360, y - 45, 1560, y + 45], radius=18, fill=tuple(int(COL["card"][j] * al + BG2[j] * (1 - al)) for j in range(3)))
            d.text((420, y), f"{i + 1}.", font=font("Anton-Regular.ttf", 56), fill=COL["green"], anchor="lm")
            d.text((500, y), it, font=font("DejaVuSans.ttf", 46), fill=COL["white"], anchor="lm")
    elif k == "versus":
        for j, (side, x, c) in enumerate([(card["a"], 560, "red"), (card["b"], 1360, "green")]):
            al = ease((t - 0.1 - j * 0.6) / 0.4)
            if al <= 0.01:
                continue
            d.rounded_rectangle([x - 330, 300, x + 330, 760], radius=28, fill=tuple(int(COL["card"][i] * al + BG2[i] * (1 - al)) for i in range(3)))
            d.text((x, 400), side[0], font=mid, fill=COL["muted"], anchor="mm")
            d.text((x, 560), side[1], font=font("Anton-Regular.ttf", 120), fill=COL[c], anchor="mm")
        d.text((W / 2, 530), "vs", font=font("Anton-Regular.ttf", 70), fill=COL["muted"], anchor="mm")
    elif k == "question":
        ctext(d, 300, card["text"], font("Anton-Regular.ttf", 96), COL["yellow"], a)
        for i, o in enumerate(card.get("options", [])):
            al = ease((t - 0.5 - i * 0.3) / 0.3)
            if al <= 0.01:
                continue
            n_opt = len(card["options"])
            gap = min(460, 1700 / n_opt)
            half = min(200, gap / 2 - 20)
            x = W / 2 + (i - (n_opt - 1) / 2) * gap
            d.rounded_rectangle([x - half, 560, x + half, 680], radius=24, fill=COL["card"])
            d.text((x, 620), o, font=mid, fill=COL["white"], anchor="mm")
        if t > 1.2:
            d.text((W / 2, 760), "Tell me in the comments", font=font("DejaVuSans.ttf", 40), fill=COL["muted"], anchor="mm")


def captions(d, say, t, dur):
    """Word-by-word caption at the bottom; the current word is highlighted. Timing spread by word length."""
    words = say.split()
    if not words:
        return
    tot = sum(len(w) + 1 for w in words)
    cum, cur = 0, 0
    for i, w in enumerate(words):
        if cum / tot * dur <= t:
            cur = i
        cum += len(w) + 1
    # show a window of up to 9 words around the current one
    s = max(0, cur - (cur % 9))
    chunk = words[s:s + 9]
    f = font("DejaVuSans.ttf", 46)
    x = W / 2 - d.textlength(" ".join(chunk), font=f) / 2
    y = 930
    for j, w in enumerate(chunk):
        wl = d.textlength(w, font=f)
        if s + j == cur:
            d.rounded_rectangle([x - 8, y - 34, x + wl + 8, y + 34], radius=8, fill=COL["yellow"])
            d.text((x, y), w, font=f, fill=(15, 15, 15), anchor="lm")
        else:
            d.text((x, y), w, font=f, fill=COL["white"], anchor="lm")
        x += wl + d.textlength(" ", font=f)


def endcard(d, t):
    ctext(d, 400, "RICH IN LIFE", font("Anton-Regular.ttf", 150), COL["green"], ease(t / 0.5))
    ctext(d, 560, "Lessons every day", font("DejaVuSans.ttf", 60), COL["white"], ease((t - 0.6) / 0.5))
    ctext(d, 660, "Keep learning. Stay smarter. Act accordingly.", font("DejaVuSans.ttf", 44), COL["muted"], ease((t - 1.4) / 0.5))
    if t > 2.0:
        d.rounded_rectangle([W / 2 - 200, 760, W / 2 + 200, 850], radius=45, fill=COL["red"])
        d.text((W / 2, 805), "SUBSCRIBE", font=font("Anton-Regular.ttf", 54), fill=COL["white"], anchor="mm")


SPEC, CUTS, TOTAL = None, None, None


def frame(T):
    im = base()
    d = ImageDraw.Draw(im)
    beats = SPEC["beats"]
    i = max(j for j in range(len(CUTS)) if CUTS[j] <= T)
    # progress bar
    d.rectangle([0, 0, int(W * min(1, T / TOTAL)), 8], fill=COL["green"])
    if i >= len(beats):
        endcard(d, T - CUTS[len(beats)])
    else:
        dur = CUTS[i + 1] - CUTS[i]
        draw_card(d, beats[i]["card"], T - CUTS[i], dur)
        captions(d, beats[i].get("cap", beats[i]["say"]), T - CUTS[i], dur)
        if SPEC.get("disclaimer"):
            d.text((W / 2, 1050), SPEC["disclaimer"], font=font("DejaVuSans.ttf", 26), fill=COL["muted"], anchor="mm")
    return im


def render_chunk(args):
    k, a, b, out = args
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for q in range(a, b):
        p.stdin.write(frame(q / FPS).tobytes())
    p.stdin.close()
    p.wait()
    return out


def align(says, pauses, L):
    """Pick the pause where each beat starts: best overall fit of beat lengths (characters + sentence pauses), preferring longer pauses."""
    w = [len(s) + 5 * len(re.findall(r"[.?!]", s)) for s in says]
    ex = [x / sum(w) * L for x in w]
    n = len(says)
    if len(pauses) < n - 1:
        return [round(sum(ex[:i]), 2) for i in range(n)]
    cost = lambda i, d: (d - ex[i]) ** 2 / ex[i]
    best = {-1: (0.0, [])}  # last pause used -> (cost, pauses chosen)
    for i in range(n - 1):
        nxt = {}
        for j, (m, plen) in enumerate(pauses):
            c = [(v + cost(i, m - (pauses[k][0] if k >= 0 else 0)) - 2 * plen, ch) for k, (v, ch) in best.items() if k < j]
            if c:
                v, ch = min(c)
                nxt[j] = (v, ch + [j])
        best = nxt
    _, ch = min((v + cost(n - 1, L - pauses[k][0]), ch) for k, (v, ch) in best.items())
    return [0.0] + [round(pauses[j][0], 2) for j in ch]


def timings(spec, voice, out):
    says = [b["say"] for b in spec["beats"]]
    so = os.path.join(os.path.dirname(HERE), "assets", "signoff_owen.mp3")
    if voice == "-":
        L = sum(len(s) for s in says) / 15.0  # ~15 characters a second
        full = os.path.join(out, "voice_full.wav")
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", str(L + 6), full])
        tot = sum(map(len, says)); cum = 0; cuts = [0.0]
        for s in says[:-1]:
            cum += len(s); cuts.append(round(cum / tot * L, 2))
        return full, cuts + [round(L, 2), round(L + 6, 2)]
    tr = os.path.join(out, "voice_trim.wav")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", voice, "-af", "areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse,apad=pad_dur=0.4", tr])
    full = os.path.join(out, "voice_full.wav")
    if os.path.exists(so):
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", tr, "-i", so, "-filter_complex",
                               "[0:a]aresample=44100,aformat=channel_layouts=mono[a];[1:a]aresample=44100,aformat=channel_layouts=mono[b];[a][b]concat=n=2:v=0:a=1[o]", "-map", "[o]", full])
    else:
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", tr, "-af", "apad=pad_dur=4", full])
    L, total = probe(tr), probe(full)
    log = subprocess.run(["ffmpeg", "-i", tr, "-af", "silencedetect=noise=-35dB:d=0.2", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    cuts = align(says, [((p + q) / 2, q - p) for p, q in zip(st, en)], L)
    for i, t in spec.get("cuts_fix", {}).items():  # hand-corrected beat starts, {beat index from 0: seconds}
        cuts[int(i)] = t
    assert cuts == sorted(cuts), "cuts_fix out of order"
    return full, cuts + [round(L, 2), round(max(total, L + 4), 2)]


def main():
    global SPEC, CUTS, TOTAL
    spec_path, voice, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    SPEC = json.load(open(spec_path))
    full, CUTS = timings(SPEC, voice, out)
    TOTAL = CUTS[-1]
    n = int(TOTAL * FPS)
    parts = max(2, os.cpu_count() or 2) * 2
    step = n // parts + 1
    jobs = [(k, k * step, min(n, (k + 1) * step), os.path.join(out, f"part{k:02d}.mp4")) for k in range(parts) if k * step < n]
    with Pool(min(len(jobs), os.cpu_count() or 2)) as p:
        files = p.map(render_chunk, jobs)
    with open(os.path.join(out, "parts.txt"), "w") as fh:
        fh.writelines(f"file '{os.path.basename(f)}'\n" for f in files)
    silent = os.path.join(out, "silent.mp4")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(out, "parts.txt"), "-c", "copy", silent])
    music = os.path.join(os.path.dirname(HERE), "style-kit", "highlighter", "highlighter_bed.mp3")
    final = os.path.join(out, "final.mp4")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", full, "-stream_loop", "-1", "-i", music, "-filter_complex",
                           "[2:a]volume=0.06[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", final])
    frame(min(2.0, CUTS[1] * 0.8)).save(os.path.join(out, "thumb.jpg"), quality=90)
    print(final, round(probe(final), 1), "cuts", CUTS)


if __name__ == "__main__":
    main()
