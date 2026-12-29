# render.sh <dir> <width> <crf> <frames> <chunk> <jobs> : resumable; finished chunks are kept
d=$1; mkdir -p $d; for f in $(seq 0 $5 $(($4-1))); do e=$((f+$5)); [ $e -gt $4 ] && e=$4; n=$(printf %05d $f); [ -s $d/$n.mp4 ] || echo "$f $e $n"; done | xargs -P $6 -L 1 sh -c 'node tools/render.mjs '$d'/tmp_$2.mp4 '$2' '$3' $0 $1 && mv '$d'/tmp_$2.mp4 '$d'/$2.mp4'
ls $d/[0-9]*.mp4 | sed "s|.*/|file '|;s|\$|'|" > $d/l.txt; ffmpeg -y -v error -f concat -safe 0 -i $d/l.txt -c copy $d/all.mp4 && ffprobe -v error -count_packets -show_entries stream=nb_read_packets,width -of csv=p=0 $d/all.mp4
