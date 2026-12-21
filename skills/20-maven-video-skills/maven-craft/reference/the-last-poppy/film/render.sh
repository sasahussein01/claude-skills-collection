#!/bin/bash
# render.sh <parts> <first> <last> <outdir> [chunk]  -- chunked, resumable, with a stall watchdog
parts=$1; a=$2; b=$3; out=$4; chunk=${5:-60}
BL="${BLENDER:-blender}"
D="${LAST_POPPY_RENDER:-../render}/$out"
mkdir -p "$D"
cd "$(dirname "$0")"
for pass in 1 2 3; do
  for ((s=a; s<=b; s+=chunk)); do
    e=$((s+chunk-1)); ((e>b)) && e=$b
    # skip chunks already complete (real files, not 0-byte placeholders)
    need=0; for ((f=s; f<=e; f++)); do p=$(printf "%s/f%04d.png" "$D" $f); [[ -s "$p" ]] || { need=1; rm -f "$p"; }; done
    ((need)) || continue
    echo "[$(date +%T)] chunk $s-$e pass $pass"
    timeout $((chunk*25+90)) "$BL" -b -P build.py -- --part $parts --nosave --render $s-$e --out $out > "$D/log_$s.txt" 2>&1
  done
done
missing=0; for ((f=a; f<=b; f++)); do [[ -s $(printf "%s/f%04d.png" "$D" $f) ]] || missing=$((missing+1)); done
echo "done $a-$b missing=$missing"
