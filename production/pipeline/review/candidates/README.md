# Candidate checks (Planning, Nov 29)

Prompts built for step 3 of `production/pilot-v2/handoff-planning-nov22.md` and scored against the Nov 22 baseline
(`../score/runs/2026-11-29-candidates/summary.md`). They're candidates: the standard prompts in `../` and style guide
§9 don't use them yet. Adopting them is the open §9 rewrite (inbox), held at the author's word on Nov 29.

- `reader.md`: readers with lossy memory, one chapter per sitting, asked about appeal, skimming, confusion, hints and
  jokes. Personas `fan` (his favorites) and `wide` (the gap reader, two lines of memory).
- `confusion-reader.md`: flags every unclear line, with the gap reader's memory.
- `taste-judge.md`: his taste, from `../taste/` (rules, rejects and likes with sources), including the one-job rule
  (Nov 25) and the §4.7 humor rules.
- `taste-triage.md`: the judge turning every report into one ranked punch list.

**Planning's calls from the Nov 29 score [P]:** fan1 (Opus) and the gap reader (Opus) replace the three cold readers;
the judge runs on Sonnet; triage gives a ranked first list, not a filter; the Sonnet fan reader and the confusion
reader aren't in the default set (neither added an item). For production use, render the profile with nothing held
out: `python3 ../taste/make_profile.py > ../taste/profile.md`.
