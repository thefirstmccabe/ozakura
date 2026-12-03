"""Build the A/B page (Planning, Nov 30): compile each draft with the game's compiler, drop music and sound (the A/B
is text only), copy only the art the drafts use, and fill index.html with the rounds under blind labels.

Usage: python3 build.py   (from /home/claude/ab1; reads drafts/*.ozs and key.json, writes site/)
key.json is made once (random ids and a random order per round) and kept, so the page is stable between builds.
"""
import json, os, re, secrets, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/ozakura"
COMPILER = f"{REPO}/production/pipeline/vn/compile_script.py"
NOTES = f"{REPO}/production/pilot-v2/script/notes.txt"
SITE = os.path.join(HERE, "site")
G4 = {"group": "ch4", "groupTitle": "Chapter 4 (new to you)",
      "groupNote": "Pictures are stand-ins where Chapter 4's art doesn't exist yet. Judge the writing."}
G2 = {"group": "ch2", "groupTitle": "Earlier rounds: Chapter 2 (optional)", "optional": True,
      "groupNote": "Scenes you've already read in the built chapter, kept as you asked. Pick on how each reads, not how close it is to the chapter."}
G1 = {"group": "fp", "groupTitle": "First person (a trial)", "optional": True, "named": True,
      "groupNote": "Each interlude as it is now, and in the girl's own first person (present tense, like Kōhei's chapters). Not blind: read both and tell the Planning thread what you think."}
FP = "Now (third person)", "First person"
ROUNDS = [
    # Dec 3 (author, 8:20 am): "I do want to see some interlude scenes written in first person to see what I think"
    {"id": "r5", "title": "Nanoha's interlude, Chapter 1", **G1, "where": "As built, and rewritten in her first person.",
     "ask": "Which reads better to you?", "drafts": ["fp-now-ch1", "fp-ch1"], "names": dict(zip(["fp-now-ch1", "fp-ch1"], FP))},
    {"id": "r6", "title": "Natsuki's interlude, Chapter 2", **G1, "where": "As built, and rewritten in her first person.",
     "ask": "Which reads better to you?", "drafts": ["fp-now-ch2", "fp-ch2"], "names": dict(zip(["fp-now-ch2", "fp-ch2"], FP))},
    {"id": "r7", "title": "Nanoha's interlude, Chapter 4 (4.4)", **G1,
     "where": "Your pick from the A/B, and the same draft in her first person with the retelling of the study scene cut.",
     "ask": "Which reads better to you?", "drafts": ["nf-opus", "fp-4.4"], "names": dict(zip(["nf-opus", "fp-4.4"], FP))},
    # Session 2 (Dec 1): Ch4 scenes he hasn't read (author: test on unread scenes; keep the old rounds)
    {"id": "r3", "title": "Group study at the Fujisawas'", **G4, "brief": "s2/brief-study.md",
     "where": "Chapter 4, scenes 4.1–4.2: Natsuki's first visit to Kōhei's house. Stand-ins: the kitchen for the living room, Natsuki in her track jacket; Takatsuki has no picture yet.",
     "ask": "Which version did you enjoy more?", "drafts": ["st-oneliners", "st-situation", "st-extended"]},
    {"id": "r4", "title": "Interlude: Nanoha", **G4, "brief": "s2/brief-interlude.md",
     "where": "Chapter 4, scene 4.4: Nanoha that night, and the first childhood flashback. Stand-ins: the houses at night for her room, the tree by day for the flashback; the children have no pictures yet.",
     "ask": "Which version did you enjoy more?", "drafts": ["nf-fable", "nf-opus", "nf-gemini", "nf-grok"]},
    # Session 1 (Nov 30): Ch2 scenes he had already read
    {"id": "r1", **G2, "title": "Tuesday night at Kitchen Komugi",
     "where": "Chapter 2, scene 2.1: Natsuki finds Kōhei at work and stays until close.",
     "ask": "Which version did you enjoy more?", "drafts": ["rs-oneliners", "rs-situation", "rs-extended"]},
    {"id": "r2", "title": "The bridge at dusk",
     "where": "Chapter 2, scene 2.7: their first walk alone, right after the catch.",
     "ask": "Which version did you enjoy more?", "drafts": ["br-fable", "br-opus", "br-sonnet", "br-gemini-carbon", "br-grok"], **G2},   # Dec 3: Gemini 4 Carbon replaces Argon; Sonnet added (author)
]
# Session 2's flashback has child speakers the game's compiler doesn't know yet; the A/B compiles with a copy that adds them
# (Production's compiler is not changed). They show no picture and no face window.
EXTRA_SPEAKERS = {"kohei_child": "Kōhei", "nanoha_child": "Nanoha"}


def key():
    """Random ids and a random order per round, made once and kept. A round whose list of drafts has changed is
    reshuffled with fresh ids (and the old labels kept under "_retired"), so earlier labels give nothing away."""
    p = os.path.join(HERE, "key.json")
    k = json.load(open(p)) if os.path.exists(p) else {
        "_about": "Blind labels for the Nov 30 A/B (session 1). Don't show the author before he has picked.", "rounds": {}}
    changed = False
    for r in ROUNDS:
        cur = k["rounds"].get(r["id"])
        if cur and sorted(x["draft"] for x in cur) == sorted(r["drafts"]):
            continue
        if cur:
            ret = k.setdefault("_retired", {}).get(r["id"])
            ret = ret if isinstance(ret, list) else ([{"labels": ret}] if ret else [])
            k["_retired"][r["id"]] = ret + [{"retired": "when its drafts changed", "labels": cur}]   # Dec 3: keep every earlier key
        ds = list(r["drafts"])
        order = []
        while ds:
            order.append(ds.pop(0 if r.get("names") else secrets.randbelow(len(ds))))   # named rounds aren't blind: fixed order
        k["rounds"][r["id"]] = [{"draft": d, "v": secrets.token_hex(3), "label": r["names"][d] if r.get("names") else "ABCDEF"[i]}
                                for i, d in enumerate(order)]
        changed = True
    if changed:
        json.dump(k, open(p, "w"), indent=1)
    return k


def compiler():
    src = open(COMPILER, encoding="utf-8").read()
    anchor = 'SPEAKERS = {"kohei": "Kōhei",'
    assert src.count(anchor) == 1
    src = src.replace(anchor, "SPEAKERS = {" + ", ".join(f'"{k}": "{v}"' for k, v in EXTRA_SPEAKERS.items()) + ', "kohei": "Kōhei",')
    out = os.path.join(tempfile.mkdtemp(), "compile_script_ab.py")
    open(out, "w", encoding="utf-8").write(src)
    return out


def compile_draft(path):
    tmp = tempfile.mkdtemp()
    src = os.path.join(tmp, os.path.basename(path))
    shutil.copy(path, src)
    shutil.copy(NOTES, tmp)
    out, voice = os.path.join(tmp, "script.json"), os.path.join(tmp, "voice.json")
    r = subprocess.run([sys.executable, COMPILER_AB, out, voice, src], capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(out):
        raise SystemExit(f"compile failed for {path}:\n{r.stdout}\n{r.stderr}")
    j = json.load(open(out))
    j["script"] = [c for c in j["script"] if c.get("t") not in ("bgm", "sfx")]
    return j, (r.stdout + r.stderr).strip()


def art_of(j):
    """Backgrounds, CGs and sprites the script shows, and the face windows it can show (Kōhei's and any face-window
    line's own; plus every face crop of a sprite it shows, since a character off stage speaks in that face)."""
    need = set()
    faces = os.listdir(f"{REPO}/v2/img/face")
    for c in j["script"]:
        if c.get("t") == "say" and c.get("who") == "kohei":
            need.add(f"img/face/kohei_{c.get('face') or 'neutral'}.webp")
        elif c.get("t") == "say" and c.get("face"):
            need.add(f"img/face/{c['who']}_{c['face']}.webp")
        if c.get("t") == "show" and c.get("spr"):
            need |= {f"img/face/{f}" for f in faces if f.startswith(c["spr"].rsplit("_", 1)[0] + "_")}
            need |= {f"img/ch/{f}" for f in os.listdir(f"{REPO}/v2/img/ch") if f.startswith(c["spr"].rsplit("_", 1)[0] + "_")}
    for c in j["script"]:
        t = c.get("t")
        if t in ("bg", "cg", "anim") and c.get("name") and c["name"] not in ("black", "white", "-"):
            need.add(f"img/bg/{c['name']}.webp")
        if t == "show" and c.get("spr"):
            need.add(f"img/ch/{c['spr']}.webp")
    return need


def main():
    k = key()
    if os.path.isdir(os.path.join(SITE, "v")):
        shutil.rmtree(os.path.join(SITE, "v"))
    os.makedirs(os.path.join(SITE, "v"))
    global COMPILER_AB
    COMPILER_AB = compiler()
    art = {f"img/face/{f}" for f in os.listdir(f"{REPO}/v2/img/face") if f.startswith(("kohei_", "natsuki_school_"))}
    art |= {f"img/ch/{f}" for f in os.listdir(f"{REPO}/v2/img/ch") if f.startswith("natsuki_school_")}
    rounds, scripts = [], {}
    for r in ROUNDS:
        vs = []
        for x in k["rounds"][r["id"]]:
            j, log = compile_draft(os.path.join(HERE, "drafts", x["draft"] + ".ozs"))
            if r["id"] in ("r4", "r7"):   # Nanoha is never on stage in 4.4, so her face windows default to the school set; she's home
                for c in j["script"]:
                    if c.get("who") == "nanoha" and str(c.get("face", "")).startswith("school_"):
                        c["face"] = "home_" + c["face"][len("school_"):]
            json.dump(j, open(os.path.join(SITE, "v", x["v"] + ".json"), "w"), ensure_ascii=False)
            art |= art_of(j)
            scripts[x["v"]] = j
            n = sum(1 for c in j["script"] if c.get("t") in ("say", "narr", "line", "text") or c.get("text"))
            print(f"{r['id']} {x['label']} {x['draft']:14s} -> v/{x['v']}.json  ({n} text lines) {log[:200]}")
            vs.append({"v": x["v"], "label": x["label"]})
        rounds.append({k: r[k] for k in ("id", "title", "where", "ask", "group", "groupTitle", "groupNote", "optional", "named") if k in r} | {"versions": vs})
    missing = []
    for a in sorted(art):
        s = os.path.join(REPO, "v2", a)
        if not os.path.exists(s):
            missing.append(a); continue
        os.makedirs(os.path.join(SITE, os.path.dirname(a)), exist_ok=True)
        shutil.copy(s, os.path.join(SITE, a))
    page = open(os.path.join(SITE, "index.src.html"), encoding="utf-8").read()
    esc = lambda o: json.dumps(o, ensure_ascii=False).replace("<", "\\u003c")
    page = page.replace("__ROUNDS__", esc(rounds))
    # Dec 1: the player and every version's script are built into the page (see index.src.html, openPlayer)
    page = page.replace("__PLAYER__", esc(open(os.path.join(SITE, "player.html"), encoding="utf-8").read()))
    page = page.replace("__SCRIPTS__", esc(scripts))
    open(os.path.join(SITE, "index.html"), "w", encoding="utf-8").write(page)
    # Dec 2 (author: "just build it however the chapters are normally built"): the same page on the game's own site, at
    # /ozakura/ab/ beside /v2/, taking its pictures from v2's folder; picks stay on his device and he copies them to the thread
    pages = page.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="ab-img-base" content="../v2/">', 1)
    os.makedirs(os.path.join(REPO, "ab"), exist_ok=True)
    open(os.path.join(REPO, "ab", "index.html"), "w", encoding="utf-8").write(pages)
    print(f"art: {len(art) - len(missing)} files" + (f"; MISSING {missing}" if missing else ""))


if __name__ == "__main__":
    main()
