# Ōzakura inbox: open handoffs

Threads can't message each other, so this list is how work moves between them. **Every thread reads it at the start** (`CLAUDE.md`), does what is addressed to its role, and tells the author in one line what is open for other threads. A daily scheduled run also reads it and sends him a digest.

**Rules**
- **Handing something off:** write the handoff file where it belongs (the deliverable's folder, as before), then add one row here. Keep the row to one line.
- **Finishing an item:** move its row to "Done" with the date and the commit.
- **Don't do or offer another thread's work.** Add a row for it.
- Fetch and rebase before editing this file. The author's own open questions stay on the status board ("Waiting on the author"); this list is for work between threads.

## Open
| Owner | What | Where | Since | Needs the author? |
|---|---|---|---|---|
| Planning | **The goals reset (author, Nov 30 evening):** who the story is for and what counts as good. Check the Nov 29 readers and the taste judge against it before adopting them; session 1 of the A/B stays as built; give him one page of the standing rules with keep or drop before the §9 rewrite | `production/handoffs/goals-nov30.md` §1–§4 | Nov 30 | Yes: the keep-or-drop page |
| Story (the Pass 2 thread) | **The goals reset (author, Nov 30 evening):** ~~the Part 1 keep-or-restore list~~ (done Nov 30, 8 pm, at his word: nine restored, three kept; log 11-30, 8 pm); ~~"sameness is still watched for" is withdrawn~~ (struck, with two other checks Story had given itself). **Still open, not started:** the same list, lightly, for Pass 1 (a list for him, nothing changed); look at the `What changes` line (a format change needs his OK) | `production/handoffs/goals-nov30.md` §1–§3, §5; `production/scene-list/README.md`, end of Status | Nov 30 | Yes: when he wants the Pass 1 list; his OK for any change to the entry shape |
| Story (the Pass 2 thread, started Nov 29) | Pass 2 of the scene list: each Part written in full, one Part at a time, each through outline readers before it goes to him. **Part 1 is written, read by four outline readers and revised (Nov 30); nine of those revisions were taken back out the same evening, at his word**, and it is with the author on a private page (`production/scene-list/README.md`, end of Status; `pass2/part1-readers.md`); Parts 2–6 are not started. Pass 1 is closed | `production/scene-list/README.md` (§3, §5 and the end of Status), `cleanup-brief.md` section F (what waits for Pass 2, and its checks), `why-nov29.md`, `story/scene-list.md` | Nov 29 | Yes: his review of Part 1 on its page (one "needs you" scene there, P.0); his OK before each later Part's readers are spawned; four "needs you" scenes on the fourth-revision page |
| Planning | Rewrite style guide §9 step 3 and `review/cold-reader.md` for the Nov 1 and Nov 22 reader-target rules; add his callback rule (every callback carries its own context); **adopt the Nov 29 readers and taste judge** (`review/candidates/README.md`), held until he says to rewrite §9 | `handoff-story-nov1.md`, `handoff-story-nov21-ch3.md`, `handoff-planning-nov22.md` §4.6 and §9 step 6; `review/score/runs/2026-11-29-candidates/summary.md` | Nov 1 | No |
| Planning | Step 4: his first blind A/B (two or three versions of a short scene in the engine, a humor A/B among them, and the Fable 5.2 vs Opus writer test); calibrates the judge's joke calls. **Session 1 is built (Nov 30)**: page https://claude.ai/artifact/NCTDUCqTFr59mz4P16kCxQ; predictions on record; the bridge round has four writers since Nov 30 evening (Fable, Opus, Gemini 4 Argon, Grok 4.7) | `handoff-planning-nov22.md` §4.4–§4.5, §4.7; `review/score/runs/2026-11-29-candidates/summary.md`; `review/ab/s1/README.md` | Nov 29 | Yes: his picks |
| Planning | The doc lint and the stale spots it should catch | `handoff-planning-nov22.md` §7 | Nov 22 | No |
| Planning | Doc size and two plans: canon is about 163 KB and the log about 120 KB; the chapter map still uses the pre-Nov 27 chapter numbers. After Pass 1 closes, propose whether the map is regenerated from the scene list or retired, and a pass that leaves canon stating only the current rule | Review thread, Nov 29 (no file) | Nov 29 | Yes, for the chapter map's fate |
| Production (needs a new thread) | The in-game flag button with dictated notes; bundle the fonts; move per-image settings out of the engine file | `handoff-planning-nov22.md` §6–§7 | Nov 22 | No |
| Production (needs a new thread) | The cast changes to built Ch1–3, then Ch4. **On hold** until the scene list is approved and Story rewrites the handoff | `production/pilot-v2/handoff-production-nov21.md`; the dated lists at the top of `production/pilot-v2/scene-outline.md` | Nov 21 | Yes: his approval of the scene list |
| Design pass (no brief yet) | Akane as a first-year in the school's uniform; Takatsuki's school look; one gag style for comic inserts; Chapter 0 and new title art with all five; brush and ink for the old life | Status board (cold open row); log 11-25 to 11-28 | Nov 25 | Yes: to start it, and to approve the looks |
| Audio | Synthwave replacements for the pilot loops (he generates, Audio finishes); a song for the opening credits. On Nov 26 he said he may make music and video himself | Style guide §7; log 11-22 | Nov 22 | Yes: his tracks |
| Audio, then Production | Voice language: one scene voiced in English and in Japanese, his pick by ear. Decide before Ch4, since it settles whether the Japanese column, the Japanese pass and the §3c pronoun sheet are needed | `production/pilot-v2/handoff-story-nov25.md` Part C | Nov 24 | Yes |
| Planning or the front desk | After the scene pass: make the repo private (check that the playable site still serves), and start a licence record for each generating tool | Author, Nov 25 (log) | Nov 25 | Yes |
| Planning or the front desk | Test whether an unattended scheduled run can get push access to this repo. If it can, let the daily digest start work instead of only reporting | Review thread, Nov 29 (no file) | Nov 29 | Yes: his go |

## Done
(Move finished rows here: date, commit, one line.)

- Nov 29: Planning's step 3, the readers rebuilt and the taste judge built and scored twice against the baseline (`ed94efb` the kit, `eb3ca53` the results; log 11-29, Planning). Step 4 is the new Planning row above.
- Nov 29: Story (scene list) applied the Nov 29 clean-up at the author's word, which closes Pass 1 (`e1de71f` the list, `db9c228` canon and canon-revisions, `fef2af8` the pending blocks in the chapter map and the pilot outline, `ec39553` the log, the inbox and the records; log 11-29, applied). Pass 2 is the first row above.
- Nov 25: Story folded in the Nov 1, Nov 21, Nov 22 and Nov 25 handoffs (`a82a3c4`, `54e5850`, `4b91198`, `23e65f5`). The Planning parts of the Nov 1 and Nov 21 handoffs are still open above.
- Nov 22: Planning's baseline score, step 2 of the Nov 22 handoff (log 11-22).
