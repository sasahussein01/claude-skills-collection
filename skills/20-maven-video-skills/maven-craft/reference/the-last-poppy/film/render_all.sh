#!/bin/bash
# Render the film part by part (resumable), encode each part's picture as it completes.
cd "$(dirname "$0")"
R="${LAST_POPPY_RENDER:-../render}"
for spec in "1 1 720" "2 721 1440" "3 1441 2640" "4 2641 3601"; do
  set -- $spec
  ./render.sh 1,2,3,4 $2 $3 frames 60
  ffmpeg -v error -y -framerate 24 -start_number $2 -i $R/frames/f%04d.png -frames:v $(($3-$2+1)) \
    -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p $R/part$1_picture.mp4 && echo "PART $1 ENCODED"
done
