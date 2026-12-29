#!/bin/bash
# rebuild layers: bash tools/layers.sh <work dir> [names]
cd "$(dirname "$0")"; P=$1; shift; python3 ${LAYERS:-layers.py} $P $@ && N=${@:-$(cd $P/lay; ls *.png | sed 's/.png//')} && python3 ../../genie/tools/trace_svg.py $P/lay $P/lsvg 4 $N >/dev/null && for n in $N; do cp $P/lsvg/$n.svg ../art/; done
