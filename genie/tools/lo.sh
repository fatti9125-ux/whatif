#!/bin/bash
# usage: tools/lo.sh <outdir> <firstframe> <lastframe>   quick 960x540 motion check, two processes
cd "$(dirname "$0")/.."; mkdir -p $1; M=$(( ($2+$3)/2 ))
r(){ npx remotion render src/index.ts Genie $1 --scale=0.5 --frames=$2 --concurrency=2 --crf=20 --muted --log=error > $1.log 2>&1; }
r $1/p0.mp4 $2-$M & r $1/p1.mp4 $((M+1))-$3 & wait
printf "file p0.mp4\nfile p1.mp4\n" > $1/l.txt; ffmpeg -y -v error -f concat -safe 0 -i $1/l.txt -c copy $1/all.mp4; echo LO DONE; ls -la $1/all.mp4
