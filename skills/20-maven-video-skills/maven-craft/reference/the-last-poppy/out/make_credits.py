import json, re, os
r = json.load(open('out/qa/mix_report.json'))
files = sorted(set(r.get('files_used', [])))
lines = ["# The Last Poppy: sound credits", "",
         "All recordings are real Mixkit assets used under the Mixkit Sound Effects Free License / Mixkit Stock Music Free License (https://mixkit.co/license/): free for commercial video, no attribution required. Keep the film off Content ID registration and don't redistribute the raw files.", "",
         "| file | Mixkit id | title |", "|---|---|---|"]
for f in files:
    n = os.path.basename(f)
    m = re.match(r'mk-(?:music-)?(\d+)_(.*)\.\w+$', n)
    if m:
        lines.append(f"| {n} | {m.group(1)} | {m.group(2).replace('-', ' ')} |")
lines += ["", 'Music: "Silent Descent" (Mixkit, id 614), edited at bar lines into three segments (0:00-1:29, 1:29-1:48, 2:01-2:30).']
open('CREDITS.md', 'w', encoding='utf8').write("\n".join(lines) + "\n")
print(len(files), "files")
