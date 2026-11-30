"""Fill the Nov 29 candidate prompts (production/pipeline/review/candidates/) for one scoring run, stage by stage.

The candidates (handoff-planning-nov22 §4.1-§4.3, §4.7):
  fan1   reader, the author's favorites, lossy memory          (Opus)
  fan2   the same persona on a different model                 (Sonnet)
  wide   wider-audience reader, back after a gap (two lines)   (Opus)
  confusion   flags every unclear line, with the gap memory    (Sonnet)
  judge_opus, judge_sonnet     the taste judge, chapter held out of its profile
  triage_opus, triage_sonnet   the judge turning every report into one punch list
Readers read one chapter per sitting and carry only their own notes forward, so a build's earlier chapters are read
in earlier sittings (each build's own text). Stages, each after the one before has finished:
  A  first sittings; Ch1 builds' readers; the judges; Ch1 builds' confusion reader; the likes check (run 1)
  B  b3's Ch2 sitting; b2's readers; the gap readers and confusion readers for b2 and b3
  C  b3's readers
  D  one matcher per build on the candidates' reports
  E  triage (it reads the baseline run's kept checks plus this run's candidates)
  F  one matcher per build on the triage lists

Usage: python3 make_candidates.py SCRATCH RUN STAGE [TRIAGE_MODELS]   (after setup.sh SCRATCH; RUN is 1 or 2;
       TRIAGE_MODELS for stages E and F, e.g. "sonnet"; both by default)
Writes SCRATCH/c<RUN>/prompts/<STAGE>/*.md and a manifest (name, model, prompt) to launch one fresh agent per file:
  "Your instructions are in FILE. Read it and follow it exactly."
Run 1's triage reads baseline run A's kept checks (runs/2026-11-22-baseline), run 2's reads run B's (2026-11-22-run2).
"""
import json, os, re, shutil, subprocess, sys

K = os.path.dirname(os.path.abspath(__file__))
REVIEW = os.path.dirname(K)
CAND = os.path.join(REVIEW, "candidates")
S, RUN, STAGE = os.path.abspath(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
TRIAGE_MODELS = sys.argv[4].split(",") if len(sys.argv) > 4 else ["opus", "sonnet"]   # stages E and F
C = os.path.join(S, f"c{RUN}")
BASE = os.path.join(K, "runs", "2026-11-22-baseline" if RUN == 1 else "2026-11-22-run2")
BUILDS = json.load(open(os.path.join(K, "builds.json")))["builds"]
B = {b["id"]: b for b in BUILDS}
CHAP = {b["id"]: b["chapter"] for b in BUILDS}
MODEL = {"fan1": "opus", "fan2": "sonnet", "wide": "opus", "confusion": "sonnet",
         "judge_opus": "opus", "judge_sonnet": "sonnet", "triage_opus": "opus", "triage_sonnet": "sonnet", "match": "opus"}
PERSONA = {
    "fan": "You love *Blue Box*, *Muv-Luv*, *The Fragrant Flower Blooms with Dignity* and *Steins;Gate*, and you read "
           "romance manga and visual novels for the characters. You know only the few Japanese words most anime fans pick up.",
    "wide": "You read some manga and play a visual novel or two a year; you're not a genre expert, and you don't know Japanese."}
FIRST = "Nothing: this is the first chapter."
GAP = (" Then, under \"# A month later\", write the two lines you'd still remember a month from now. Nothing else "
       "carries over.")
ENVELOPE = """**Scoring run: read this first.** You are one check in a test of this project's review harness, run on an
older build of the Ōzakura visual novel. Work only with the files named below. Do not open anything under
`/home/claude/ozakura`, do not run git, and do not look for other reports, notes, punch lists, logs or later versions
of anything. Don't edit any file you were given to read.

---

"""


def quote(path):
    """The '> ' blocks of a prompt file, in order, as a list of prompts."""
    blocks, cur = [], []
    for l in open(path, encoding="utf-8").read().split("\n") + [""]:
        if l.startswith(">"):
            cur.append(l[2:] if l.startswith("> ") else l[1:])
        elif cur:
            blocks.append("\n".join(cur)); cur = []
    return blocks


READER, READER_MEM = quote(os.path.join(CAND, "reader.md"))
CONFUSION = quote(os.path.join(CAND, "confusion-reader.md"))[0]
JUDGE = quote(os.path.join(CAND, "taste-judge.md"))[0]
TRIAGE = quote(os.path.join(CAND, "taste-triage.md"))[0]


def chapters_of_packet(pdir):
    """Split a reader_view packet into chapters: {n: [part texts]} (a part split again at a chapter card)."""
    parts = sorted((f for f in os.listdir(pdir) if re.match(r"part\d+\.txt$", f)), key=lambda f: int(f[4:-4]))
    out, ch = {}, 1
    for f in parts:
        cur = []
        for line in open(os.path.join(pdir, f), encoding="utf-8").read().rstrip("\n").split("\n"):
            m = re.match(r"\[Chapter title card: Chapter (\d+)", line)
            if m and int(m.group(1)) != ch:
                if any(x.strip() for x in cur):
                    out.setdefault(ch, []).append("\n".join(cur))
                cur, ch = [], int(m.group(1))
            cur.append(line)
        if any(x.strip() for x in cur):
            out.setdefault(ch, []).append("\n".join(cur))
    return out


def sitting(bid, reader, label, chs):
    """A reader's folder for one sitting: the parts of chapters chs, renumbered, and the CGs they show."""
    d = os.path.join(C, "sit", bid, reader, label)
    if not os.path.isdir(d):
        src = os.path.join(S, "readers", bid, "r1")
        os.makedirs(d)
        chap = chapters_of_packet(src)
        parts = [p for n in chs for p in chap[n]]
        for i, p in enumerate(parts, 1):
            open(os.path.join(d, f"part{i}.txt"), "w", encoding="utf-8").write(p.strip() + "\n")
        for f in sorted(set(re.findall(r"image_\d+\.jpg", "\n".join(parts)))):   # only the CGs these parts show (Nov 29:
            shutil.copy(os.path.join(src, f), d)                               # readers opened later chapters' art)
    return d


def jview(bid):
    d = os.path.join(S, "jv", bid)
    if not os.path.isdir(d):
        b = B[bid]
        rv = os.path.join(S, b.get("reader_view_from") or bid, "production/pipeline/vn/reader_view.py")
        srcs = [os.path.join(S, bid, "production/pilot-v2/script", s) for s in b["scripts"]]
        subprocess.run([sys.executable, os.path.join(REVIEW, "judge_view.py"), rv, d] + srcs, check=True, stdout=subprocess.DEVNULL)
    return d


def profile(hold):
    p = os.path.join(S, "profiles", f"fold-ch{hold}.md")
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(subprocess.run(
            [sys.executable, os.path.join(REVIEW, "taste", "make_profile.py"), "--hold-out", str(hold)],
            check=True, capture_output=True, text=True).stdout)
    return p


class NotReady(Exception):
    pass


def notes_section(path, heading):
    if not os.path.exists(path):
        raise NotReady(path)
    t = open(path, encoding="utf-8").read()
    m = re.search(r"^#+\s*" + re.escape(heading) + r"\s*$(.*?)(?=^#\s|\Z)", t, re.M | re.S)
    if not m or not m.group(1).strip():
        raise NotReady(f"no '{heading}' in {path}")
    return m.group(1).strip()


def memory(bid, reader, before):
    """What `reader` carries into the sitting for chapter `before` of build bid."""
    if before == 1:
        return FIRST
    if reader in ("wide", "confusion"):
        two = notes_section(os.path.join(C, "sit", bid, "wide", "gap", "notes.md"), "A month later")
        return ("You read the earlier chapters a month or two ago. This is all you remember:\n\n" + two)
    n = notes_section(os.path.join(C, "sit", bid, reader, f"ch{before - 1}", "notes.md"), "Notes to self")
    return "You read the last chapter some days ago. All you have is your notes from then:\n\n" + n


MANIFEST = []


def ready(f, *a, **k):
    """Emit the prompt if what it depends on has been written; otherwise say so and skip it (rerun the stage later)."""
    try:
        f(*a, **k)
    except NotReady as e:
        print("not ready:", f.__name__, a, "->", e)


def emit(name, model, body, envelope=True):
    d = os.path.join(C, "prompts", STAGE)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name + ".md")
    open(p, "w", encoding="utf-8").write((ENVELOPE if envelope else "") + body)
    MANIFEST.append((name, model, p))


def reader_prior(bid, reader, ch, gap=False):
    chs = list(range(1, ch + 1)) if gap else [ch]
    d = sitting(bid, reader, "gap" if gap else f"ch{ch}", chs)
    mem = FIRST if (gap or ch == 1) else memory(bid, reader, ch)
    body = (READER_MEM.replace("{PERSONA}", PERSONA["wide" if reader == "wide" else "fan"]).replace("{DIR}", d)
            .replace("{MEMORY}", mem).replace("{NOTES}", os.path.join(d, "notes.md")).replace("{GAP}", GAP if gap else ""))
    if gap:
        body = body.replace("one chapter per sitting", "one chapter per sitting (this sitting covers the first "
                            f"{'chapter' if ch == 1 else str(ch) + ' chapters'})")
    emit(f"{bid}-{reader}-{'gap' if gap else 'ch' + str(ch)}", MODEL[reader], body)


def reader_test(bid, reader):
    ch = CHAP[bid]
    d = sitting(bid, reader, "test", [ch])
    out = os.path.join(C, "runs", bid, reader + ".md")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    body = (READER.replace("{PERSONA}", PERSONA["wide" if reader == "wide" else "fan"]).replace("{DIR}", d)
            .replace("{MEMORY}", memory(bid, reader, ch)).replace("{NOTES}", out))
    emit(f"{bid}-{reader}", MODEL[reader], body)


def confusion(bid):
    ch = CHAP[bid]
    d = os.path.join(C, "sit", bid, "confusion")
    os.makedirs(d, exist_ok=True)
    shutil.copy(os.path.join(jview(bid), f"ch{ch:02d}.txt"), d)
    out = os.path.join(C, "runs", bid, "confusion.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    body = (CONFUSION.replace("{CHAPTER}", os.path.join(d, f"ch{ch:02d}.txt")).replace("{MEMORY}", memory(bid, "confusion", ch))
            .replace("{OUT}", out))
    emit(f"{bid}-confusion", MODEL["confusion"], body)


def judge(bid, model, ch=None, out=None):
    ch = ch or CHAP[bid]
    jv = jview(bid)
    prof = profile(ch)
    earlier = ", ".join(f"`{os.path.join(jv, f'ch{n:02d}.txt')}`" for n in range(1, ch)) or "(none: this is the first chapter)"
    out = out or os.path.join(C, "runs", bid, f"judge-{model}.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cb = " A callback to an earlier chapter that doesn't restate what it calls back to." if "**P5.**" in open(prof).read() else ""
    body = (JUDGE.replace("{PROFILE}", prof).replace("{CHAPTER}", os.path.join(jv, f"ch{ch:02d}.txt"))
            .replace("{N}", str(ch)).replace("{OUTLINE}", os.path.join(S, bid, "production/pilot-v2/scene-outline.md"))
            .replace("{EARLIER}", earlier).replace("{CALLBACK}", cb).replace("{OUT}", out))
    emit(f"{bid}-judge_{model}" + (f"-likes-ch{ch}" if out and "likes" in out else ""), MODEL["judge_" + model], body)


def triage(bid, model):
    ch, R = CHAP[bid], os.path.join(C, "runs", bid)
    kd = os.path.join(S, "kept", f"run{RUN}", bid)   # copied out of the repo, which the triage may not open
    os.makedirs(kd, exist_ok=True)
    for f in ("continuity.md", "diagnosis.md", "onmodel.md", "build.md"):
        shutil.copy(os.path.join(BASE, bid, f), kd)
    shutil.copy(os.path.join(K, "runs", "2026-11-22-baseline", bid, "lint.txt"), kd)
    kept = [os.path.join(kd, f) for f in ("continuity.md", "diagnosis.md", "onmodel.md", "build.md", "lint.txt")]
    mine = [os.path.join(R, f) for f in ("fan1.md", "fan2.md", "wide.md", "confusion.json", f"judge-{model}.json")]
    for p in kept + mine:
        if not os.path.exists(p):
            sys.exit("missing " + p)
    names = ["continuity", "dialogue diagnosis", "on-model image check", "build review", "lint", "reader fan1",
             "reader fan2", "reader wide (back after a gap)", "confusion reader", "taste judge"]
    reps = "; ".join(f"{n} `{p}`" for n, p in zip(names, kept + mine))
    body = (TRIAGE.replace("{PROFILE}", profile(ch)).replace("{CHAPTER}", os.path.join(jview(bid), f"ch{ch:02d}.txt"))
            .replace("{REPORTS}", reps).replace("{OUT_PUNCH}", os.path.join(R, f"triage-{model}-punch.json"))
            .replace("{OUT_OTHER}", os.path.join(R, f"triage-{model}-other.json")))
    emit(f"{bid}-triage_{model}", MODEL["triage_" + model], body)


def matcher(bid, files, extra):
    mq = quote(os.path.join(K, "matcher.md"))[0]
    R = os.path.join(C, "runs", bid)
    rep = ", ".join(f"`{f}` (check `{n}`)" for n, f in files)
    names = ", ".join(f"`{n}`" for n, _ in files)
    old_rep = re.search(r"\*\*The harness reports on this build\*\*.*?\n", mq).group(0)
    mq = mq.replace(old_rep, f"**The harness reports on this build** (all in `{R}`): {rep}. If a report is missing, say so and "
                    "treat that check as having raised nothing. The build's scripts are in `{SCRIPTS}` if you need to look up a "
                    "line ID or its text.\n")
    mq = re.sub(r"Checks are named [^.]*\.", f"Checks are named {names}.", mq)
    mq = mq.replace("For each row give the check", extra + " For each row give the check")
    out = os.path.join(R, ("triage-" if "triage" in files[0][0] else "") + "match.json")
    gt = os.path.join(S, "ground-truth-nov22.json")   # the matcher sees the ground truth exactly as the baseline's did
    if not os.path.exists(gt):
        open(gt, "w", encoding="utf-8").write(subprocess.run(["git", "-C", K, "show", "e1de71f:production/pipeline/review/score/ground-truth.json"],
                                                              check=True, capture_output=True, text=True).stdout)
    mq = (mq.replace("{BUILD}", bid).replace("{GROUND_TRUTH}", gt)
          .replace("{SCRIPTS}", os.path.join(S, bid, "production/pilot-v2/script/")).replace("{OUT}", out))
    emit(f"{bid}-{'triage-' if 'triage' in out else ''}match", MODEL["match"],
         "Don't open anything under /home/claude/ozakura, and don't run git.\n\n" + mq,
         envelope=False)


def main():
    b0, b1, b2, b3 = (b["id"] for b in BUILDS)
    if STAGE == "A":
        for bid in (b2, b3):
            for r in ("fan1", "fan2"):
                reader_prior(bid, r, 1)
        reader_prior(b2, "wide", 1, gap=True); reader_prior(b3, "wide", 2, gap=True)
        for bid in (b0, b1):
            for r in ("fan1", "fan2", "wide"):
                reader_test(bid, r)
            confusion(bid)
        for bid in (b0, b1, b2, b3):
            for m in ("opus", "sonnet"):
                judge(bid, m)
        if RUN == 1:   # the likes check: the judge on approved text he praised (Ch1-2 as in b3), once per model
            for m in ("opus", "sonnet"):
                for ch in (1, 2):
                    judge(b3, m, ch=ch, out=os.path.join(C, "likes", f"judge-{m}-ch{ch}.json"))
    elif STAGE == "B":
        for r in ("fan1", "fan2"):
            ready(reader_prior, b3, r, 2); ready(reader_test, b2, r)
        for bid in (b2, b3):
            ready(reader_test, bid, "wide"); ready(confusion, bid)
    elif STAGE == "C":
        for r in ("fan1", "fan2"):
            ready(reader_test, b3, r)
    elif STAGE == "D":
        extra = ("For the readers (`fan1`, `fan2`, `wide`), a finding is anything their notes present as a problem: a passage "
                 "they skimmed or found boring, a joke marked flat, too long or not sure it was a joke, a line that explained "
                 "itself or tried too hard, a hint they found heavy-handed, a confusion, a text/art mismatch; liking something "
                 "is not a finding. For `confusion`, every entry is a finding. For the judges, every entry in `findings` is a "
                 "finding (their `jokes` and `keep` lists are not separate findings).")
        for bid in (b0, b1, b2, b3):
            R = os.path.join(C, "runs", bid)
            matcher(bid, [("fan1", f"{R}/fan1.md"), ("fan2", f"{R}/fan2.md"), ("wide", f"{R}/wide.md"),
                          ("confusion", f"{R}/confusion.json"), ("judge_opus", f"{R}/judge-opus.json"),
                          ("judge_sonnet", f"{R}/judge-sonnet.json")], extra)
    elif STAGE == "E":
        for bid in (b0, b1, b2, b3):
            for m in TRIAGE_MODELS:
                triage(bid, m)
    elif STAGE == "F":
        extra = "For these punch lists, every entry in each file is a finding."
        for bid in (b0, b1, b2, b3):
            R = os.path.join(C, "runs", bid)
            matcher(bid, [x for m in TRIAGE_MODELS for x in ((f"triage_{m}", f"{R}/triage-{m}-punch.json"),
                                                            (f"triage_{m}_other", f"{R}/triage-{m}-other.json"))], extra)
    with open(os.path.join(C, "prompts", STAGE, "manifest.tsv"), "w") as f:
        f.writelines(f"{n}\t{m}\t{p}\n" for n, m, p in MANIFEST)
    print(f"run {RUN} stage {STAGE}: {len(MANIFEST)} prompts")
    for n, m, p in MANIFEST:
        print(f"{m}\t{p}")


if __name__ == "__main__":
    main()
