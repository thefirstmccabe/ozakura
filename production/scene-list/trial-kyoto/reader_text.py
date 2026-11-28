#!/usr/bin/env python3
"""Plain reading text for outline readers, from a scene list, in five parts with stops.

    python3 production/scene-list/trial-kyoto/reader_text.py <scene-list.md> [--part N]

It keeps chapter headings and scenes, and drops everything that would tell a reader what is coming
or what the author is unsure about: the header, the Part paragraphs, each chapter's "Changes" line
and cast line, the Changed and Your call notes, the tags, the questions and the tables. After each
scene it says, in plain words, whose side it is told from when that isn't Kōhei's, and how it is
shown when that isn't ordinary scenes. Without --part it prints all five parts with STOP lines.
"""
import re
import sys

SCENE = re.compile(r"^- \*\*(\S+) ([^*]+?)\.\*\* (.*) \*\(([^()]*)\)\*$")
HEADS = {"Na": "Nanoha's side", "Nt": "Natsuki's side", "T": "Takatsuki's side", "A": "Akane's side", "Kz": "Kazuo's side", "none": "seen from outside"}
AUTHOR_NOTES = [
    (" She has known who she was since summer, and doesn't say so; he doesn't ask.", ""),
    ("The last page of the night, and the last time we are in her head until the girls' talk (Ch37): she types", "The last page of the night: she types"),
    # a note to the author, in both lists (added by the reader-test thread, Nov 28)
    (" Your idea, after the rain lead-in to the church scene in Cowboy Bebop; you'll come back to it.", ""),
]
STOP_AFTER = {"Ch 24": 1, "Ch 27": 2, "Interlude": 3, "Ch 35": 4}  # part 5 runs to the end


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


def parts(path):
    out, cur, label = [[]], 0, None
    for line in open(path, encoding="utf-8").read().split("\n"):
        if line.startswith("## Whole-story questions"):
            break
        m = re.match(r"^### ((?:Ch \d+)|Interlude|Epilogue) — (.*)$", line)
        if m:
            if label in STOP_AFTER:
                out.append([])
            label = m.group(1)
            out[-1].append(f"\n{m.group(1)}: {m.group(2)}")
            continue
        if label and line.startswith("*When:"):
            out[-1].append("(" + line.split("·")[0].strip("* ").replace("When: ", "") + ")")
            continue
        m = SCENE.match(line)
        if m and label:
            sid, title, body, tagstr = m.groups()
            tags = [t.strip() for t in tagstr.split("·")]
            body = re.sub(r"\s*\[P[^\]]*\]", "", body)
            for note in AUTHOR_NOTES:  # lines in the list of record that tell the planner what the reader must not know yet
                body = body.replace(note[0], note[1])
            notes = [x for x in (HEADS.get(tags[0][5:], ""), shown(tags)) if x]
            out[-1].append(f"{sid} {title}. {body}" + (f" [{'; '.join(notes)}]" if notes else ""))
    return out


def main(argv):
    ps = parts(argv[1])
    if len(ps) != 5:
        sys.exit(f"expected 5 parts, got {len(ps)}")
    if "--part" in argv:
        print("\n".join(ps[int(argv[argv.index("--part") + 1]) - 1]).strip())
        return
    for k, p in enumerate(ps, 1):
        print("\n".join(p).strip())
        print(f"\n===== STOP {k} =====\n")


if __name__ == "__main__":
    main(sys.argv)
