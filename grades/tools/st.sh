#!/bin/bash
# stills of every shot between times: tools/st.sh prefix u t0 t1 t2 …  (one sheet per interval, in parallel)
P=$1; U=$2; shift 2; A=($@); for ((i=0;i<${#A[@]}-1;i++)); do node "$(dirname $0)/stills.mjs" $P$((i+1)).jpg 4 480 mid $U ${A[i]} ${A[i+1]} & done; wait
