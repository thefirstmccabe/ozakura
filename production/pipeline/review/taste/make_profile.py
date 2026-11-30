"""Render the author's taste profile for the taste judge and triage (Planning, Nov 29) from sources.json.

    python3 make_profile.py > profile.md                 everything (for production use)
    python3 make_profile.py --hold-out 3 > fold-ch3.md   for scoring on Ch3: leaves out every entry and example
                                                         learned from Ch3's punch list or praise

Scoring a judge on a chapter whose punch list it has been shown would only measure recall, so every scored build
gets the profile with its own chapter held out (score/README.md, "Hindsight").
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = {"explains": "Explains itself, on the nose, clue-heavy", "tone": "Tone: edgy, quippy, trying too hard",
         "flat": "Doesn't land", "overplayed": "Overplayed or repeated", "unclear": "Unclear referent or meaning",
         "voice": "How a character sounds or writes"}


def main():
    hold = int(sys.argv[sys.argv.index("--hold-out") + 1]) if "--hold-out" in sys.argv else None
    src = json.load(open(os.path.join(HERE, "sources.json"), encoding="utf-8"))
    keep = lambda e: hold is None or e.get("chapter") != hold
    out = ["# The author's taste (for the taste judge)", "",
           "What he has said about the writing, the lines he has cut or changed and why, and what he has liked. "
           "Quotes are his; the glosses in *italics* are a reading of why [P]. When a rule and an example seem to "
           "disagree, trust what he said about the specific line." +
           (f" (Chapter {hold}'s own notes are left out of this copy.)" if hold else ""), "", "## What he has said", ""]
    for p in filter(keep, src["principles"]):
        out.append(f"- **{p['id']}.** {p['text']}")
        for x in p.get("examples", []):
            if keep(x):
                out.append(f"  - Example: {x['lines']}. His words: \"{x['his']}\".")
    out += ["", "## Lines he cut or changed", ""]
    by = {}
    for r in filter(keep, src["rejected"]):
        by.setdefault(r["kind"], []).append(r)
    for k, rs in by.items():
        out.append(f"**{KINDS.get(k, k)}**")
        out += [f"- {r['id']} (Ch{r['chapter']}): {r['lines']}. *{r['gloss']}.* His note: {r['his']}." for r in rs]
        out.append("")
    liked = list(filter(keep, src["liked"]))
    if liked:
        out += ["## Lines and scenes he liked (don't flag these, or lines doing the same thing)", ""]
        out += [f"- {l['id']} (Ch{l['chapter']}): {l['lines']}. His words: \"{l['his']}\"." for l in liked]
    print("\n".join(out).rstrip() + "\n")


if __name__ == "__main__":
    main()
