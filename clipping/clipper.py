"""Cut a vertical 9:16 clip from a long landscape video, with big word-by-word captions and a hook line.

usage:
  python3 clipper.py SOURCE.mp4 START END OUT.mp4 --words words.json [--hook "THE HOOK"] [--mode blur|crop] [--x 0.5]

- START/END in seconds (or mm:ss) in the source video.
- words.json = word timings for the SOURCE (ElevenLabs speech-to-text format:
  [{"text","type":"word","start","end"}, ...]). Get it once per source video with ElevenLabs transcribe.
- --mode blur (default): whole frame in the middle, blurred copy fills the background. Safe for 2-person shots.
- --mode crop: fills the screen, cut around --x (0 = left edge, 1 = right edge). Best for one speaker.
- Captions: 3 words at a time, white with a black outline, the word being said in yellow.
- Hook: big text at the top for the first 3 seconds (optional).
"""
import argparse, json, os, re, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")
W, H = 1080, 1920

def tsec(s):
    if ":" in str(s):
        m, x = str(s).split(":"); return int(m) * 60 + float(x)
    return float(s)

def ass_time(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def clean(w):
    return re.sub(r"\s+", " ", w).strip()

def build_ass(words, start, end, hook, path):
    ws = [w for w in words if w.get("type", "word") == "word" and not re.match(r"^\[.*\]?$|^.*\]$", w["text"].strip())
          and w["end"] > start and w["start"] < end]
    lines = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: Cap,Anton,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,7,3,2,60,60,560,1",
        "Style: Hook,Anton,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&HA0000000,0,0,0,0,100,100,1,0,3,18,0,8,70,70,230,1",
        "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    if hook:
        lines.append(f"Dialogue: 1,{ass_time(0)},{ass_time(3.0)},Hook,,0,0,0,,{hook.upper()}")
    for g in range(0, len(ws), 3):
        grp = ws[g:g + 3]
        for k, w in enumerate(grp):
            a = w["start"] - start
            b = (grp[k + 1]["start"] if k + 1 < len(grp) else min(w["end"] + 0.25, (ws[g + 3]["start"] if g + 3 < len(ws) else w["end"] + 0.25))) - start
            txt = " ".join(("{\\c&H00E5FF&}" + clean(x["text"]).upper() + "{\\c&HFFFFFF&}") if j == k else clean(x["text"]).upper()
                           for j, x in enumerate(grp))
            lines.append(f"Dialogue: 0,{ass_time(a)},{ass_time(max(b, a + 0.05))},Cap,,0,0,0,,{txt}")
    open(path, "w").write("\n".join(lines) + "\n")
    return len(ws)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("start"); ap.add_argument("end"); ap.add_argument("out")
    ap.add_argument("--words", required=True); ap.add_argument("--hook", default="")
    ap.add_argument("--mode", default="blur", choices=["blur", "crop"]); ap.add_argument("--x", type=float, default=0.5)
    a = ap.parse_args()
    start, end = tsec(a.start), tsec(a.end)
    words = json.load(open(a.words))
    words = words["words"] if isinstance(words, dict) else words
    tmp = tempfile.mkdtemp()
    ass = os.path.join(tmp, "cap.ass")
    n = build_ass(words, start, end, a.hook, ass)
    if a.mode == "blur":
        vf = (f"[0:v]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:3,eq=brightness=-0.15[bg];"
              f"[b]scale={W}:-2[fg];[bg][fg]overlay=0:(H-h)/2,ass={ass}:fontsdir={FONT_DIR}[v]")
    else:
        vf = (f"[0:v]scale=-2:{H}[s];[s]crop={W}:{H}:'max(0,min(iw-{W},iw*{a.x}-{W}/2))':0,ass={ass}:fontsdir={FONT_DIR}[v]")
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(end - start), "-i", a.src,
           "-filter_complex", vf, "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
           "-movflags", "+faststart", a.out]
    subprocess.run(cmd, check=True)
    print(f"{a.out}  ({end - start:.1f}s, {n} caption words, mode {a.mode})")

if __name__ == "__main__":
    main()
