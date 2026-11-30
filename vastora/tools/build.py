import subprocess, sys, json, os
FONT="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
SRC="/mnt/user-data/uploads/Vastora/Week 1 Ads /GameBoy IPhone Case/"
W,H=1080,1920
def esc(t): return t.replace("\\","\\\\").replace(":","\\:").replace("'","\u2019").replace("%","\\%")
def seg(i,f,ss,ee,bands,lines,ty,end=False):
    out=f"/home/claude/edits/seg{i}.mp4"
    fc=f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps=30[b0];"
    cur="b0"
    for k,(a,b) in enumerate(bands):
        y=int(a*H); h=int((b-a)*H)
        fc+=f"[{cur}]split[m{k}][c{k}];[c{k}]crop={W}:{h}:0:{y},boxblur=28:3[bl{k}];[m{k}][bl{k}]overlay=0:{y}[o{k}];"
        cur=f"o{k}"
    dt=[]
    for n,l in enumerate(lines):
        y=int(ty*H)+n*95
        dt.append(f"drawtext=fontfile={FONT}:text='{esc(l)}':fontsize=62:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=18:expansion=none:x=(w-text_w)/2:y={y}")
    if end:
        dt.append(f"drawtext=fontfile={FONT}:text='Order now at':fontsize=54:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=16:expansion=none:x=(w-text_w)/2:y={int(0.74*H)}")
        dt.append(f"drawtext=fontfile={FONT}:text='hellovastora.com':fontsize=72:fontcolor=black:box=1:boxcolor=white@0.95:boxborderw=22:expansion=none:x=(w-text_w)/2:y={int(0.79*H)}")
    else:
        dt.append(f"drawtext=fontfile={FONT}:text='hellovastora.com':fontsize=40:fontcolor=white:box=1:boxcolor=black@0.45:boxborderw=12:expansion=none:x=(w-text_w)/2:y={int(0.89*H)}")
    fc+=f"[{cur}]"+",".join(dt)+"[v]" if dt else f"[{cur}]null[v]"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(ss),"-to",str(ee),"-i",(f if f.startswith("/") else SRC+f),"-filter_complex",fc,"-map","[v]","-an","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p",out],check=True)
    return out
def build(name,segs):
    outs=[seg(f"{name}_{i}",*s) for i,s in enumerate(segs)]
    lst=f"/home/claude/edits/{name}.txt"
    open(lst,"w").write("".join(f"file '{o}'\n" for o in outs))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy","-movflags","+faststart",f"/home/claude/edits/{name}.mp4"],check=True)
    for o in outs: os.remove(o)
