#!/bin/bash
# usage: tools/render4k.sh <tmpdir> <out.mp4> [frames]   renders 4K in chunks (two at a time, finished chunks are kept and skipped on a re-run), joins, adds the soundtrack
T=$1; O=$2; N=${3:-9720}; C=600; mkdir -p $T; cd "$(dirname "$0")/.."
[ -d $T/site ] || npx remotion bundle src/index.ts --out-dir=$T/site --log=error > $T/bundle.log 2>&1
work(){ for ((a=$1*C; a<N; a+=2*C)); do b=$((a+C-1)); [ $b -ge $N ] && b=$((N-1)); f=$T/c$(printf %05d $a); [ -f $f.mp4 ] && continue
  for try in 1 2 3; do npx remotion render $T/site Genie $f.part.mp4 --scale=2 --frames=$a-$b --concurrency=2 --crf=17 --x264-preset=fast --pixel-format=yuv420p --color-space=bt709 --muted --timeout=120000 --log=error > $f.log 2>&1 && mv $f.part.mp4 $f.mp4 && echo "$(date +%T) $a" && break; done; done; }
work 0 & work 1 & wait
ls $T/c?????.mp4 | sed "s#^#file '#;s#\$#'#" > $T/l.txt; [ $(wc -l < $T/l.txt) -eq $(( (N+C-1)/C )) ] || { echo MISSING CHUNKS; exit 1; }
ffmpeg -y -v error -f concat -safe 0 -i $T/l.txt -i public/audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart -shortest $O && echo DONE && ls -la $O
