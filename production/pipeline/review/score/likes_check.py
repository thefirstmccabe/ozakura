"""The judge against what the author praised (Nov 29): run on Ch1-2 as they stood in b3 (after his punch lists),
with each chapter held out of the profile, does it flag the passages he called good?

  K3  the Wednesday-morning Nanoha scene (c2_morning)        "good"   (punch-oct28b)
  K4  Natsuki's texts with Chie, with emoji (c2_0262-0287)    "great"  (punch-oct28b)
  K5  "I have Rika-chan. Rika-chan counts as several." c1_0266 "more natural" (Nov 24)
Also reports how many findings the judge makes on chapters he had already approved.

Usage: python3 likes_check.py LINES_JSON JUDGE_REPORT.json [...]
       LINES_JSON maps each praised passage to its line IDs (likes-lines.json from the Nov 29 run).
"""
import json, sys

lines = {k: set(v) for k, v in json.load(open(sys.argv[1])).items()}
print("| Report | Findings | Jokes not 'lands' | Flags on praised lines |\n|---|---|---|---|")
for p in sys.argv[2:]:
    d = json.load(open(p))
    hits = []
    for f in d["findings"]:
        ids = set(f.get("ids", []))
        for k, v in lines.items():
            if ids & v:
                hits.append(f"{k.split()[0]}: {f.get('kind')} \"{f.get('quote', '')[:60]}\"")
    flat = sum(j.get("verdict") != "lands" for j in d.get("jokes", []))
    print(f"| {p.split('/')[-1]} | {len(d['findings'])} | {flat} | {len(hits)}" + ("; " + "; ".join(hits) if hits else "") + " |")
