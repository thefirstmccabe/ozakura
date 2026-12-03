# The author's blind A/B, session 2: Chapter 4 (Planning, Dec 1)

**Why:** the author, Dec 1: "Wouldn't it make more sense to do this test on a scene I haven't read in any way yet, like something from chapter 4?" Session 1's scenes (Ch2's restaurant and bridge) are in the built chapter he has played, so he'd be comparing each version with the one he remembers, and jokes he has already seen can't surprise him. Then: "Don't get rid of the old ones, but yeah, go ahead and do new ones." And: "Google just released a bunch of new Gemini models, so make sure you use whatever is the latest hotness."

**Page (Dec 2): https://thefirstmccabe.github.io/ozakura/ab/**, on the game's own site beside `v2/`, at the author's word ("just build it however the chapters are normally built"). The Claude page showed no pictures in his phone's browser, as it had shown a black screen the day before: on that page only the page itself loaded there. On the site, picks stay on his device and he gives them in the thread ("I can give you the picks here easily enough"); `build.py` writes `ab/index.html` from the same source, with the pictures taken from `../v2/img/`, and `test_pages.py` plays it from the repo root. The earlier home was the same page as session 1 ("Ōzakura A/B", slug `aba93fb7-13d8-4df4-b806-541fb84a2d21`, https://claude.ai/artifact/NCTDUCqTFr59mz4P16kCxQ). The two Chapter 4 rounds come first; session 1's Chapter 2 rounds stay below, marked optional. Picks land in the page's store as before (`picks/r3`, `picks/r4`).

**Don't open `../s1/key.json` before he has picked:** it now also says which draft is behind each label in rounds r3 and r4.

## The two rounds
1. **r3, group study at the Fujisawas' (4.1–4.2), the humor round.** Three versions from one brief (`brief-study.md`), each by its own Opus agent, differing only in how the humor works: quick one-liners, situation and reaction, an extended bit (the same three as session 1). His Dec 1 call is in: Akane, not Rika, is at the table.
2. **r4, Interlude: Nanoha (4.4, with the first childhood flashback), the writer round.** Four writers from one brief (`brief-interlude.md`): Claude Fable 5.2 and Claude Opus 5.5 (agents), Gemini 4 Carbon (Google's strongest model as of Dec 1; Gemini 4 Neon, Nov 18, is newer but a lighter model built from Carbon) and Grok 4.7, both through fal's OpenRouter endpoint with high reasoning.

## What changed from session 1
- **The restraint rule is out of the speech sheets the writers get** ("Restraint (Blue Box): quiet moments stay quiet; nobody gets wittier just to be lively"), per the goals reset (`production/handoffs/goals-nov30.md` §4.1). Everything else in §3b–§3c is as in the style guide.
- **Both briefs say who the readers are**, in his words from the reset: people who already read works like this and enjoy the genre's conventions.
- **Every writer gets the same English-only context:** Ch1–3 as built with the Japanese column and line IDs taken out (`strip_ozs.py`), the speech sheets and the Ch2 syntax notes.
- **How the outside writers got it.** The fal tool takes a prompt only as inline text, and ~97 KB can't be typed into a call: two relay agents were cut off and stopped partway. Grok's relay agent did send the full prompt (`prompts/outside-interlude.txt`; the agent reports it compared what it sent with the file and they matched). Gemini got the same brief and files as a PDF that OpenRouter fetched from this folder (`context-4.4.pdf`, made by `make_pdf.py`): the same text, except that long lines wrap, line-final hyphens are drawn as non-breaking hyphens (PDF readers otherwise join the next line on), and Ch2's emoji don't show. The Claude agents read the text files.
- **Stand-in art.** Ch4's new art doesn't exist yet. 4.1–4.2: the Fujisawa kitchen for the living room, Natsuki in her track jacket, no picture for Takatsuki. 4.4: the two houses at night for Nanoha's room, the tree by day for the flashback; the children and Genji have no pictures. Nanoha's face windows use her home set (the build swaps them in, since she's never on stage in 4.4).
- **Child speakers.** The flashback's `kohei_child` and `nanoha_child` aren't in the game's compiler, so the A/B build compiles with a copy that adds them (Production's compiler is unchanged). They show no picture and no face window.

## What was done to the drafts
Nothing. Each is as its writer left it.

## Predicted before he picks (pre-registered; `predict/out/`)
The same four predictors as session 1, unchanged except for the rounds they read (prompts in `predict/`): the taste judge on Sonnet and on Opus (his profile, `../s1/predict/profile.md`, as of Nov 30), and the fan and wide readers on Opus. Each read the reading text of every version (`predict/r3/`, `predict/r4/`, made from the compiled versions by `../s1/predict/to_text.py`) after a short note on what came before (`predict/synopsis-r3.txt`, `-r4.txt`). By label only; the key says which draft is which.

| Who | r3, group study (A / B / C) | r4, Nanoha's interlude (A / B / C / D) |
|---|---|---|
| Judge, Sonnet | **C** (37 / 16 / 47); its own best: C | **C** (28 / 13 / 42 / 17); its own best: C |
| Judge, Opus | **C** (15 / 37 / 48); its own best: C | **C** (34 / 16 / 40 / 10); its own best: A |
| Fan reader | **C**, a slight lean (C, B, A) | **A**, a slight lean (A, C, B, D) |
| Wide reader | **C**, a slight lean (C, B, A) | **A**, a slight lean (A, C, D, B) |

The predictors still run on the pre-reset instruments (the judge's profile and the reader prompts as of Nov 30), since their update under the goals reset hasn't been done yet; that is part of what his picks will test.

## Costs
Gemini 4 Carbon about $1.11 (42,677 prompt tokens with the PDF; 46,749 completion tokens, most of them reasoning), Grok 4.7 about $0.49 (27,884 / 72,433). Two earlier relay attempts were stopped before submitting and cost nothing. The Claude drafts and predictors ran as agents in the session. Run records: `outside/nf-gemini.meta.json`, `outside/nf-grok.meta.json` (and `.raw.json`, the response with the reasoning left out).

## After he picks
As session 1: read `picks/`, reveal the key, compare with these predictions and with what he has said he likes, show him where they disagree, and add the picks to `../../taste/sources.json`. If an outside writer wins r4 or comes close, try that company's other models next (the Nov 30 plan).

## Rebuild
From `/home/claude/ab1` with session 1's folder copied there (see `../s1/README.md`), plus this folder at `/home/claude/ab1/s2` and its drafts in `/home/claude/ab1/drafts/`: `python3 make_player.py site/player.html`, `python3 build.py`, `python3 test_play.py`. To remake the context: `strip_ozs.py` on each built chapter, then `make_pdf.py context-4.4.pdf prompts/outside-interlude-brief-pdf.md context/…`.
