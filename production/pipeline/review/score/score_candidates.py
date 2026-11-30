"""Score the Nov 29 candidates against the Nov 22 baseline (two runs each) and write results.md.

Every configuration is a union of checks: an item counts as caught by a configuration if any of its checks caught it,
using the matcher's per-check verdicts (hit > partial). The same rule is applied to the baseline's own match.json, so
"baseline" here can differ by one or two from the matcher's overall verdicts in baseline.md.

Run k of a candidate is paired with baseline run k for the checks the candidates keep (continuity, diagnosis, lint,
on-model, build): run 1 with runs/2026-11-22-baseline, run 2 with runs/2026-11-22-run2.

Usage: python3 score_candidates.py OUT_DIR CAND_RUN1 CAND_RUN2 [--overrides FILE]
       (each CAND_RUN holds <build>/match.json and, if triage ran, <build>/triage-match.json; FILE lists an audit's
       verdict changes, {"overrides": [{"run", "build", "item", "check", "verdict"}]}, applied to the candidates' checks)
"""
import json, os, sys
from collections import defaultdict

K = os.path.dirname(os.path.abspath(__file__))
OUT, CRUNS = sys.argv[1], sys.argv[2:4]
OVR = json.load(open(sys.argv[sys.argv.index("--overrides") + 1]))["overrides"] if "--overrides" in sys.argv else []
BRUNS = [os.path.join(K, "runs", "2026-11-22-baseline"), os.path.join(K, "runs", "2026-11-22-run2")]
gt = json.load(open(os.path.join(K, "ground-truth.json")))
builds = [b["id"] for b in json.load(open(os.path.join(K, "builds.json")))["builds"]]
items = {i["id"]: i for i in gt["items"] if i["scored"]}
OLD_READERS = ["reader1", "reader2", "reader3"]
KEPT = ["continuity", "diagnosis", "lint", "onmodel", "build"]
NEW_READERS = ["fan1", "fan2", "wide"]
RANK = {"hit": 2, "partial": 1}


def load(run, name):
    """verdicts[item][check] = best verdict; findings[check] = [(build, matched?)]; liked[(id)][check] = True"""
    v, f, lk = defaultdict(dict), defaultdict(list), defaultdict(dict)
    for b in builds:
        p = os.path.join(run, b, name)
        if not os.path.exists(p):
            continue
        m = json.load(open(p))
        for x in m["findings"]:
            f[x["check"]].append((b, bool(x.get("matches"))))
        for it in m["items"]:
            for x in it.get("by", []):
                if RANK.get(x["verdict"], 0) > RANK.get(v[it["id"]].get(x["check"]), 0):
                    v[it["id"]][x["check"]] = x["verdict"]
        for l in m.get("liked", []):
            if l.get("flagged"):
                for x in l.get("by", []):
                    lk[l["id"]][x["check"]] = True
    return v, f, lk


RUNS = []
for k in range(2):
    bv, bf, bl = load(BRUNS[k], "match.json")
    cv, cf, cl = load(CRUNS[k], "match.json")
    tv, tf, tl = load(CRUNS[k], "triage-match.json")
    v = defaultdict(dict)
    for src in (bv, cv, tv):
        for i, d in src.items():
            v[i].update(d)
    for o in OVR:
        if o["run"] == k + 1 and v[o["item"]].get(o["check"]):
            v[o["item"]][o["check"]] = o["verdict"]
    f = {**bf, **cf, **tf}
    lk = defaultdict(dict)
    for src in (bl, cl, tl):
        for i, d in src.items():
            lk[i].update(d)
    RUNS.append((v, f, lk))


def caught(run, checks, ids, strict=True):
    v = RUNS[run][0]
    return {i for i in ids if any(RANK.get(v[i].get(c), 0) >= (2 if strict else 1) for c in checks)}


def nfind(run, checks):
    f = RUNS[run][1]
    return sum(len(f.get(c, [])) for c in checks), sum(m for c in checks for _, m in f.get(c, []))


def present(run, checks):
    return all(c in RUNS[run][1] for c in checks)


ALL = list(items)
TEXT = [i for i in ALL if items[i]["catchable"] == "text"]
JOKES = [i for i in ALL if items[i].get("joke")]
CONFIGS = [
    ("Baseline, all eight checks (Nov 22)", KEPT + OLD_READERS),
    ("Old cold readers, the three together", OLD_READERS),
    ("New readers: fan1 + fan2 + wide", NEW_READERS),
    ("New readers + confusion reader", NEW_READERS + ["confusion"]),
    ("fan1 (Opus)", ["fan1"]), ("fan2 (Sonnet)", ["fan2"]), ("wide, back after a gap (Opus)", ["wide"]),
    ("Confusion reader (Sonnet)", ["confusion"]),
    ("Taste judge, Opus", ["judge_opus"]), ("Taste judge, Sonnet", ["judge_sonnet"]),
    ("Both judges", ["judge_opus", "judge_sonnet"]),
    ("Kept checks (continuity, diagnosis, lint, on-model, build)", KEPT),
    ("Kept + new readers + confusion", KEPT + NEW_READERS + ["confusion"]),
    ("Kept + new readers + confusion + judge (Opus)", KEPT + NEW_READERS + ["confusion", "judge_opus"]),
    ("Kept + new readers + confusion + judge (Sonnet)", KEPT + NEW_READERS + ["confusion", "judge_sonnet"]),
    ("**Proposed set [P]:** kept + fan1 + wide + judge (Sonnet)", KEPT + ["fan1", "wide", "judge_sonnet"]),
    ("Triage punch list, Opus", ["triage_opus"]), ("Triage punch list, Sonnet", ["triage_sonnet"]),
    ("Triage, Opus: punch + other list", ["triage_opus", "triage_opus_other"]),
    ("Triage, Sonnet: punch + other list", ["triage_sonnet", "triage_sonnet_other"]),
]


def cell(cfg, ids, strict=True):
    rs = [caught(r, cfg, ids, strict) for r in range(2) if present(r, cfg)]
    if not rs:
        return None
    return rs


def fmt(rs):
    if rs is None:
        return "—"
    a = [len(x) for x in rs]
    return " / ".join(map(str, a)) + (f" (both {len(rs[0] & rs[1])})" if len(rs) == 2 else " (one run)")


out = ["# Nov 29 candidates against the Nov 22 baseline", "",
       f"Ground truth: {len(ALL)} scored items, {len(TEXT)} catchable from the text, {len(JOKES)} failed jokes [P]. "
       "Each cell is run 1 / run 2, and in brackets how many items were caught in both runs. Strict = hit; "
       "lenient = hit or partial. Findings are per run; \"matched\" is how many matched an author item."
       + (f" {len(OVR)} verdicts changed by the independent audit are applied." if OVR else ""), "",
       "| Configuration | Strict | Lenient | Text items, strict | Failed jokes, strict | Findings (r1 / r2) | Matched share |",
       "|---|---|---|---|---|---|---|"]
for label, cfg in CONFIGS:
    s = cell(cfg, ALL)
    if s is None:
        continue
    fr = [nfind(r, cfg) for r in range(2) if present(r, cfg)]
    share = " / ".join(f"{100*m//n if n else 0}%" for n, m in fr)
    out.append(f"| {label} | {fmt(s)} | {fmt(cell(cfg, ALL, False))} | {fmt(cell(cfg, TEXT))} | {fmt(cell(cfg, JOKES))} | "
               + " / ".join(str(n) for n, _ in fr) + f" | {share} |")

out += ["", "## By build (strict, run 1 / run 2)", "", "| Configuration | " + " | ".join(builds) + " |",
        "|---|" + "---|" * len(builds)]
for label, cfg in CONFIGS:
    if not present(0, cfg):
        continue
    out.append(f"| {label} | " + " | ".join(
        " / ".join(str(len(caught(r, cfg, [i for i in ALL if items[i]['build'] == b]))) for r in range(2) if present(r, cfg))
        + f" of {sum(items[i]['build'] == b for i in ALL)}" for b in builds) + " |")

kinds = sorted({items[i]["kind"] for i in ALL})
out += ["", "## By kind (strict, run 1 / run 2)", "", "| Configuration | " + " | ".join(kinds) + " |", "|---|" + "---|" * len(kinds)]
for label, cfg in CONFIGS:
    if not present(0, cfg):
        continue
    out.append(f"| {label} | " + " | ".join(
        " / ".join(str(len(caught(r, cfg, [i for i in ALL if items[i]['kind'] == k]))) for r in range(2) if present(r, cfg))
        + f" of {sum(items[i]['kind'] == k for i in ALL)}" for k in kinds) + " |")

checks = sorted({c for r in RUNS for d in r[0].values() for c in d} | {c for r in RUNS for c in r[1]})
out += ["", "## Item by item", "", "Which checks caught each item (h = hit, p = partial; run 1 | run 2).", "",
        "| Item | Build | Kind | Run 1 | Run 2 |", "|---|---|---|---|---|"]
for i in ALL:
    cols = []
    for r in range(2):
        d = RUNS[r][0][i]
        cols.append(", ".join(f"{c} {d[c][0]}" for c in checks if c in d) or "—")
    out.append(f"| {i}{' (joke)' if items[i].get('joke') else ''} {items[i]['item'][:60]} | {items[i]['build'][:2]} | "
               f"{items[i]['kind']} | {cols[0]} | {cols[1]} |")

out += ["", "## Liked items flagged as problems (by check, run 1 | run 2)", ""]
for lid in ("L01", "L02"):
    out.append(f"- {lid}: " + " | ".join(", ".join(sorted(RUNS[r][2].get(lid, {}))) or "none" for r in range(2)))
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "results.md"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
