# armscan.sh <workdir> <end seconds> : copies the code, adds a probe to the arm maths, lists elbows/wrists that jump in one frame
w=$1; end=$2; h=$(cd "$(dirname "$0")/.." && pwd); mkdir -p $w; rm -rf $w/src $w/tools; cp -r $h/src $h/tools $w/; for d in art bg node_modules; do [ -e $w/$d ] || ln -s $h/$d $w/$d; done
python3 - $w/src/rig.mjs <<'P'
import sys; p=sys.argv[1]; s=open(p).read(); a="    const far = d.side && i === 0, col = far"; assert a in s
open(p,'w').write(s.replace(a,"    globalThis.__A?.(d, i, lay, src, s, e, b, A, x); const far = d.side && i === 0, col = far",1))
P
cd $w; for i in 0 1 2 3; do node tools/armscan.mjs $((end*i/4)) $((end*(i+1)/4)) & done; wait
