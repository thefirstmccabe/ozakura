#!/usr/bin/env python3
"""Build the author's review page from a scene list.

    python3 production/scene-list/build_page.py story/scene-list.md out.html [--key pass1] [--tables] [--full]

The scene list is the source. This script reads it, checks its shape, writes a
single-file review page (one row per scene with Keep / Change / Cut and a note
field), and with --tables rewrites the tables between the two table markers in
the scene list itself.

Scene-list shape (see the top of story/scene-list.md):

    ## Part 1 — Spring (April–May)
    One paragraph.

    ### Ch 5 — Golden Week
    *When: late April · Whose: Natsuki · Closeness: strong · Cast: K, Na, Nt, T, A, Rika · Uncanny: Kōhei: the first eyes dream*
    **Changes:** One sentence.
    - **5.1 Title.** One line. *(head:K · Natsuki · CG · comic · P)*
      - *Your call:* The question in one line.

    ## Whole-story questions
    - **Q1.** The question. *(What I'd do: the recommendation.)*

A chapter heading is "### Ch N — Title", "### Interlude — Title" or "### Epilogue — Title".
An optional "## What changed in this revision" section (a bullet list) is shown on the page,
and scenes tagged Rev get a "changed" mark and a "Changed only" filter. Under such a scene,
an indented "- *Changed:* a few words" line says what changed; the page shows it in line.

Point of view (from Nov 27): every scene carries one head tag, head:K, head:Na, head:Nt,
head:T, head:A, head:Kz or head:none (nobody's head: the camera is outside, as in most manga).
How a scene is shown comes from its screen tags (plain sprites if it has none). The page
shows both on every scene, counts them per chapter and can hide Kōhei's scenes.

A scene tagged flag is one whose point is something physically happening but which has
neither a CG nor manga; an indented "- *Flag:* ..." line under it says what is suggested.

Pass 2, a Part written in full (from Nov 29; README section 3): the scene's own line becomes what
happens, in two or three sentences, and indented lines under it carry the rest of the entry:

      - *When, where, who:* one line.
      - *What changes:* one line.
      - *Shown:* what the picture or the manga is (needed on any scene that isn't plain sprites).
      - *Uncanny or dread:* whose, and what (needed on any scene tagged uncanny or dread).

Run with --full on a file written this way (production/scene-list/pass2/part1.md is the first): it
stops on a scene with no "When, where, who" or "What changes" line, and on a missing Shown or
Uncanny line. Without --full the four lines are optional, so the list of record still builds.
"""
import json
import re
import sys
from pathlib import Path

FIVE = {"K": "Kōhei", "Na": "Nanoha", "Nt": "Natsuki", "T": "Takatsuki", "A": "Akane"}
SIDE = ["Rika", "Ryōsuke", "Kirishima", "Yuzu", "Chie", "Mio", "Emi", "Kazuo", "Genji", "Mom", "Fairy"]
SCREEN = ["CG", "insert", "gag", "anim", "imagined"]
KNOWN_TAGS = set(SCREEN) | {"Nanoha", "Natsuki", "comic", "dread", "A+T", "family", "kendo", "uncanny", "Built", "D", "Map", "P",
                            "ink", "song", "Rev", "flag"}  # ink: brush and ink, the old life's look (manga, or a CG); song: a music sequence; Rev: changed in the latest revision; flag: needs CG or manga?
HEADS = {"K": "Kōhei", "Na": "Nanoha", "Nt": "Natsuki", "T": "Takatsuki", "A": "Akane", "Kz": "Kazuo", "none": "nobody"}
HEAD_ORDER = ["K", "Na", "Nt", "T", "A", "Kz", "none"]
T_START, T_END = "<!-- tables:start -->", "<!-- tables:end -->"

PART = re.compile(r"^## (Part (\d+)) — (.+)$")
CHAP = re.compile(r"^### (Ch (\d+)|Epilogue|Interlude) — (.+)$")
META = re.compile(r"^\*(When: .+)\*$")
CHANGES = re.compile(r"^\*\*Changes:\*\* (.+)$")
SCENE = re.compile(r"^- \*\*(\S+) (.+?)\.\*\* (.+?)(?: \*\(([^()]*)\)\*)?$")
CALL = re.compile(r"^\s+- \*Your call:\* (.+)$")
CHANGED = re.compile(r"^\s+- \*Changed:\* (.+)$")
FLAG = re.compile(r"^\s+- \*Flag:\* (.+)$")
FULL = {"where": re.compile(r"^\s+- \*When, where, who:\* (.+)$"), "moves": re.compile(r"^\s+- \*What changes:\* (.+)$"),
        "pictures": re.compile(r"^\s+- \*Shown:\* (.+)$"), "beat": re.compile(r"^\s+- \*Uncanny or dread:\* (.+)$")}
QUESTION = re.compile(r"^- \*\*(Q\d+)\.\*\* (.+?)(?: \*\(What I'd do: (.+)\)\*)?$")


def parse(text):
    data = {"parts": [], "questions": [], "changes": [], "side": SIDE}
    problems = []
    part = chap = scene = None
    section = "head"
    lines = text.split("\n")
    m = re.match(r"^# (.+)$", lines[0])
    data["title"] = m.group(1) if m else "Scene list"
    for n, raw in enumerate(lines[1:], start=2):
        line = raw.rstrip()
        if line.startswith(T_START):
            section = "tables"
            continue
        if line.startswith(T_END):
            section = "after"
            continue
        if section == "tables":
            continue
        if line.startswith("## "):
            m = PART.match(line)
            if m:
                part = {"id": "part" + m.group(2), "short": m.group(1), "title": line[3:], "paras": [], "chapters": []}
                data["parts"].append(part)
                chap = scene = None
                section = "part"
            elif line == "## Whole-story questions":
                section = "questions"
            elif line == "## What changed in this revision":
                section = "changes"
            else:
                section = "other"
            continue
        if section == "questions":
            m = QUESTION.match(line)
            if m:
                data["questions"].append({"id": m.group(1), "text": m.group(2), "rec": m.group(3) or ""})
            elif line.startswith("- "):
                problems.append(f"line {n}: question not in shape: {line[:60]}")
            continue
        if section == "changes":
            if line.startswith("- "):
                data["changes"].append(re.sub(r"[*`]", "", line[2:]))
            continue
        if section != "part":
            continue
        m = CHAP.match(line)
        if m:
            label = m.group(1)
            cid = "ch" + m.group(2) if m.group(2) else label.lower()
            chap = {"id": cid, "label": label, "title": m.group(3), "when": "", "whose": "", "closeness": "",
                    "cast": [], "uncanny": "", "changes": "", "scenes": [], "counts": {}}
            part["chapters"].append(chap)
            scene = None
            continue
        if chap is None:
            if line.strip():
                part["paras"].append(line.strip())
            continue
        m = META.match(line)
        if m:
            for bit in m.group(1).split(" · "):
                k, _, v = bit.partition(": ")
                k = k.strip().lower()
                if k == "when":
                    chap["when"] = v
                elif k == "whose":
                    chap["whose"] = v
                elif k == "closeness":
                    chap["closeness"] = v
                elif k == "uncanny":
                    chap["uncanny"] = v
                elif k == "cast":
                    for c in [x.strip() for x in v.split(",")]:
                        name = FIVE.get(c, c)
                        if name not in FIVE.values() and name not in SIDE:
                            problems.append(f"line {n}: unknown cast name {c!r}")
                        chap["cast"].append(name)
                else:
                    problems.append(f"line {n}: unknown chapter field {k!r}")
            continue
        m = CHANGES.match(line)
        if m:
            chap["changes"] = m.group(1)
            continue
        m = SCENE.match(line)
        if m:
            tags = [t.strip() for t in (m.group(4) or "").split("·") if t.strip()]
            head = ""
            for t in tags:
                if t.startswith("head:"):
                    if t[5:] not in HEADS:
                        problems.append(f"line {n}: unknown head {t!r} on {m.group(1)}")
                    elif head:
                        problems.append(f"line {n}: two head tags on {m.group(1)}")
                    else:
                        head = t[5:]
                    continue
                base = "CG" if t.startswith("CG×") else t
                if base not in KNOWN_TAGS and not re.match(r"^SB\w+$", t):
                    problems.append(f"line {n}: unknown tag {t!r} on {m.group(1)}")
                if base in SCREEN:
                    k = int(t[3:]) if t.startswith("CG×") else 1
                    chap["counts"][base] = chap["counts"].get(base, 0) + k
            scene = {"id": m.group(1), "title": m.group(2), "line": m.group(3), "tags": [t for t in tags if not t.startswith("head:")],
                     "head": head, "shown": shown(tags), "call": "", "changed": "", "flag": "",
                     "where": "", "moves": "", "pictures": "", "beat": ""}
            chap["scenes"].append(scene)
            continue
        m = CALL.match(raw)
        if m and scene is not None:
            scene["call"] = m.group(1)
            continue
        m = CHANGED.match(raw)
        if m and scene is not None:
            scene["changed"] = m.group(1)
            continue
        m = FLAG.match(raw)
        if m and scene is not None:
            scene["flag"] = m.group(1)
            continue
        hit = False
        for key, rx in FULL.items():
            m = rx.match(raw)
            if m and scene is not None:
                scene[key] = m.group(1)
                hit = True
                break
        if hit:
            continue
        if line.startswith("- ") or line.startswith("  - "):
            problems.append(f"line {n}: list item not in shape: {line[:70]}")
    return data, problems


def shown(tags):
    """How a scene is shown, in words, from its screen tags (plain sprites if none)."""
    t = set("CG" if x.startswith("CG×") else x for x in tags)
    bits = []
    ink_cg = "ink" in t and "insert" not in t and "CG" in t  # a dream or flash of the old life, as one picture
    if "ink" in t and not ink_cg:
        bits.append("brush-and-ink manga")
    elif "gag" in t:
        bits.append("gag manga")
    elif "insert" in t:
        bits.append("manga")
    if "song" in t:
        bits.append("music sequence")
    elif "anim" in t:
        bits.append("animation attempt")
    if "CG" in t:
        bits.append("CG in brush and ink" if ink_cg else "CG")
    if "imagined" in t:
        bits.append("imagined")
    return " + ".join(bits) if bits else "sprites"


def check(data):
    problems, seen = [], set()
    for p in data["parts"]:
        if not p["paras"]:
            problems.append(f"{p['short']}: no paragraph")
        for c in p["chapters"]:
            for f in ("when", "whose", "changes"):
                if not c[f]:
                    problems.append(f"{c['label']}: no {f}")
            if not c["cast"]:
                problems.append(f"{c['label']}: no cast")
            if not c["scenes"]:
                problems.append(f"{c['label']}: no scenes")
            for s in c["scenes"]:
                if s["id"] in seen:
                    problems.append(f"duplicate scene ID {s['id']}")
                seen.add(s["id"])
                if not any(t in ("Built", "D", "Map", "P") or t.startswith("SB") for t in s["tags"]):
                    problems.append(f"{s['id']}: no source tag")
                if data.get("need_heads") and not s["head"]:
                    problems.append(f"{s['id']}: no head tag")
                if ("flag" in s["tags"]) != bool(s["flag"]):
                    problems.append(f"{s['id']}: the flag tag and the Flag line must come together")
                if data.get("full"):
                    for key, label in (("where", "When, where, who"), ("moves", "What changes")):
                        if not s[key]:
                            problems.append(f"{s['id']}: no '{label}' line")
                    if s["shown"] != "sprites" and not s["pictures"]:
                        problems.append(f"{s['id']}: shown as {s['shown']} but no 'Shown' line")
                    if ("uncanny" in s["tags"] or "dread" in s["tags"]) and not s["beat"]:
                        problems.append(f"{s['id']}: tagged uncanny or dread but no 'Uncanny or dread' line")
                    if ("Rev" in s["tags"]) != bool(s["changed"]):
                        problems.append(f"{s['id']}: the Rev tag and the Changed line must come together")
            c["heads"] = {h: sum(1 for s in c["scenes"] if s["head"] == h) for h in HEAD_ORDER}
    return problems


def chapters(data):
    return [c for p in data["parts"] for c in p["chapters"]]


def md_tables(data):
    chs = chapters(data)
    out = []
    cols = list(FIVE.values()) + SIDE
    out.append("### Who is in each chapter")
    out.append("| Ch | " + " | ".join(cols) + " |")
    out.append("|---|" + "---|" * len(cols))
    for c in chs:
        out.append(f"| {c['label']} | " + " | ".join("●" if n in c["cast"] else "" for n in cols) + " |")
    out.append("")
    out.append("### The triangle, and the uncanny and dread beats")
    out.append("| Ch | Whose chapter | Natsuki and Kōhei | Uncanny or dread, and whose |")
    out.append("|---|---|---|---|")
    for c in chs:
        out.append(f"| {c['label']} | {c['whose']} | {c['closeness']} | {c['uncanny']} |")
    out.append("")
    out.append("### On screen: CGs, inserts and the rest")
    names = {"CG": "CGs", "insert": "Manga inserts", "gag": "Gag inserts", "anim": "Animation attempts", "imagined": "Imagined scenes"}
    out.append("| Ch | " + " | ".join(names[k] for k in SCREEN) + " |")
    out.append("|---|" + "---|" * len(SCREEN))
    tot = {k: 0 for k in SCREEN}
    for c in chs:
        for k in SCREEN:
            tot[k] += c["counts"].get(k, 0)
        out.append(f"| {c['label']} | " + " | ".join(str(c["counts"].get(k, "") or "") for k in SCREEN) + " |")
    out.append("| **Total** | " + " | ".join(f"**{tot[k]}**" for k in SCREEN) + " |")
    out.append("")
    if any(s["head"] for c in chs for s in c["scenes"]):
        out.append("### Point of view: whose head we are in, by chapter")
        out.append("| Ch | Scenes | " + " | ".join(HEADS[h].capitalize() if h == "none" else HEADS[h] for h in HEAD_ORDER) + " |")
        out.append("|---|---|" + "---|" * len(HEAD_ORDER))
        tot = {h: 0 for h in HEAD_ORDER}
        for c in chs:
            hs = {h: sum(1 for s in c["scenes"] if s["head"] == h) for h in HEAD_ORDER}
            for h in HEAD_ORDER:
                tot[h] += hs[h]
            out.append(f"| {c['label']} | {len(c['scenes'])} | " + " | ".join(str(hs[h] or "") for h in HEAD_ORDER) + " |")
        out.append(f"| **Total** | **{sum(tot.values())}** | " + " | ".join(f"**{tot[h]}**" for h in HEAD_ORDER) + " |")
        out.append("")
        out.append("### How each scene is shown, in total")
        kinds = {}
        for c in chs:
            for s in c["scenes"]:
                kinds[s["shown"]] = kinds.get(s["shown"], 0) + 1
        out.append("| Shown as | Scenes |")
        out.append("|---|---|")
        for k2, v in sorted(kinds.items(), key=lambda kv: -kv[1]):
            out.append(f"| {k2} | {v} |")
        out.append("")
    flags = [(s["id"], s["flag"]) for c in chs for s in c["scenes"] if s["flag"]]
    out.append("### Flagged: something physical happens and there is no CG or manga")
    if flags:
        out.append("| Scene | What I'd give it |")
        out.append("|---|---|")
        for i, q in flags:
            out.append(f"| {i} | {q} |")
    else:
        out.append("None.")
    out.append("")
    out.append("### Every scene that needs the author's call, in story order")
    calls = [(s["id"], s["call"]) for c in chs for s in c["scenes"] if s["call"]]
    if calls:
        out.append("| Scene | Question |")
        out.append("|---|---|")
        for i, q in calls:
            out.append(f"| {i} | {q} |")
    else:
        out.append("None.")
    return "\n".join(out)


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    src, dst = Path(argv[1]), Path(argv[2])
    key = argv[argv.index("--key") + 1] if "--key" in argv else "pass1"
    text = src.read_text(encoding="utf-8")
    data, problems = parse(text)
    data["need_heads"] = any(s["head"] for c in chapters(data) for s in c["scenes"])
    data["full"] = "--full" in argv
    if "--coll" in argv:  # a new collection for the marks, so a revised page starts clean (the old marks stay in the old one)
        data["coll"] = argv[argv.index("--coll") + 1]
    problems += check(data)
    if "--readers" in argv:  # reader notes kept in their own file, one line per scene ID or chapter label
        notes = dict(re.findall(r"^- \*\*([^:*]+):\*\* (.+)$", Path(argv[argv.index("--readers") + 1]).read_text(encoding="utf-8"), re.M))
        used = set()
        for c in chapters(data):
            if c["label"] in notes:
                c["readers"] = notes[c["label"]]
                used.add(c["label"])
            for s in c["scenes"]:
                if s["id"] in notes:
                    s["readers"] = notes[s["id"]]
                    used.add(s["id"])
        problems += [f"reader note for {k!r} matches no scene or chapter" for k in notes if k not in used]
        data["readers"] = len(used)
    if "--tables" in argv:
        if T_START not in text or T_END not in text:
            problems.append("no table markers in the scene list")
        else:
            head, rest = text.split(T_START, 1)
            _, tail = rest.split(T_END, 1)
            text = head + T_START + "\n" + md_tables(data) + "\n" + T_END + tail
            src.write_text(text, encoding="utf-8")
    data["key"] = key
    data["heads"] = HEADS
    data["head_order"] = HEAD_ORDER
    data["short"] = "Ōzakura scenes"
    m = re.search(r"^\*\*Lede:\*\* (.+)$", text, re.M)
    data["lede"] = m.group(1) if m else ""
    template = (Path(__file__).parent / "page-template.html").read_text(encoding="utf-8")
    blob = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    html = template.replace("__TITLE__", data["title"].replace("&", "&amp;").replace("<", "&lt;")).replace("__DATA__", blob)
    dst.write_text(html, encoding="utf-8")
    chs = chapters(data)
    print(f"{len(data['parts'])} parts, {len(chs)} chapters, {sum(len(c['scenes']) for c in chs)} scenes, "
          f"{sum(1 for c in chs for s in c['scenes'] if s['call'])} calls, {len(data['questions'])} questions, "
          f"{sum(1 for c in chs for s in c['scenes'] if s['flag'])} flagged, "
          f"{sum(1 for c in chs for s in c['scenes'] if s['head'] and s['head'] != 'K')} outside Kōhei's head")
    for p in problems:
        print("PROBLEM:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
