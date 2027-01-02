# blinks.sh <workdir> : characters that are on screen for over 1.2 s in a row without blinking (shot, name, from, to)
w=$1; h=$(cd "$(dirname "$0")/.." && pwd); mkdir -p $w; rm -rf $w/src $w/tools; cp -r $h/src $h/tools $w/; for d in art bg node_modules; do [ -e $w/$d ] || ln -s $h/$d $w/$d; done
python3 - $w/src/rig.mjs <<'P'
import sys; p=sys.argv[1]; s=open(p).read(); a="const FACE = () => { const e0 = o.noblink ? 0 : blinkAt(T, sd)"; assert a in s
open(p,'w').write(s.replace(a,"globalThis.__B?.(n, sd, T, o.noblink ? 0 : blinkAt(T, sd), F.up, !!o.noblink, F.arc); "+a,1))
P
cd $w; for i in 0 1 2 3; do node tools/blinks.mjs $((1068*i/4)) $((1068*(i+1)/4)) > b$i.txt & done; wait; cat b?.txt
