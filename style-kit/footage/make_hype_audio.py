"""Voice + hype sign-off + hype bed -> audio.m4a (same mix as voiced.py), for hype_footage.py.
usage: python3 make_hype_audio.py voice.mp3 out.m4a"""
import os, subprocess, sys
HL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "highlighter")
voice, out = sys.argv[1:3]
tmp = out + ".voice.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voice, "-i", os.path.join(HL, "signoff_hype.mp3"), "-filter_complex",
                "[0:a]aresample=44100,aformat=channel_layouts=mono,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse,apad=pad_dur=0.25[a];"
                "[1:a]aresample=44100,aformat=channel_layouts=mono[b];[a][b]concat=n=2:v=0:a=1[o]", "-map", "[o]", tmp], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-stream_loop", "-1", "-i", os.path.join(HL, "hype_bed.mp3"), "-filter_complex",
                "[1:a]volume=0.16[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                "-map", "[a]", "-c:a", "aac", "-b:a", "160k", out], check=True)
os.remove(tmp)
