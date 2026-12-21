#!/bin/bash
# sheet.sh out.jpg cols files...
out=$1; cols=$2; shift 2
args=(); n=0
for f in "$@"; do args+=(-i "$f"); n=$((n+1)); done
rows=$(( (n+cols-1)/cols ))
fc=""; for i in $(seq 0 $((n-1))); do fc+="[$i]scale=300:-1,drawtext=text='$(basename ${!i:-x})':x=5:y=5:fontsize=18:fontcolor=white[v$i];"; done
ffmpeg -v error -y "${args[@]}" -filter_complex "$(for i in $(seq 0 $((n-1))); do printf "[%d]scale=300:-1[v%d];" $i $i; done)$(for i in $(seq 0 $((n-1))); do printf "[v%d]" $i; done)xstack=inputs=$n:layout=$(py -3.12 -c "
n=$n;c=$cols
print('|'.join(f'{(i%c)*300}_{(i//c)*533}' for i in range(n)))"):fill=black" "$out"
