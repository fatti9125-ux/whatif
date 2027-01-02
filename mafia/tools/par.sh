#!/bin/bash
# stills in 4 parallel strips: tools/par.sh name cols w t...
n=$1; c=$2; w=$3; shift 3; a=("$@"); k=$(( (${#a[@]} + 3) / 4 )); k=$(( (k + c - 1) / c * c ))
for i in 0 1 2 3; do s=("${a[@]:$((i*k)):$k}"); [ ${#s[@]} -gt 0 ] && node tools/stills.mjs $SC/view/$n$i.jpg $c $w "${s[@]}" & done; wait
