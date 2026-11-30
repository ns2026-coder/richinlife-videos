v=$1; a=$2; o=$3
ad=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$a"); vd=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v")
read pad tot < <(python3 -c "p=max(0,$ad+0.6-$vd);print(round(p,2),round($vd+p,2))")
timeout 150 ffmpeg -v error -y -i "$v" -i "$a" -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=$pad[v];[1:a]adelay=300|300,loudnorm=I=-14:TP=-1.5,apad=whole_dur=$tot[a]" -map "[v]" -map "[a]" -t $tot -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$o"
echo "$o a=$ad v=$vd -> $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$o")"
