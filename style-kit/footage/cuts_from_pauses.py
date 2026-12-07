"""Scene cuts for a voiced short without word timings: length-based estimate per line, snapped to the nearest pause."""
import json,subprocess,sys,re
def gaps(mp3):
    r=subprocess.run(["ffmpeg","-v","info","-i",mp3,"-af","silencedetect=noise=-32dB:d=0.07","-f","null","-"],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",r)]; en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",r)]
    return [(s,e) for s,e in zip(st,en)]
def cuts(mp3,lines):
    G=gaps(mp3); dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mp3]))
    start=G[0][1] if G and G[0][0]<0.05 else 0.0
    end=G[-1][0] if G and G[-1][1]>dur-0.1 else dur
    L=[len(re.sub(r"\[.*?\]","",l).strip())+6 for l in lines]  # +6 ~ pause weight
    tot=sum(L); out=[0.0]; acc=0; prev=0.3
    inner=[(s,e) for s,e in G if s>start+0.2 and e<end-0.2]
    for k in range(len(lines)-1):
        acc+=L[k]; exp=start+(end-start)*acc/tot
        cand=[(abs((s+e)/2-exp),s,e) for s,e in inner if s>prev]
        if cand and min(cand)[0]<1.2:
            _,s,e=min(cand); c=e-0.08; prev=e
        else:
            c=exp; prev=exp
        out.append(round(max(0,c),2))
    return out,round(start,2),round(end,2)
# usage: python3 cuts_from_pauses.py specs/NAME.json voice.mp3   (lines = blank-line blocks of specs/NAME.voice.txt)
if __name__ == "__main__":
    n, mp3 = sys.argv[1], sys.argv[2]
    if True:
        s=json.load(open(f"{n}"))
        lines=open(f"{n[:-5]}.voice.txt").read().strip().split("\n\n")
        c,a,b=cuts(f"{mp3}",lines)
        print(n,a,b,c)
        s["cuts"]=c; json.dump(s,open(f"{n}","w"),indent=1,ensure_ascii=False)
