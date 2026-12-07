"""Voice + hype sign-off + hype bed -> audio.m4a (same mix as voiced.py), for hype_footage.py.
usage: python3 make_hype_audio.py voice.mp3 out.m4a [hype|lesson]
hype = Dan's "Follow for more. Now move." + hype bed; lesson = Owen's "Follow for more. Lessons every day." + calm bed."""
import os, subprocess, sys
HL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "highlighter")
voice, out = sys.argv[1:3]
kind = sys.argv[3] if len(sys.argv) > 3 else "hype"
HERE = os.path.dirname(os.path.abspath(__file__))
SIGNOFF = os.path.join(HL, "signoff_hype.mp3") if kind == "hype" else os.path.join(HERE, "signoff_lesson.mp3")
BED, BEDVOL = (os.path.join(HL, "hype_bed.mp3"), 0.16) if kind == "hype" else (os.path.join(HL, "highlighter_bed.mp3"), 0.12)
tmp = out + ".voice.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voice, "-i", SIGNOFF, "-filter_complex",
                "[0:a]aresample=44100,aformat=channel_layouts=mono,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse,apad=pad_dur=0.25[a];"
                "[1:a]aresample=44100,aformat=channel_layouts=mono[b];[a][b]concat=n=2:v=0:a=1[o]", "-map", "[o]", tmp], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-stream_loop", "-1", "-i", BED, "-filter_complex",
                f"[1:a]volume={BEDVOL}[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                "-map", "[a]", "-c:a", "aac", "-b:a", "160k", out], check=True)
os.remove(tmp)
