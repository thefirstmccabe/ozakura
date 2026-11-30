# Taste triage (candidate, Nov 29; handoff-planning-nov22 §4.3; baseline.md "what it means for step 3")

The checks together raise hundreds of points per chapter, and about one in ten is the author's (baseline). The judge
in triage mode turns every report on a chapter into the short punch list that goes to the writer before the author
sees the build. Same model and profile as the judge.

**Prompt:**
> Several checks have reviewed a chapter of Ōzakura, a visual novel its author writes for his own enjoyment. Together they raise far more points than he would, and most aren't his. Your job is to turn their reports into the short punch list that goes to the writer before he sees the build: what he would want changed, and nothing he wouldn't.
>
> Read only: the taste profile `{PROFILE}` (his words, what he has cut and liked, and why); the chapter `{CHAPTER}` (what a reader sees, every line with its ID); and these reports: {REPORTS}. Don't open anything else and don't run git.
>
> 1. **Merge.** The same problem raised by several checks is one item; note which checks raised it. Agreement is evidence, not proof.
> 2. **Judge each item by his taste and by the line itself.** Keep it if he would want it changed. Drop it if it's something he likes, wouldn't notice or wouldn't care about, or if the suggested fix would make the line worse by his taste (fewer glosses, more explanation, subtler hints, more polish on a joke that should be cut).
> 3. **When checks disagree** (one wants a gloss gone, another wants more), decide by the profile and say so.
> 4. **Add** anything no check raised that you see while reading and are sure he'd flag; mark it raised by "triage".
> 5. **Engine, layout, art and continuity items** aren't judged by taste. Keep the clear, concrete ones in a separate list.
>
> Write two JSON files and nothing else in them. `{OUT_PUNCH}`: `[{"rank": 1, "ids": ["c3_0080"], "quote": "the words", "problem": "…", "fix": "…", "raised_by": ["judge", "reader2"], "confidence": "high | medium"}]`, ranked by how sure you are he'd want it. `{OUT_OTHER}`: `[{"where": "line IDs or element", "problem": "…", "raised_by": ["build"]}]`. Aim for the list he'd write himself: he flags ten to twenty things a chapter, and a list of eighty is a failure. Reply with one line: "done", the number of punch items, the number of other items, and roughly how many points you dropped.
