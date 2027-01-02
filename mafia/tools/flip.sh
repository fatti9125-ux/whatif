# flip.sh <film.mp4> <outdir> [step s] : contact sheets of the finished pictures, 10 x 9 each, time order
f=$1; o=$2; s=${3:-1.5}; mkdir -p $o; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); n=$(python3 -c "import math;print(math.ceil($d/($s*90)))")
for i in $(seq 0 $((n-1))); do a=$(python3 -c "print($i*90*$s)"); echo "$i $a"; done | xargs -P 4 -L 1 sh -c 'ffmpeg -y -v error -ss $1 -i '$f' -vf "fps=1/'$s':round=up,scale=240:-1,tile=10x9" -frames:v 1 -q:v 4 '$o'/f$0.jpg'; echo $n sheets
