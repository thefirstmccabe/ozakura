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
ROUNDS = [
    {"id": "r1", "title": "Tuesday night at Kitchen Komugi",
     "where": "Chapter 2, scene 2.1: Natsuki finds Kōhei at work and stays until close.",
     "ask": "Which version did you enjoy more?", "drafts": ["rs-oneliners", "rs-situation", "rs-extended"]},
    {"id": "r2", "title": "The bridge at dusk",
     "where": "Chapter 2, scene 2.7: their first walk alone, right after the catch.",
     "ask": "Which version did you enjoy more?", "drafts": ["br-fable", "br-opus", "br-gemini", "br-grok"]},
]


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
            k.setdefault("_retired", {})[r["id"]] = cur
        ds = list(r["drafts"])
        order = []
        while ds:
            order.append(ds.pop(secrets.randbelow(len(ds))))
        k["rounds"][r["id"]] = [{"draft": d, "v": secrets.token_hex(3), "label": "ABCDEF"[i]} for i, d in enumerate(order)]
        changed = True
    if changed:
        json.dump(k, open(p, "w"), indent=1)
    return k


def compile_draft(path):
    tmp = tempfile.mkdtemp()
    src = os.path.join(tmp, os.path.basename(path))
    shutil.copy(path, src)
    shutil.copy(NOTES, tmp)
    out, voice = os.path.join(tmp, "script.json"), os.path.join(tmp, "voice.json")
    r = subprocess.run([sys.executable, COMPILER, out, voice, src], capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(out):
        raise SystemExit(f"compile failed for {path}:\n{r.stdout}\n{r.stderr}")
    j = json.load(open(out))
    j["script"] = [c for c in j["script"] if c.get("t") not in ("bgm", "sfx")]
    return j, (r.stdout + r.stderr).strip()


def art_of(j):
    need = set()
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
    art = {f"img/face/{f}" for f in os.listdir(f"{REPO}/v2/img/face") if f.startswith(("kohei_", "natsuki_school_"))}
    art |= {f"img/ch/{f}" for f in os.listdir(f"{REPO}/v2/img/ch") if f.startswith("natsuki_school_")}
    rounds, scripts = [], {}
    for r in ROUNDS:
        vs = []
        for x in k["rounds"][r["id"]]:
            j, log = compile_draft(os.path.join(HERE, "drafts", x["draft"] + ".ozs"))
            json.dump(j, open(os.path.join(SITE, "v", x["v"] + ".json"), "w"), ensure_ascii=False)
            art |= art_of(j)
            scripts[x["v"]] = j
            n = sum(1 for c in j["script"] if c.get("t") in ("say", "narr", "line", "text") or c.get("text"))
            print(f"{r['id']} {x['label']} {x['draft']:14s} -> v/{x['v']}.json  ({n} text lines) {log[:200]}")
            vs.append({"v": x["v"], "label": x["label"]})
        rounds.append({"id": r["id"], "title": r["title"], "where": r["where"], "ask": r["ask"], "versions": vs})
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
    print(f"art: {len(art) - len(missing)} files" + (f"; MISSING {missing}" if missing else ""))


if __name__ == "__main__":
    main()
