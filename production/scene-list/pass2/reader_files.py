#!/usr/bin/env python3
"""Run sheet for Pass 2's outline readers (the Story thread, from Nov 30).

    reader_files.py setup P        build Part P's reading text, make the four reader folders, release sitting 1
    reader_files.py round P N      snapshot and check every stopN.md, then release sitting N+1 (if there is one)
    reader_files.py assemble P     write readers/partP/R<k>.md (the raw answers) into this folder

A reader's name is R and its persona number (R1 to R4). Reader folders live outside the repo (RT_ROOT,
default /home/claude/rt2) under random names and hold only START.txt (the prompt) and the sittings
released so far. The full texts and the snapshots of the answers live in RT_STAGE. The prompt, the
personas and the question sheets are in reader-prompt.md beside this file.
"""
import json
import os
import re
import secrets
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("RT_ROOT", "/home/claude/rt2")
STAGE = os.environ.get("RT_STAGE", "/home/claude/.rt2-stage")
READERS = ["R1", "R2", "R3", "R4"]

sys.path.insert(0, HERE)
import reader_text  # noqa: E402


def sections():
    out, cur = {}, None
    for line in open(os.path.join(HERE, "reader-prompt.md"), encoding="utf-8").read().split("\n"):
        if line.startswith("## "):
            cur = line[3:].strip()
            out[cur] = []
        elif cur:
            out[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def persona(n):
    for line in sections()["Personas"].split("\n"):
        if line.startswith(f"{n}. "):
            return line[3:].strip()
    raise KeyError(n)


def stage(p):
    return os.path.join(STAGE, f"part{p}")


def key(p):
    return json.load(open(os.path.join(stage(p), "key.json")))


def labels(p, n):
    return re.findall(r"^(Q\d+):", sections()[f"Part {p}, stop {n}"], re.M)


def setup(p):
    st = stage(p)
    if os.path.exists(os.path.join(st, "key.json")):
        sys.exit("already set up; remove RT_STAGE and RT_ROOT to start over")
    sec = sections()
    sittings = reader_text.parts(os.path.join(HERE, f"part{p}.md"))
    total = len(sittings)
    os.makedirs(st, exist_ok=True)
    os.makedirs(ROOT, exist_ok=True)
    for n, lines in enumerate(sittings, 1):
        with open(os.path.join(st, f"part{n}.txt"), "w", encoding="utf-8") as f:
            f.write(f"SITTING {n} OF {total}\n\n" + "\n".join(lines).strip() + "\n\n\n" + sec[f"Part {p}, stop {n}"] + "\n")
    k = {"total": total, "readers": {}}
    for r in READERS:
        d = os.path.join(ROOT, secrets.token_hex(4))
        os.makedirs(d)
        k["readers"][r] = d
        start = (sec["Prompt"].replace("{PERSONA}", persona(int(r[1]))).replace("{DIR}", d)
                 .replace("{TOTAL}", str(total)).replace("{N}", "1"))
        open(os.path.join(d, "START.txt"), "w", encoding="utf-8").write(start + "\n")
        shutil.copy(os.path.join(st, "part1.txt"), os.path.join(d, "part1.txt"))
    json.dump(k, open(os.path.join(st, "key.json"), "w"), indent=1)
    for r, d in k["readers"].items():
        print(r, d)


def round_(p, n):
    k, st = key(p), stage(p)
    need = labels(p, n)
    bad = []
    for r, d in k["readers"].items():
        src = os.path.join(d, f"stop{n}.md")
        if not os.path.exists(src):
            bad.append(f"{r}: no stop{n}.md")
            continue
        text = open(src, encoding="utf-8").read()
        missing = [q for q in need if not re.search(rf"^\W*{q}\b", text, re.M)]
        if missing:
            bad.append(f"{r}: missing {', '.join(missing)}")
        os.makedirs(os.path.join(st, "answers", r), exist_ok=True)
        dst = os.path.join(st, "answers", r, f"stop{n}.md")
        if not os.path.exists(dst):  # the first snapshot stands
            shutil.copy(src, dst)
        extra = sorted(set(os.listdir(d)) - {"START.txt"} - {f"part{i}.txt" for i in range(1, n + 1)} - {f"stop{i}.md" for i in range(1, n + 1)})
        if extra:
            bad.append(f"{r}: unexpected files {extra}")
    print("\n".join(bad) if bad else f"all {len(k['readers'])} readers wrote stop{n}.md with every label")
    if n < k["total"] and not any("no stop" in b for b in bad):
        follow = sections()["Follow-up"].replace("{N}", str(n + 1))
        for r, d in k["readers"].items():
            shutil.copy(os.path.join(st, f"part{n + 1}.txt"), os.path.join(d, f"part{n + 1}.txt"))
        print(f"\nsitting {n + 1} released. Follow-up message:\n{follow}")


def assemble(p):
    k, st = key(p), stage(p)
    out = os.path.join(HERE, "readers", f"part{p}")
    os.makedirs(out, exist_ok=True)
    for r in k["readers"]:
        chunks = [f"# Part {p}, reader {r}\n\nPersona {r[1]}: {persona(int(r[1]))}\n"]
        for n in range(1, k["total"] + 1):
            src = os.path.join(st, "answers", r, f"stop{n}.md")
            body = open(src, encoding="utf-8").read().strip() if os.path.exists(src) else "(not written)"
            chunks.append(f"\n## Stop {n}\n\n{body}\n")
        open(os.path.join(out, f"{r}.md"), "w", encoding="utf-8").write("".join(chunks))
    for n in range(1, k["total"] + 1):
        shutil.copy(os.path.join(st, f"part{n}.txt"), os.path.join(out, f"reading-text-{n}.txt"))
    print("wrote", out)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "setup":
        setup(int(sys.argv[2]))
    elif cmd == "round":
        round_(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == "assemble":
        assemble(int(sys.argv[2]))
    else:
        sys.exit(__doc__)
