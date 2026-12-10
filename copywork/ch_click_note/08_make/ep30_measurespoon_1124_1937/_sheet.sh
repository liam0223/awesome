# usage: _sheet.sh <video> <out.jpg> [fps] [cols] [start] [len]
f="$1"; o="$2"; fps="${3:-1}"; cols="${4:-11}"; ss="${5:-0}"; len="${6:-60}"
n=$(python -c "import math;print(max(1,math.ceil($len*$fps/$cols)))")
ffmpeg -v error -y -ss "$ss" -t "$len" -i "$f" -vf "fps=$fps,scale=${W:-150}:-1,drawtext=fontfile='C\:/Windows/Fonts/arial.ttf':text='%{eif\:t+$ss\:d}.%{eif\:mod((t+$ss)*10\,10)\:d}':x=4:y=4:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=${cols}x${n}" -frames:v 1 "$o"
