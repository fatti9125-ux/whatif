#!/bin/bash
# stills without the memory chatter
node "$(dirname "$0")/stills.mjs" "$@" 2>&1 | grep -v -E "emory|docker|amounts" | tail -20
