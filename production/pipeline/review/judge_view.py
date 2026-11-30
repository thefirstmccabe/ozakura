"""The reader-visible text with stable line IDs, one file per chapter: what the taste judge and the confusion reader
read (Planning, Nov 29). It runs a build's own reader_view.py, so names, glosses and translator's notes show
exactly as a reader sees them, and puts each line's ID in front of it:

    c3_0080 | It lands somewhere I wasn't guarding.         (narration as reader_view shows it)

Lines with no ID (backgrounds, sprites on stage, captions) keep reader_view's [brackets]. A file per chapter, from the
chapter title card to the next one; the cold open and prologue go with Ch1. CG names stay neutral (image_NN.jpg).

Usage: python3 judge_view.py READER_VIEW_PY OUT_DIR src1.ozs [src2.ozs ...]
       READER_VIEW_PY is the build's own production/pipeline/vn/reader_view.py. Writes OUT_DIR/ch01.txt, ch02.txt…
"""
import os, re, shutil, subprocess, sys, tempfile

ID_TAG = re.compile(r"\s+#((?:p|c\d+)_\d{4}[a-z]?)\s*$")
MARK = re.compile(r"\s*⟦((?:p|c\d+)_\d{4}[a-z]?)⟧\s*")
SAY = re.compile(r'^(\w+(?:<\w+>)?(?:\(\w+\))?:\s*")')


def carry(body, lid):
    """Put the ID inside the line's own text, where every version of reader_view passes it through (Nov 29: the
    pre-Nov 1 versions drop comment lines, so a separate marker line doesn't survive)."""
    if body.lstrip().startswith(">"):
        return body.replace(">", f"> ⟦{lid}⟧ ", 1)
    m = SAY.match(body)
    if m:
        return body[:m.end()] + f"⟦{lid}⟧ " + body[m.end():]
    if body.lstrip().startswith("@"):
        return body + f" ⟦{lid}⟧"
    return body
CARD = re.compile(r"^\[Chapter title card: Chapter (\d+)")


def main():
    rv, out, srcs = sys.argv[1], sys.argv[2], sys.argv[3:]
    tmp = tempfile.mkdtemp()
    for i, src in enumerate(srcs):
        lines = []
        for raw in open(src, encoding="utf-8"):
            s = raw.rstrip("\n")
            m = ID_TAG.search(s)
            lines.append((carry(s[:m.start()], m.group(1)) + s[m.start():] + "\n") if m and not s.lstrip().startswith("#") else raw)
        open(os.path.join(tmp, os.path.basename(src)), "w", encoding="utf-8").writelines(lines)
    notes = os.path.join(os.path.dirname(os.path.abspath(srcs[0])), "notes.txt")
    if os.path.exists(notes):
        shutil.copy(notes, tmp)
    pv = os.path.join(tmp, "view")
    subprocess.run([sys.executable, rv, pv] + [os.path.join(tmp, os.path.basename(s)) for s in srcs],
                   check=True, stdout=subprocess.DEVNULL)
    parts = sorted((f for f in os.listdir(pv) if f.startswith("part")), key=lambda f: int(f[4:-4]))
    chapters, ch = {}, 1
    for f in parts:
        for line in open(os.path.join(pv, f), encoding="utf-8").read().split("\n"):
            m, body = MARK.search(line), line
            if m:
                pre, post = line[:m.start()], line[m.end():]
                join = "" if (not pre or not post or pre.endswith(('"', "(", "[")) or post.startswith(('"', "]", ")"))) else " "
                body = pre + join + post
                line = f"{m.group(1)} | {body}"
            c = CARD.match(body)
            if c:
                ch = int(c.group(1))
            if not line.strip():
                continue
            chapters.setdefault(ch, []).append(line)
        chapters.setdefault(ch, []).append("")   # scene break
    os.makedirs(out, exist_ok=True)
    for n, ls in chapters.items():
        open(os.path.join(out, f"ch{n:02d}.txt"), "w", encoding="utf-8").write("\n".join(ls).strip() + "\n")
    shutil.rmtree(tmp)
    print(f"{len(chapters)} chapters -> {out}")


if __name__ == "__main__":
    main()
