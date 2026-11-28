# Kyoto trial: a reader comparison of two scene lists

**For a fresh thread that runs the readers.** Kickoff line: "Reader-test thread. Start from production/scene-list/trial-kyoto/README.md." Read the repo's `CLAUDE.md` and the status board first. This thread reads and reports. It does not edit `story/`, canon or either scene list; the scene-list thread applies whatever the author picks.

**Run on Nov 28.** The report is `results.md`, with each reader's raw answers and the tally in `readers/`. It ran with sixteen readers instead of the eight below (the author's OK); the prompt, the personas, the question sheets and how it was run are in `reader-prompt.md`, and `reader_files.py` is the run sheet. A head-to-head followed the same evening, with four readers who each read both versions (`head-to-head.md`, `head_to_head.py`); its findings are the last section of `results.md`.

## 1. What is being decided
Whether the story changes when Natsuki learns who she was, and when the reader does. The author has all but chosen the new version ("this version feels right enough to me"); the readers are a check on its one known risk before the list is rebuilt. The discussion and every decision in it are in `production/scene-list/review-notes-nov25.md`, section "Natsuki: who knows what, and when." Read that section; it is short.

| | A: the list of record | B: the Kyoto trial |
|---|---|---|
| File | `story/scene-list.md` | `production/scene-list/trial-kyoto/scene-list.md` |
| When she knows | September, a conviction after the wound care | The night of the kimono day in Kyoto (late October) |
| What the reader is told | Nothing until the girls' talk in Ch37; she is shown from outside from Ch19 to Ch36 | Everything she learns, as she learns it (25.6–25.8); her head never closes |
| Nanoha | Senses something; works it out in Ch37 | Is told the same night (25.9), and keeps it |
| Christmas | An almost-kiss, broken by a vision of the bride | Their first kiss |
| Kōhei learns she knew | Never, on the page | At the boulder in Ch34, from Natsuki |

The two files are identical through Ch18 and differ little before Ch25 (B adds one short Natsuki interlude, 21.2a, tells 23.2 from her side, and gives 19.6 the line "She asked me to let her," which January calls back to). B was built from A by `make_trial.py` in this folder; "What changed in this revision" in the trial file lists every difference. The author's page for the trial, with the guesses marked for him: "Ōzakura scene list, trial version: Kyoto" (slug `44d7d70d-828d-432c-a603-9a7fc2de5dac`, https://claude.ai/artifact/9W4WRW1oJ3sNoMRxnUjUpT).

## 2. What the readers get
One line per scene, about 10,000 words per version. That is enough to judge the shape of the story and not how the prose will feel; say so in the report.

`reader_text.py` turns either list into plain reading text in five parts and removes what a reader must not see (the header, the Part summaries, each chapter's "Changes" and cast lines, the tags, the planner's notes, the questions and tables, and two lines in A that state the secret outright):

    python3 production/scene-list/trial-kyoto/reader_text.py story/scene-list.md --part 1
    python3 production/scene-list/trial-kyoto/reader_text.py production/scene-list/trial-kyoto/scene-list.md --part 1

| Part | Runs to | Why stop there |
|---|---|---|
| 1 | the end of Ch24 | Before Kyoto. The two versions are almost the same here, so differences between the groups at this stop show how noisy the readers are |
| 2 | the end of Ch27 | Kyoto and his choice at the festival |
| 3 | the end of the interlude | Dating, December, Christmas, the bloom and the old life |
| 4 | the end of Ch35 | His doubt and his second choice |
| 5 | the end | The hunt, the fight, the ending |

Check the output once by eye before using it. In A, look for any other line that gives away what Natsuki knows before Ch37, and strip it the same way (add it to `AUTHOR_NOTES`).

## 3. The readers
- **Fresh agents, one version each, four per version** (eight in all). A reader never sees the other version, the canon, the notes or this brief. **Ask the author before spawning them;** he asked for this run, so one line of confirmation is enough. No spend.
- Give each reader the parts in order, and collect answers at each stop before giving the next part. Start from Planning's cold-reader prompt (`production/pipeline/review/cold-reader.md`) and adapt it to an outline: the reader is someone who likes romance manga and visual novels, is reading a detailed summary of one, and should answer as a reader, not an editor.
- Planning's Nov 22 baseline found the reviewers noisy from run to run. Treat only clear gaps between the groups as findings, and use stop 1 to see what "noise" looks like here.

**At every stop** (a number and one sentence each):
1. Who will he end up with? (percent for each girl)
2. Who do you want him to end up with? (percent for each girl)
3. How much do you care about Nanoha? About Natsuki? (0–10 each)
4. Who is the woman in his dreams? (percent for each girl; stop asking once the story has told them)
5. What is Natsuki feeling right now, and is she keeping anything back? What is Nanoha?
6. Anything confusing, unearned or too convenient? Anything that felt like a cheat?

**Added at stop 2:** did his choice at the festival feel like a real choice? Was anything known to you that made it feel unfair to either girl?
**Added at stop 4:** did his second choice feel earned? Did the wrong girl win? If you wanted the other girl, do you accept it anyway?
**Added at stop 5:** the three scenes that stay with you; the stretch you'd cut or shorten; how each girl's story ended for you; one sentence you'd say to a friend about it.

## 4. What the report should answer
Write `production/scene-list/trial-kyoto/results.md`, with each reader's raw answers kept beside it, and give the author a summary he can read on a phone (ten lines, the verdict first).
1. **The tripwire:** in B, after Kyoto, does Nanoha keep the readers' support, and does the second choice read as earned? "My girl lost" is fine; "the wrong girl won" is not. Compare with A at stops 3 and 4.
2. **Natsuki:** do readers care more about her in B from stop 2 on, and do they understand what she wants? In A, do they notice her going quiet, and does Ch37 pay it off or read as a trick?
3. **The reveal:** in B, did learning it in Kyoto cost anything (interest in the bloom, the sense of mystery)? In A, when did readers guess?
4. **Nanoha knowing:** in B, does her keeping it from him for two months read as loyalty or as deceit?
5. **Anything both groups stumbled on,** since that is a problem in the story whichever version wins.
Report what the readers said. Don't propose plot changes beyond naming where they stumbled; the clean-up pass belongs to the scene-list thread and the author.

## 4a. The author's check of the trial (Nov 28)
He went through the trial's marked guesses and kept them, so the trial file is the version he approved for testing. Two things he left open on purpose, to decide after the readers: whether enough of September and October is in Natsuki's head (23.2), and how the girls' talk in Ch37 should work ("we're retelling this too much but it's good enough for the test"). If readers say anything about either, report it.

## 5. Afterwards
Add a row to the production log and update the status board's "Waiting on the author" line. The author picks; the scene-list thread then applies the pick to `story/scene-list.md` and canon, and does a clean-up pass over the whole story before Pass 2.
