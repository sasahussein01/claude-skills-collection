#!/bin/bash
# sheet16.sh out.jpg cols files...   (landscape frames, labelled with the frame number)
out=$1; cols=$2; shift 2
T=$(mktemp -d); i=0
for f in "$@"; do n=$(basename "$f" | tr -dc 0-9 | sed 's/^0*//'); ffmpeg -v error -y -i "$f" -vf "scale=480:-1,drawtext=fontfile=C\\:/Windows/Fonts/arial.ttf:text='$n':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.5" "$T/$(printf %04d $i).png"; i=$((i+1)); done
rows=$(( (i+cols-1)/cols ))
ffmpeg -v error -y -i "$T/%04d.png" -vf "tile=${cols}x${rows}:padding=4" -frames:v 1 "$out"
rm -rf "$T"
