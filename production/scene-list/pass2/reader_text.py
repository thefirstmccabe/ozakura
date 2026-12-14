#!/usr/bin/env python3
"""Plain reading text for Pass 2's outline readers, from a Part written in full.

    python3 production/scene-list/pass2/reader_text.py production/scene-list/pass2/part1.md [--part N]

A reader gets, for each scene: its number and title; when and where it is and who is in it; what
happens; and, in square brackets, whose side it is told from when that isn't Kōhei's and how it is
shown when that isn't ordinary scenes. Everything else is dropped, because it would tell a reader
what the planner intends or is unsure about: the header, the Part paragraph, each chapter's cast
line and "Changes" line, and every scene's What changes, Shown, Uncanny or dread, Changed and
Your call lines, and the tags.

STOPS says where each Part's reading text is cut into sittings. READER_EDITS are the few places
where a scene's own text speaks to the planner; each is keyed by scene and must match, so an edit
can't silently stop applying when the scene is reworded.
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import build_page  # noqa: E402

HEADS = {"Na": "told from Nanoha's side", "Nt": "told from Natsuki's side", "T": "told from Takatsuki's side",
         "A": "told from Akane's side", "Kz": "told from Kazuo's side", "none": "seen from outside"}

# a new sitting starts after each of these chapters
STOPS = {"part1.md": ["Ch 4"], "part2.md": ["Ch 11"], "part3.md": ["Ch 18"],
         "part4.md": ["Ch 24", "Ch 27", "Ch 30"]}

READER_EDITS = {
    "part1.md": [
        ("P.1", "line", ", and nothing that shows who the woman in the dream is", ""),
        ("P.1", "line", "the new title art", "the title art"),
        ("P.1", "line", ", and holds there with one button to begin", ""),
        ("P.1", "where", " A first visit runs a bare start screen, Chapter 0, the credits, the title; later visits open on the title, with Continue and a way to replay the opening.", ""),
        ("6.5", "line", " We don't show whose they were.", ""),
    ],
    "part2.md": [
        ("8.6", "line", "It doesn't answer; it never will.", "It doesn't answer."),
        ("16.7", "line", " He will keep doing this, most nights, all autumn.", ""),
    ],
    "part3.md": [
        ("17.6", "line", "From her side, one full page. ", ""),
        ("18.6", "line", "The last page of the night, and the first time we are in her head since he rang. ", ""),
        ("20.1a", "line", "Inside, without him: a short manga in nobody's head. ", "Inside, without him. "),
        ("20.4", "line", "One manga sequence through 20.6, in her words. ", ""),
    ],
    "part4.md": [
        ("25.4", "line", "In her head, and told plainly. ", "In her head. "),
        ("25.6", "line", "Both girls go to sleep, and we don't yet know whose night this is. ", "Both girls go to sleep. "),
        ("25.6", "line", " From behind her eyes it could be either girl.", ""),
        ("25.10", "line", " The reader has just seen both.", ""),
        ("26.5", "line", "In her head, which from here on is mostly emoji. ", "In her head, which is mostly emoji. "),
    ],
}


def shown(tags):
    t = set("CG" if x.startswith("CG×") else x for x in tags)
    if "ink" in t:
        return "brush-and-ink manga" if "insert" in t or "CG" not in t else "a picture in brush and ink"
    if "gag" in t:
        return "comic manga"
    if "insert" in t:
        return "manga"
    if "song" in t:
        return "a music sequence"
    if "imagined" in t:
        return "partly imagined"
    return ""


def clean(s):
    s = re.sub(r"\s*\[P[^\]]*\]", "", s)
    return s.replace(" (built)", "").strip()


def parts(path):
    name = os.path.basename(path)
    data, problems = build_page.parse(open(path, encoding="utf-8").read())
    if problems:
        sys.exit("\n".join(problems))
    edits = list(READER_EDITS.get(name, []))
    used = set()
    out, stops = [[]], STOPS.get(name, [])
    for ch in build_page.chapters(data):
        out[-1].append(f"\n\n{ch['label']}: {ch['title']}  ({ch['when']})")
        for s in ch["scenes"]:
            line, where = s["line"], s["where"]
            for k, (sid, field, a, b) in enumerate(edits):
                if sid != s["id"]:
                    continue
                src = line if field == "line" else where
                if a not in src:
                    sys.exit(f"{sid}: reader edit no longer matches: {a[:50]!r}")
                used.add(k)
                if field == "line":
                    line = line.replace(a, b)
                else:
                    where = where.replace(a, b)
            notes = [x for x in (HEADS.get(s["head"], ""), shown(s["tags"])) if x]
            out[-1].append(f"\n{s['id']} {s['title']}")
            if where:
                out[-1].append(f"({clean(where)})")
            out[-1].append(clean(line) + (f" [{'; '.join(notes)}]" if notes else ""))
        if ch["label"] in stops:
            out.append([])
    if len(used) != len(edits):
        sys.exit("a reader edit names a scene that isn't in this file")
    return out


def main(argv):
    ps = parts(argv[1])
    if "--part" in argv:
        print("\n".join(ps[int(argv[argv.index("--part") + 1]) - 1]).strip())
        return
    for k, p in enumerate(ps, 1):
        print("\n".join(p).strip())
        print(f"\n===== STOP {k} =====\n")


if __name__ == "__main__":
    main(sys.argv)
