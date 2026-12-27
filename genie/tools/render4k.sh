#!/bin/bash
# usage: tools/render4k.sh <tmpdir> <out.mp4>   renders in two halves, joins, adds the soundtrack
set -e; T=$1; O=$2; mkdir -p $T; cd "$(dirname "$0")/.."
r(){ npx remotion render src/index.ts Genie $T/p$1.mp4 --scale=2 --frames=$2 --concurrency=2 --crf=17 --x264-preset=fast --pixel-format=yuv420p --color-space=bt709 --muted --log=error > $T/p$1.log 2>&1; }
r 1 0-1082 & A=$!; r 2 1083-2165 & B=$!; wait $A; wait $B
printf "file p1.mp4\nfile p2.mp4\n" > $T/l.txt
ffmpeg -y -v error -f concat -safe 0 -i $T/l.txt -i public/audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart -shortest $O; echo DONE; ls -la $O
