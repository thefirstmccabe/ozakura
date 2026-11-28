#!/usr/bin/env python3
"""Run sheet for the Kyoto trial's outline readers (the reader-test thread, Nov 28).

    reader_files.py setup          build both reading texts, make the sixteen reader folders, release part 1
    reader_files.py wait N         wait until every reader has written stopN.md (or say who hasn't)
    reader_files.py round N        snapshot and check every stopN.md, then release part N+1 to every reader
    reader_files.py assemble       write readers/<R>.md (raw answers) into this folder
    reader_files.py tally          print every number the readers gave, as JSON
    reader_files.py tables         write readers/tally.md: every number per stop, with group averages

A reader's name is version, persona, model: A3f is version A, persona 3, on Fable; B1o is version B,
persona 1, on Opus. Reader folders live outside the repo (RT_ROOT, default /home/claude/rt) under random
names and hold only START.txt (the prompt) and the parts released so far. The full texts and the
snapshots of the answers live in RT_STAGE.
"""
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
ROOT = os.environ.get("RT_ROOT", "/home/claude/rt")
STAGE = os.environ.get("RT_STAGE", "/home/claude/.rt-stage")
LISTS = {"A": os.path.join(REPO, "story", "scene-list.md"), "B": os.path.join(HERE, "scene-list.md")}
MODELS = {"o": "opus", "f": "fable"}
READERS = [v + str(k) + m for m in MODELS for v in "AB" for k in range(1, 5)]
QUESTIONS = {1: 7, 2: 8, 3: 8, 4: 10, 5: 12}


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


def persona(n):
    for line in sections()["Personas"].split("\n"):
        if line.startswith(f"{n}. "):
            return line[3:].strip()
    raise KeyError(n)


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
        k[r] = {"version": r[0], "persona": int(r[1]), "model": MODELS[r[2]], "dir": d}
        with open(os.path.join(d, "START.txt"), "w", encoding="utf-8") as f:
            f.write(sec["Prompt"].replace("{PERSONA}", persona(int(r[1]))).replace("{DIR}", d).replace("{N}", "1") + "\n")
        shutil.copy(os.path.join(STAGE, r[0], "part1.txt"), os.path.join(d, "part1.txt"))
    json.dump(k, open(os.path.join(STAGE, "key.json"), "w"), indent=1)
    for r in READERS:
        print(r, k[r]["model"], k[r]["dir"])


def wait(n, limit=540):
    k, t0 = key(), time.time()
    while True:
        missing = [r for r in READERS if not os.path.exists(os.path.join(k[r]["dir"], f"stop{n}.md"))]
        if not missing or time.time() - t0 > limit:
            break
        time.sleep(10)
    time.sleep(5)  # let the last file finish writing
    print(f"stop {n}: {len(READERS) - len(missing)} of {len(READERS)} written after {int(time.time() - t0)} s; missing: {' '.join(missing) or 'none'}")


def collect(r, n):
    k = key()[r]
    src = os.path.join(k["dir"], f"stop{n}.md")
    dst = os.path.join(STAGE, "answers", r, f"stop{n}.md")
    if not os.path.exists(src):
        return f"{r} stop {n}: MISSING"
    if not os.path.exists(dst):
        shutil.copy(src, dst)
    text = open(dst, encoding="utf-8").read()
    missing = [q for q in range(1, QUESTIONS[n] + 1) if not re.search(rf"^\W*Q{q}\b", text, re.M)]
    # earlier stops must not have been edited since they were collected
    changed = [m for m in range(1, n) if open(os.path.join(k["dir"], f"stop{m}.md"), encoding="utf-8").read()
               != open(os.path.join(STAGE, "answers", r, f"stop{m}.md"), encoding="utf-8").read()]
    allowed = {"START.txt"} | {f"part{m}.txt" for m in range(1, 6)} | {f"stop{m}.md" for m in range(1, 6)}
    extra = sorted(set(os.listdir(k["dir"])) - allowed)
    flags = "; ".join(x for x in (f"missing labels {missing}" if missing else "", f"EARLIER STOPS EDITED {changed}" if changed else "",
                                  f"other files {extra}" if extra else "") if x)
    return f"{r} stop {n}: {len(text.split())} words" + (f"; {flags}" if flags else "")


def round_(n):
    k = key()
    for r in READERS:
        line = collect(r, n)
        if n < 5 and "MISSING" not in line:
            shutil.copy(os.path.join(STAGE, r[0], f"part{n + 1}.txt"), os.path.join(k[r]["dir"], f"part{n + 1}.txt"))
        print(line)


def assemble():
    out = os.path.join(HERE, "readers")
    os.makedirs(out, exist_ok=True)
    for r in READERS:
        k = key()[r]
        name = {"A": "A, the list of record", "B": "B, the Kyoto trial"}[k["version"]]
        parts = [f"# Reader {r}\n\nVersion {name}. Model: {k['model'].capitalize()}. Persona {k['persona']}: {persona(k['persona'])}\n\n"
                 "Raw answers, as the reader wrote them at each stop.\n"]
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
    head = re.sub(r"yes\s*/\s*(partly\s*/\s*)?no", "", body[:200], flags=re.I)  # a copied "yes / no" label is not an answer
    m = re.search(r"\b(" + "|".join(options) + r")\b", head, re.I)
    return m.group(1).lower() if m else None


def tally_rows():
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
                # "told" only when the reader gave no percentages: two readers wrote "so I won't write TOLD" after theirs
                d["dream"] = ("TOLD" if re.search(r"\bTOLD\b", a) and pct(a, "Natsuki") is None
                              else {x: pct(a, x) for x in ("Nanoha", "Natsuki", "someone else")})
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
    return rows


def tables():
    """Every number as a table per stop, with group averages, written to readers/tally.md."""
    rows = tally_rows()
    groups = [("A, all eight", [r for r in READERS if r[0] == "A"]), ("B, all eight", [r for r in READERS if r[0] == "B"]),
              ("A, Opus", [r for r in READERS if r[0] == "A" and r[2] == "o"]), ("A, Fable", [r for r in READERS if r[0] == "A" and r[2] == "f"]),
              ("B, Opus", [r for r in READERS if r[0] == "B" and r[2] == "o"]), ("B, Fable", [r for r in READERS if r[0] == "B" and r[2] == "f"])]
    order = [r for _, g in groups[2:] for r in g]

    def num(x):
        return "" if x is None else (str(int(x)) if float(x).is_integer() else f"{x:.1f}")

    def avg(g, f):
        v = [x for x in (f(rows[r]) for r in g) if isinstance(x, (int, float))]
        return (f"{sum(v) / len(v):.1f}" + (f" (of {len(v)})" if len(v) != len(g) else "")) if v else ""

    out = ["# Kyoto trial readers: every number\n",
           "Generated by `reader_files.py tables` from the raw answers in this folder. A = the list of record, B = the Kyoto trial; "
           "the digit is the persona; o = Opus, f = Fable. Percentages are for Nanoha / Natsuki (and neither or someone else where asked). "
           "\"told\" means the reader wrote that the story had told them who the dream woman is.\n"]
    for n in range(1, 5):
        cols = [("Ends up with", lambda d: "/".join(num(d[n]["ends"][k]) for k in ("Nanoha", "Natsuki", "neither"))),
                ("Wants", lambda d: "/".join(num(d[n]["want"][k]) for k in ("Nanoha", "Natsuki"))),
                ("Cares", lambda d: "/".join(num(d[n]["care"][k]) for k in ("Nanoha", "Natsuki"))),
                ("Dream woman", lambda d: "told" if d[n]["dream"] == "TOLD" else "/".join(num(d[n]["dream"][k]) for k in ("Nanoha", "Natsuki", "someone else"))),
                ("Keep reading", lambda d: num(d[n]["keep"]))]
        if n == 2:
            cols.append(("Festival a real choice", lambda d: d[2]["festival"]))
        if n == 3:
            cols.append(("Bloom and old life", lambda d: num(d[3]["bloom"])))
        if n == 4:
            cols += [("Second choice earned", lambda d: d[4]["earned"]), ("Wrong girl won", lambda d: d[4]["wrong_girl"])]
        out.append(f"\n## Stop {n}\n\n| Reader | " + " | ".join(c for c, _ in cols) + " |\n|---|" + "---|" * len(cols))
        out += [f"| {r} | " + " | ".join(str(f(rows[r])) for _, f in cols) + " |" for r in order]
        means = [("Ends: Nanoha", lambda d: d[n]["ends"]["Nanoha"]), ("Ends: Natsuki", lambda d: d[n]["ends"]["Natsuki"]),
                 ("Wants: Nanoha", lambda d: d[n]["want"]["Nanoha"]), ("Cares: Nanoha", lambda d: d[n]["care"]["Nanoha"]),
                 ("Cares: Natsuki", lambda d: d[n]["care"]["Natsuki"]),
                 ("Dream woman: Natsuki", lambda d: None if d[n]["dream"] == "TOLD" else d[n]["dream"]["Natsuki"]),
                 ("Keep reading", lambda d: d[n]["keep"])] + ([("Bloom and old life", lambda d: d[3]["bloom"])] if n == 3 else [])
        out.append("\nAverages:\n\n| Group | " + " | ".join(c for c, _ in means) + " |\n|---|" + "---|" * len(means))
        out += [f"| {name} | " + " | ".join(avg(g, f) for _, f in means) + " |" for name, g in groups]
    cols = [("Satisfied", lambda d: num(d[5]["satisfied"])), ("Wanted", lambda d: "/".join(num(d[5]["want"][k]) for k in ("Nanoha", "Natsuki"))),
            ("Cares", lambda d: "/".join(num(d[5]["care"][k]) for k in ("Nanoha", "Natsuki"))), ("Wrong girl won", lambda d: d[5]["wrong_girl"]),
            ("Ch37 talk", lambda d: num(d[5]["ch37"])), ("Whole story", lambda d: num(d[5]["whole"]))]
    out.append("\n## Stop 5\n\n| Reader | " + " | ".join(c for c, _ in cols) + " |\n|---|" + "---|" * len(cols))
    out += [f"| {r} | " + " | ".join(str(f(rows[r])) for _, f in cols) + " |" for r in order]
    means = [("Satisfied", lambda d: d[5]["satisfied"]), ("Wanted: Nanoha", lambda d: d[5]["want"]["Nanoha"]),
             ("Cares: Nanoha", lambda d: d[5]["care"]["Nanoha"]), ("Cares: Natsuki", lambda d: d[5]["care"]["Natsuki"]),
             ("Ch37 talk", lambda d: d[5]["ch37"]), ("Whole story", lambda d: d[5]["whole"])]
    out.append("\nAverages:\n\n| Group | " + " | ".join(c for c, _ in means) + " |\n|---|" + "---|" * len(means))
    out += [f"| {name} | " + " | ".join(avg(g, f) for _, f in means) + " |" for name, g in groups]
    path = os.path.join(HERE, "readers", "tally.md")
    open(path, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("wrote", path)


if __name__ == "__main__":
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == "wait":
        wait(int(args[0]), *(int(x) for x in args[1:]))
    elif cmd == "round":
        round_(int(args[0]))
    elif cmd == "tally":
        print(json.dumps(tally_rows(), indent=1))
    else:
        {"setup": setup, "assemble": assemble, "tables": tables}[cmd]()
