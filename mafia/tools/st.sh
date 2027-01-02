# st.sh out from to step : stills at regular times
T=""; t=$2; while (( $(echo "$t < $3" | bc -l) )); do T="$T $t"; t=$(echo "$t + $4" | bc -l); done; node tools/stills.mjs $1 5 480 $T
