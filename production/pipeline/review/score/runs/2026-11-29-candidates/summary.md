# Step 3: the rebuilt readers and the taste judge, scored against the baseline (Planning, Nov 29)

Handoff `production/pilot-v2/handoff-planning-nov22.md` §4.1–§4.3 and §4.7, plus the author's Nov 25 rule that a line has to do a job. Same four builds, same 46 scorable items, same matcher prompt and the same ground truth the Nov 22 matchers saw. Every candidate ran twice. Text only and no spend, at the author's word. The numbers below have the independent audit's seven downgrades applied (`audit.md`). Full tables: `results.md`.

## In short
- **The readers are the big gain.** The new readers (lossy memory, the author's favorites as the persona, asked about appeal, skimming, confusion and jokes) caught **15 / 14** of his items strictly, **13 in both runs**. The old three caught 7 / 4, 4 in both. Their findings matched his items about twice as often (17–18% against 6–9%).
- **Callbacks now get caught.** Readers who carry only their own notes from the last sitting caught both of his callback items in both runs; no check caught either before.
- **The taste judge adds the flat lines.** On its own it caught 9 / 9 with 60–72 findings, among the cleanest of any check (15–21% matched). On top of the readers it adds only one or two items, but they're the kind nothing else catches: flat jokes and "no job" lines (failed jokes: 1 / 2 without the judge, 3 / 4 with it). Without being shown his example, all four Ch3 judge runs put the sleeve-in-the-photo line (his Nov 25 "What's the point?") first or second.
- **The proposed set catches about twice as much at about the same volume:** **21 / 21, 20 of them in both runs**, against the baseline's 12 / 10 (6 in both), with 721 / 691 findings against 689 / 708. Run-to-run noise has collapsed: 20 of 21 items repeat, against 6.
- **Triage isn't ready to filter.** Its punch list of about 18 items per chapter catches 11 / 11 (8 in both). That's the whole baseline's catch with a tenth of the findings, but only half of what the full set raises. What it drops is mostly jokes that one reader liked (both judges and his notes said otherwise), the "Trash bags" callback (the callback rule was held out of its Ch3 profile), and the camera beat.
- **The judge is too kind to the jokes.** It rated 85–90% of the jokes it listed as landing (Opus 252 of 282, Sonnet 138 of 163). He finds most of them flat. This is the biggest gap between the judge and his taste, and his blind A/B (step 4) is the way to calibrate it.

## Strict counts (audited)
| Configuration | Strict, run 1 / run 2 (both) | Findings |
|---|---|---|
| Baseline, all eight checks (Nov 22) | 12 / 10 (6) | 689 / 708 |
| Old cold readers, the three together | 7 / 4 (4) | 330 / 334 |
| New readers: fan1 + fan2 + wide | 15 / 14 (13) | 401 / 372 |
| fan1, the author's favorites (Opus) | 12 / 11 (10) | 136 / 119 |
| fan2, the same persona (Sonnet) | 8 / 7 (7) | 111 / 115 |
| wide, wider audience, back after a gap (Opus) | 12 / 13 (9) | 154 / 138 |
| Confusion reader (Sonnet) | 6 / 7 (6) | 78 / 77 |
| Taste judge, Opus | 9 / 9 (8) | 61 / 61 |
| Taste judge, Sonnet | 9 / 9 (7) | 72 / 60 |
| Kept checks alone (continuity, diagnosis, lint, on-model, build) | 6 / 7 (3) | 359 / 374 |
| **Proposed set [P]: kept + fan1 + wide + judge (Sonnet)** | **21 / 21 (20)** | 721 / 691 |
| Everything (kept + three readers + confusion + Sonnet judge) | 21 / 21 (20) | 910 / 883 |
| Triage punch list (Sonnet) | 11 / 11 (8) | 73 / 72 |

Gained over the baseline in run 1: A07, A11, A12, A24, A34, A37, A58, A59, A64; in run 2: A10, A19, A25, A34, A37, A48, A49, A56, A58, A59, A64. Lost: none. Still missed by the proposed set in both runs: 12 of the 14 screen and script items (text only, as expected) and 12 text items: A21 and A51 (the class-assignment banter, the third "six schools"), A61 (tone), A52 (explains), A30, A54 and A62 (unclear), A28 and A45 (glosses), A40 (the texts' emoji), A20 (a story request) and A06 (the wrist, text against art).

## Planning's calls [P] (easy to reverse)
1. **Readers:** fan1 (Opus) and wide, the gap reader (Opus), replace the three cold readers. **fan2 (Sonnet) is dropped:** it caught nothing the other two missed (15 / 14 either way) and added about 110 findings a run. That departs from the plan's "at least one reader on a different model"; the judge stays on a different model, which keeps the second half of that rule. The gap reader rotates each round, as planned.
2. **The confusion reader isn't in the default set:** it added at most one item to the readers and nothing to the full set. Its prompt stays in `review/candidates/` for chapters heavy with callbacks.
3. **The judge runs on Sonnet:** it ties Opus strictly (9 / 9 each), catches more of the failed jokes (2 / 2 against 1 / 1), stays off the writer's model and costs less.
4. **Triage gives a ranked first list, not a filter:** its punch list goes on top, and everything else stays behind it until its humor calls are calibrated.
5. **Adopting these in production** means replacing `review/cold-reader.md` and rewriting style guide §9 step 3. That's the open §9 inbox row, held for now at the author's word ("Don't rewrite style guide §9 yet").

## Humor (§4.7)
- Failed jokes (5 items [P], tagged in `ground-truth.json` without changing their kind): the baseline caught 0 / 1, the proposed set 3 / 4.
- The judges' joke ledgers: Opus listed about 35 jokes a chapter, Sonnet about 20, about 3 lines each, with someone on screen reacting in 66% (Opus) and 75% (Sonnet) of them. They rate 89% and 85% as landing.
- "Jokes nobody noticed" needs the writer's own tags, which only exist for chapters written from now on. Readers already mark each joke landed, flat, too long or "not sure it was a joke".

## Against what he praised
- His liked lines in the scored builds: the steps (L01) were flagged once, by triage in run 2; Genji's "The tree doesn't mind" (L02) was flagged by fan1 and the gap reader as "not sure it was a joke", a possible hint. The judges flagged neither.
- On Ch1–2 as they stood after his punch lists (b3), with that chapter held out of the profile: no flags on "Rika-chan counts as several"; one flag in the Wednesday-morning scene, the same dish-pit joke called flat by both models; none on the texts with emoji. 9–15 findings per already-approved chapter (`likes/`).

## How it ran
- **Readers** read one chapter per sitting, each in its own fresh agent, carrying only their own "Notes to self" (at most 150 words) from the last sitting. The gap reader read the earlier chapters in one sitting and kept two lines. Each build's earlier chapters are read in that build's own text. Packets came from each build's own `reader_view.py`.
- **The judge** reads `taste/profile.md`, rendered from `taste/sources.json` with the chapter under test held out (its punch items, its praise, and rules learned from them: the callback rule for Ch3, the gloss rules for Ch1 and Ch2). It reads the text with line IDs (`review/judge_view.py`) and the chapter's outline.
- **Triage** reads the kept checks' Nov 22 reports for the same run, the candidates' reports and the judge's report.
- **Matching:** one fresh matcher per build per run, with the Nov 22 matcher prompt (only the list of reports and one line on the new report formats changed). Then a fresh agent audited every one of the 143 strict hits: 7 downgraded, 1 more borderline (A19, run 2; would cost the Sonnet judge and the proposed set one item in run 2).
- **Agents:** about 110 agent runs; nothing generated, no spend. The run hit the usage limit at about 5 pm and resumed after it reset at 6:40; the agents cut off mid-run had already written complete reports, which were checked and kept.

## What to trust less
- **The readers' gain isn't split by cause.** Memory, persona and questions changed together; there was no budget for ablations. The gap reader doing best suggests that memory matters.
- **Not perfectly blind:** agents spawned from a Project thread see the memory index, whose line for this project names three of the cast and "wolf legend" (the same caveat as the Nov 28 reader test). One reader (run 2, b0, fan2) glanced at 600 bytes of another reader's confusion list before writing; no b0 item was involved. A first attempt had put later chapters' CGs in the reader folders and was thrown away and rerun.
- **The matchers disagree with each other** on near-identical quotes (A05, A21, A45), so part of any run-to-run gap is the matcher. A48 and A49 share a passage and are usually hit together.
- **Unmatched isn't wrong.** He says his punch lists understate his taste, especially on lines with no job.
- **Text only:** the screen-reading readers (§4.1) weren't built tonight. Staging and engine items stay with the build review.
- **Line IDs:** the Oct 17 build has none, and two of run 1's judges read views without them. Their findings were mapped back to IDs by quote (`normalize_ids.py`).

## Next
Step 4, his first blind A/B (handoff §4.4–§4.5), with a humor A/B in it (one scene as one-liners, as situation and reaction, and as an extended bit). That's what calibrates the judge's jokes and decides whether triage can filter.
