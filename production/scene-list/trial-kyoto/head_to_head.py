#!/usr/bin/env python3
"""Run sheet for the Kyoto trial's head-to-head (the reader-test thread, Nov 28). See head-to-head.md.

    head_to_head.py setup       build the texts, make four reader folders, release the first version
    head_to_head.py wait N      wait until every reader has written stopN.md
    head_to_head.py round N     snapshot every stopN.md; after stop 1, release the second version
    head_to_head.py assemble    write readers/H1.md .. H4.md (raw answers) into this folder
"""
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import time

import reader_files as rf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("H2H_ROOT", "/home/claude/rt2")
STAGE = os.environ.get("H2H_STAGE", "/home/claude/.rt-stage/h2h")
# reader: (persona, model, version read first)
READERS = {"H1": (1, "opus", "A"), "H2": (2, "fable", "B"), "H3": (3, "opus", "B"), "H4": (4, "fable", "A")}
QUESTIONS = {1: 5, 2: 8}
SCENE = re.compile(r"^((?:\d+|[A-Z])\.\d+[a-z]?|V\d+)\s")


def sections():
    out, cur = {}, None
    for line in open(os.path.join(HERE, "head-to-head.md"), encoding="utf-8").read().split("\n"):
        if line.startswith("## "):
            cur = line[3:].strip()
            out[cur] = []
        elif cur:
            out[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def part(version, n):
    return subprocess.run([sys.executable, os.path.join(HERE, "reader_text.py"), rf.LISTS[version], "--part", str(n)],
                          capture_output=True, text=True, check=True).stdout.strip()


def scenes(text):
    return {m.group(1): line for line in text.split("\n") if (m := SCENE.match(line))}


def early_differences(first, second):
    """The scenes before Kyoto that differ in the second version, as that version tells them."""
    a, b = scenes(part(first, 1)), scenes(part(second, 1))
    out = [b[k] for k in b if a.get(k) != b[k]]
    gone = [k for k in a if k not in b]
    if gone:
        out.append("Not in this version: " + ", ".join(f"scene {k}" for k in gone) + ".")
    return "\n".join(out)


def key():
    return json.load(open(os.path.join(STAGE, "key.json")))


def setup():
    if os.path.exists(os.path.join(STAGE, "key.json")):
        sys.exit("already set up")
    sec = sections()
    os.makedirs(ROOT, exist_ok=True)
    k = {}
    for r, (persona, model, first) in READERS.items():
        second = "B" if first == "A" else "A"
        d = os.path.join(ROOT, secrets.token_hex(4))
        os.makedirs(d)
        os.makedirs(os.path.join(STAGE, r))
        k[r] = {"persona": persona, "model": model, "first": first, "second": second, "dir": d}
        with open(os.path.join(d, "START.txt"), "w", encoding="utf-8") as f:
            f.write(sec["Prompt"].replace("{PERSONA}", rf.persona(persona)).replace("{DIR}", d) + "\n")
        with open(os.path.join(d, "first-version.txt"), "w", encoding="utf-8") as f:
            f.write("THE FIRST VERSION\n\n" + "\n\n".join(part(first, n) for n in range(1, 6)) + f"\n\n\n{sec['Stop 1']}\n")
        with open(os.path.join(STAGE, r, "second-version.txt"), "w", encoding="utf-8") as f:
            f.write("THE SECOND VERSION\n\nThrough Chapter 24 this version is the same as the first, except for these scenes:\n\n"
                    + early_differences(first, second) + "\n\nFrom Chapter 25 on, in full:\n\n"
                    + "\n\n".join(part(second, n) for n in range(2, 6)) + f"\n\n\n{sec['Stop 2']}\n")
    json.dump(k, open(os.path.join(STAGE, "key.json"), "w"), indent=1)
    for r in k:
        print(r, k[r]["model"], "first", k[r]["first"], k[r]["dir"])


def wait(n, limit=540):
    k, t0 = key(), time.time()
    while True:
        missing = [r for r in k if not os.path.exists(os.path.join(k[r]["dir"], f"stop{n}.md"))]
        if not missing or time.time() - t0 > limit:
            break
        time.sleep(10)
    time.sleep(5)
    print(f"stop {n}: {len(k) - len(missing)} of {len(k)} written after {int(time.time() - t0)} s; missing: {' '.join(missing) or 'none'}")


def round_(n):
    k = key()
    for r in k:
        src, dst = os.path.join(k[r]["dir"], f"stop{n}.md"), os.path.join(STAGE, r, f"stop{n}.md")
        if not os.path.exists(src):
            print(f"{r} stop {n}: MISSING")
            continue
        if not os.path.exists(dst):
            shutil.copy(src, dst)
        text = open(dst, encoding="utf-8").read()
        missing = [q for q in range(1, QUESTIONS[n] + 1) if not re.search(rf"^\W*Q{q}\b", text, re.M)]
        edited = n == 2 and open(os.path.join(k[r]["dir"], "stop1.md"), encoding="utf-8").read() != open(os.path.join(STAGE, r, "stop1.md"), encoding="utf-8").read()
        extra = sorted(set(os.listdir(k[r]["dir"])) - {"START.txt", "first-version.txt", "second-version.txt", "stop1.md", "stop2.md"})
        if n == 1:
            shutil.copy(os.path.join(STAGE, r, "second-version.txt"), os.path.join(k[r]["dir"], "second-version.txt"))
        print(f"{r} stop {n}: {len(text.split())} words; missing labels {missing or 'none'}; stop 1 edited {edited}; other files {extra or 'none'}")


def assemble():
    out = os.path.join(HERE, "readers")
    for r, v in key().items():
        name = {"A": "the list of record (A)", "B": "the Kyoto trial (B)"}
        parts = [f"# Reader {r} (head-to-head)\n\nPersona {v['persona']}: {rf.persona(v['persona'])} Model: {v['model'].capitalize()}.\n\n"
                 f"Read first: {name[v['first']]}. Read second: {name[v['second']]}. In the answers, FIRST and SECOND mean reading order.\n"]
        for n, label in ((1, "After the first version"), (2, "After the second version")):
            p = os.path.join(STAGE, r, f"stop{n}.md")
            parts.append(f"\n---\n\n## {label}\n\n" + (open(p, encoding="utf-8").read().strip() if os.path.exists(p) else "(no answer)") + "\n")
        open(os.path.join(out, f"{r}.md"), "w", encoding="utf-8").write("".join(parts))
    print("wrote", out)


if __name__ == "__main__":
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == "wait":
        wait(int(args[0]), *(int(x) for x in args[1:]))
    elif cmd == "round":
        round_(int(args[0]))
    else:
        {"setup": setup, "assemble": assemble}[cmd]()
