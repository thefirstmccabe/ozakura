#!/usr/bin/env python3
"""Run sheet for the Kyoto trial's outline readers (the reader-test thread, Nov 28).

    reader_files.py setup              build both reading texts, make eight reader folders, release part 1
    reader_files.py start R            print the first prompt for reader R (A1..A4, B1..B4)
    reader_files.py collect R N        check and snapshot reader R's stopN.md
    reader_files.py release R N        copy partN.txt into reader R's folder and print the follow-up message
    reader_files.py assemble           write readers/<R>.md (raw answers) into this folder
    reader_files.py tally              print every number the readers gave, as JSON

Reader folders live outside the repo (RT_ROOT, default /home/claude/rt) under random names, and hold only
the parts released so far. The full texts and the snapshots of the answers live in RT_STAGE.
"""
import json
import os
import re
import secrets
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
ROOT = os.environ.get("RT_ROOT", "/home/claude/rt")
STAGE = os.environ.get("RT_STAGE", "/home/claude/.rt-stage")
LISTS = {"A": os.path.join(REPO, "story", "scene-list.md"), "B": os.path.join(HERE, "scene-list.md")}
READERS = [v + str(k) for v in "AB" for k in range(1, 5)]


def sections():
    out, cur = {}, None
    for line in open(os.path.join(HERE, "reader-prompt.md"), encoding="utf-8").read().split("\n"):
        if line.startswith("## "):
            cur = line[3:].strip()
            out[cur] = []
        elif cur:
            out[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def key():
    return json.load(open(os.path.join(STAGE, "key.json")))


def setup():
    if os.path.exists(os.path.join(STAGE, "key.json")):
        sys.exit("already set up; remove RT_STAGE and RT_ROOT to start over")
    sec = sections()
    os.makedirs(ROOT, exist_ok=True)
    k = {}
    for v, path in LISTS.items():
        os.makedirs(os.path.join(STAGE, v), exist_ok=True)
        for n in range(1, 6):
            text = subprocess.run([sys.executable, os.path.join(HERE, "reader_text.py"), path, "--part", str(n)],
                                  capture_output=True, text=True, check=True).stdout.strip()
            with open(os.path.join(STAGE, v, f"part{n}.txt"), "w", encoding="utf-8") as f:
                f.write(f"PART {n} OF 5\n\n{text}\n\n\n{sec[f'Stop {n}']}\n")
    for r in READERS:
        d = os.path.join(ROOT, secrets.token_hex(4))
        os.makedirs(d)
        os.makedirs(os.path.join(STAGE, "answers", r), exist_ok=True)
        k[r] = {"version": r[0], "persona": int(r[1]), "dir": d}
    json.dump(k, open(os.path.join(STAGE, "key.json"), "w"), indent=1)
    for r in READERS:
        shutil.copy(os.path.join(STAGE, r[0], "part1.txt"), os.path.join(k[r]["dir"], "part1.txt"))
    print(json.dumps(k, indent=1))


def persona(n):
    for line in sections()["Personas"].split("\n"):
        if line.startswith(f"{n}. "):
            return line[3:].strip()
    raise KeyError(n)


def start(r):
    k = key()[r]
    print(sections()["Prompt"].replace("{PERSONA}", persona(k["persona"])).replace("{DIR}", k["dir"]).replace("{N}", "1"))


def release(r, n):
    k = key()[r]
    if not os.path.exists(os.path.join(STAGE, "answers", r, f"stop{n - 1}.md")):
        sys.exit(f"{r}: stop {n - 1} not collected yet")
    shutil.copy(os.path.join(STAGE, r[0], f"part{n}.txt"), os.path.join(k["dir"], f"part{n}.txt"))
    print(sections()["Follow-up"].replace("{DIR}", k["dir"]).replace("{N}", str(n)))


def collect(r, n):
    k = key()[r]
    src = os.path.join(k["dir"], f"stop{n}.md")
    if not os.path.exists(src):
        sys.exit(f"{r}: {src} is missing")
    text = open(src, encoding="utf-8").read()
    want = {1: 7, 2: 8, 3: 8, 4: 10, 5: 12}[n]
    missing = [q for q in range(1, want + 1) if not re.search(rf"^\W*Q{q}\b", text, re.M)]
    dst = os.path.join(STAGE, "answers", r, f"stop{n}.md")
    if os.path.exists(dst):
        sys.exit(f"{r}: stop {n} already collected")
    shutil.copy(src, dst)
    # earlier stops must not have been edited since they were collected
    changed = [m for m in range(1, n) if open(os.path.join(k["dir"], f"stop{m}.md"), encoding="utf-8").read()
               != open(os.path.join(STAGE, "answers", r, f"stop{m}.md"), encoding="utf-8").read()]
    extra = sorted(set(os.listdir(k["dir"])) - {f"part{m}.txt" for m in range(1, 6)} - {f"stop{m}.md" for m in range(1, 6)})
    print(f"{r} stop {n}: {len(text.split())} words; missing labels {missing or 'none'}; earlier stops edited {changed or 'none'}; other files {extra or 'none'}")


def assemble():
    out = os.path.join(HERE, "readers")
    os.makedirs(out, exist_ok=True)
    for r in READERS:
        k = key()[r]
        name = {"A": "A, the list of record", "B": "B, the Kyoto trial"}[k["version"]]
        parts = [f"# Reader {r}\n\nVersion {name}. Persona {k['persona']}: {persona(k['persona'])}\n\nRaw answers, as the reader wrote them at each stop.\n"]
        for n in range(1, 6):
            p = os.path.join(STAGE, "answers", r, f"stop{n}.md")
            body = open(p, encoding="utf-8").read().strip() if os.path.exists(p) else "(no answer)"
            parts.append(f"\n---\n\n## Stop {n}\n\n{body}\n")
        open(os.path.join(out, f"{r}.md"), "w", encoding="utf-8").write("".join(parts))
    print("wrote", out)


def answer(text, q):
    m = re.search(rf"^\W*Q{q}\b(.*?)(?=^\W*Q\d+\b|\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else ""


def pct(body, name):
    m = re.search(rf"{name}\W{{0,6}}(\d{{1,3}})\s*%", body, re.I)
    return int(m.group(1)) if m else None


def score(body, name=None):
    m = re.search((rf"{name}\W{{0,6}}" if name else "") + r"(\d{1,2}(?:\.\d)?)\s*/\s*10", body, re.I)
    return float(m.group(1)) if m else None


def word(body, options):
    m = re.search(r"\b(" + "|".join(options) + r")\b", body[:160], re.I)
    return m.group(1).lower() if m else None


def tally():
    rows = {}
    for r in READERS:
        rows[r] = {}
        for n in range(1, 6):
            p = os.path.join(STAGE, "answers", r, f"stop{n}.md")
            if not os.path.exists(p):
                continue
            t = open(p, encoding="utf-8").read()
            d = {}
            if n < 5:
                a = answer(t, 1)
                d["ends"] = {x: pct(a, x) for x in ("Nanoha", "Natsuki", "neither")}
                a = answer(t, 4)
                d["dream"] = "TOLD" if re.search(r"\bTOLD\b", a) else {x: pct(a, x) for x in ("Nanoha", "Natsuki", "someone else")}
                d["keep"] = score(answer(t, 7))
            else:
                d["satisfied"] = score(answer(t, 1))
                d["wrong_girl"] = word(answer(t, 4), ["yes", "no"])
                d["ch37"] = score(answer(t, 8))
                d["whole"] = score(answer(t, 11))
            a = answer(t, 2)
            d["want"] = {x: pct(a, x) for x in ("Nanoha", "Natsuki")}
            a = answer(t, 3)
            d["care"] = {x: score(a, x) for x in ("Nanoha", "Natsuki")}
            if n == 2:
                d["festival"] = word(answer(t, 8), ["yes", "partly", "no"])
            if n == 3:
                d["bloom"] = score(answer(t, 8))
            if n == 4:
                d["earned"] = word(answer(t, 8), ["yes", "partly", "no"])
                d["wrong_girl"] = word(answer(t, 9), ["yes", "no"])
            rows[r][n] = d
    print(json.dumps(rows, indent=1))


if __name__ == "__main__":
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd in ("collect", "release"):
        {"collect": collect, "release": release}[cmd](args[0], int(args[1]))
    elif cmd == "start":
        start(args[0])
    else:
        {"setup": setup, "assemble": assemble, "tally": tally}[cmd]()
