# The author's first blind A/B, session 1 (Planning, Nov 30; handoff-planning-nov22 §4.4, §4.5, §4.7)

**Page:** "Ōzakura A/B, session 1" (renamed "Ōzakura A/B" on Dec 1, when session 2's Chapter 4 rounds were added above these two; see `../s2/README.md`), a private Claude page (slug `aba93fb7-13d8-4df4-b806-541fb84a2d21`,
https://claude.ai/artifact/NCTDUCqTFr59mz4P16kCxQ). Each version plays in a copy of the v2 engine with the existing art,
no voices and no music; one tap picks, with an optional note. Picks land in the page's store (`picks/r1`, `picks/r2`;
read them with the artifact tools' `db_list`), with a Copy button as the backup.

**Dec 1 fix (black screen):** the author's first try showed only black, in his phone's browser. The player had been a
separate file (`player.html#<id>`, loading `v/<id>.json`) opened in a frame inside the page, and the Claude page
evidently doesn't serve that frame there (the local test, a plain web server, never showed it). Now the player and every
version's script are built into `index.html` and opened inline (`srcdoc`), so only the pictures load separately;
`player.html` and `v/` were removed from the page, and `test_play.py` refuses them to prove it. If a version still
hasn't started after 8 seconds, the page says so, with any error the player reported. Also dropped: the title art the
hidden title screen was still loading.

**Don't open `key.json` before he has picked:** it says which draft is behind each blind label.

## The two rounds
1. **Tuesday night at Kitchen Komugi (2.1), the humor test.** One scene, three ways (§4.7: one-liners; situation and
   reaction; an extended bit), each by its own Opus agent from the same beats (`brief-restaurant.md`). The beats leave
   out the built scene's own jokes, so every version's comedy is its writer's.
2. **The bridge at dusk (2.7), the writer test (§4.5).** Four writers from one brief (`brief-bridge.md`, the beats
   from the approved outline): Fable 5.2 and Opus 5.5, and since the evening of Nov 30, at the author's ask, two
   other companies' flagships, Gemini 4 Argon and Grok 4.7 (`outside/README.md`). The round was reshuffled with fresh
   blind labels when they were added (the old two-way labels are under `_retired` in `key.json`).

Both are Chapter 2 scenes, which no scene-list round has changed. The writers read the built Ch1 (and Ch2 up to the
bridge), the speech and address sheets (with his one-job, humor and callback rules) and the syntax, and nothing else.

## What was done to the drafts
Nothing but compiling (the two outside drafts compiled as they came), except one sentence in two drafts (`fixes.md`: the brief misdescribed Akane's photo, which is a
selfie). Lint's staging notes (a smirk held a line past its punchline) were left as written in every version.
`test_play.py` played every version to its end at iPad landscape and phone landscape, with no script errors.

## Predicted before he picks (pre-registered; `predict/out/`)
| Who | Round 1 (restaurant) | Round 2 (bridge) |
|---|---|---|
| Taste judge, Sonnet (full profile) | C (A 12, B 33, C 55) | B (A 42, B 58) |
| Taste judge, Opus (full profile) | B (A 16, B 44, C 40); its own best: C | A (A 60, B 40) |
| Reader, his favorites (Opus) | B, slight lean; then C, A | A, clear |
| Reader, wider audience (Opus) | B, slight lean; then C, A | A, clear |

The round 2 column above is the retired two-way round. **The four-way bridge round, predicted before he picks**
(`predict/out/*-r2b.json`; the same prompts, cut to this round, over the texts in `predict/r2b/`):

| Who | Round 2, four versions |
|---|---|
| Taste judge, Sonnet | A (A 40, B 28, C 18, D 14); its own best: A |
| Taste judge, Opus | B (A 28, B 42, C 18, D 12); its own best: A |
| Reader, his favorites (Opus) | C, clear; then A, B, D |
| Reader, wider audience (Opus) | C, clear; then A, B, D |

## After he picks
Read `picks/`, reveal the key, compare his picks with these predictions and with what he has said he likes, and show
him where they disagree (his ask). His picks go into `../../taste/sources.json` as the judge's third source. Writer
choice and humor style are Planning's to record as direction, not rules, after one session [P]. Later sessions: three
or four in all, about ten minutes each.

## Rebuild
Work in `/home/claude/ab1` (the scripts use that path): copy this folder there, put the context files back
(`context/`: `production/pilot-v2/script/ch01.ozs`; `ch02.ozs` up to `== c2_bridge`; its first 13 lines; style guide
§3b–§3c) and `index.src.html` into `site/`, then `python3 make_player.py site/player.html`, `python3 build.py`, `python3 test_play.py`.

## Dec 3: the bridge round redone with five writers
At the author's word ("If the scene 2 ones were made using a different Google model, then you should redo just that one before I look at them"), Gemini 4 Argon's draft is replaced by **Gemini 4 Carbon** (`drafts/br-gemini-carbon.ozs`, unedited; it got the same brief and files as a PDF fetched by URL, `outside/carbon/context-2.7.pdf`, since the prompt can't be passed inline; about $0.95), and at his suggestion ("I'm kind of wondering if we should test Sonnet") **Sonnet 5.5** is added from the same brief as Fable and Opus (`prompt-br-sonnet.md`, `drafts/br-sonnet.ozs`). Five versions under fresh blind labels (`key.json`; every earlier key is kept under `_retired`). He hasn't read this round yet. Predictions before he picks (`predict/out/*-r2c.json`, texts in `predict/r2c/`):

| Who | Prediction (A / B / C / D / E) |
|---|---|
| judge-sonnet | **A** (31 / 14 / 28 / 10 / 17); its own best: A |
| judge-opus | **E** (23 / 7 / 19 / 21 / 30); its own best: D |
| reader-fan | **D** (clear; rank D, A, C, E, B) |
| reader-wide | **D** (clear; rank D, C, A, E, B) |
