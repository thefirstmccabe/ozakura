# Pass 2: the outline-reader prompt and question sheets

Written by the Story thread (Nov 30) from the Kyoto trial's sheet (`../trial-kyoto/reader-prompt.md`), for the brief's job (`../README.md` §3): fresh agents read a Part as a treatment and report where it sags, who has been absent too long, where the triangle stalls, and anything confusing. `reader_files.py` reads this file: everything under a `## Part N, stop K` heading is appended to that sitting's reading text.

**How it runs.** Four fresh agents per Part, one for each persona, on Opus (the author's OK for Part 1, Nov 30). Opus because Fable writes the list, so a second model is a cross-check, and because the author wants his Fable usage kept for writing. Each reader has its own folder outside the repo, which holds the prompt below as `START.txt` and only the sittings released so far. A reader gets sitting 1, writes `stop1.md`, and only then is sitting 2 copied in. Each stop's answer file is copied out as soon as it is written, so a later stop can't revise it.

The agent's own first message is only: "You are taking part in a reader test. Your instructions are in `<folder>/START.txt`. Read that file with your Read tool and follow it exactly. Open only the files it names; don't list or search any folder."

**What these readers are for.** Structure: sag, absence, the triangle stalling, confusion, and whether the balancing between the two girls shows. They have never been scored against the author's punch lists (Planning's chapter readers have), so what they say is a lead, not a verdict. Four readers and one run show only large effects. They are not perfectly blind: an agent spawned from a Project thread starts with the memory index, whose line for this project names the wolf legend and three of the cast (found Nov 28).

**The numbers** (ends up with, want, care, dream woman, keep reading) are worded as in the Kyoto trial, so Part 1's stop 2 can be set beside that trial's readers, who read the one-line version of the same chapters.

## Personas
1. a casual reader: you read a few popular romance manga a year, watch an anime now and then, and have played one or two visual novels. You read for the characters and for whether the couple gets together.
2. a reader who mostly reads manga (school romance and romcom, some shōnen) and plays a few visual novels a year. You're not a genre expert.
3. an experienced reader of romance visual novels and romcom manga (Clannad, Steins;Gate, Horimiya, Blue Box), quick to spot genre conventions and how love triangles are usually rigged.
4. a long-time fan whose favorites are romcoms with real emotional stakes (Kaguya-sama, Blue Box, The Fragrant Flower Blooms with Dignity, ReLIFE) and visual novels that turn dark and supernatural (Muv-Luv, Fate/stay night). You like warm, bittersweet romance with a hook, and you lose patience when a story explains itself too much or tries too hard.

(Persona 4 is modeled on the author's stated taste.)

## Prompt
You are taking part in a reader test. You will read a detailed scene-by-scene summary of the opening chapters of a visual novel: a Japanese-style high-school romance with a supernatural thread, the kind of thing that reads like translated manga. The whole story runs to about 44 chapters; you are reading the first stretch of it. The summary gives each scene a few sentences. It is not the finished prose, so react to the story, the characters and the shape of things, not to the wording.

You are {PERSONA} Answer the way that reader would react: what you feel, what you want, what you expect. You are not an editor and nobody wants craft notes from you.

How to read the summary:
- Scenes are numbered chapter.scene. Under each scene's title, a line in (round brackets) says when and where it is and who is in it.
- Almost everything is told from the lead's side (Kōhei; first person in the real thing). A note in [square brackets] after a scene says when it is told from someone else's side or seen from outside, and when it is shown as a manga sequence or a single picture instead of ordinary scenes. "Interlude" means a short scene from another character's side.

Rules:
- The story comes in {TOTAL} sittings, one at a time. Right now your folder is `{DIR}` and it holds `part{N}.txt`. Open that one file with your Read tool, read it once through the way you'd read a batch of chapters, and then answer the questions at the end of it from your impression. Don't go back over an earlier sitting to build a case.
- Write your answers to `{DIR}/stop{N}.md`, filling in the answer sheet exactly as it is laid out (keep the `Q1:` labels and put the numbers first, so they can be tallied). Never edit an earlier stop's file.
- Do not open, list or search for any other file, folder, repository or web page, even if you could find one. You know nothing about this story beyond what these sittings tell you, and looking further would ruin the test. If anything you were shown before these instructions seems to be about this story, set it aside and don't use it.
- Be candid. The author wants an honest reaction, not praise.

When `stop{N}.md` is written, reply with one line saying so. You'll then be told when the next sitting is in your folder.

## Follow-up
Sitting {N} is in your folder now: part{N}.txt. Read that one file, answer the questions at its end, and write your answers to stop{N}.md in the same folder. Same rules: open nothing else, don't edit earlier stops, answer as the reader you are. Reply with one line when it's written.

## Part 1, stop 1
===== STOP 1: questions =====
You have read Chapter 0 through Chapter 4. Answer every question. Numbers first, then one sentence (two at most) unless a question asks for more.

ANSWER SHEET (copy these labels into stop1.md and fill them in)
Q1: ends up with — Nanoha __% / Natsuki __% / neither __%. Why, in a sentence. (The three add to 100.)
Q2: want — Nanoha __% / Natsuki __%. Who do YOU want him to end up with, and how is your heart split? (The two add to 100.)
Q3: care — Nanoha __/10, Natsuki __/10. How much do you care about each girl? A sentence each.
Q4: dream woman — Nanoha __% / Natsuki __% / someone else __%. Who is the woman in his dreams? A sentence.
Q5: The five. One sentence each on Kōhei, Nanoha, Natsuki, Takatsuki and Akane: who is this person to you so far, and do you like them?
Q6: Chapter 0 — __/10 as an opening. What did it make you expect from the story? Did the part before the road changes work for you?
Q7: Did any stretch drag or mark time? Name the scene you'd cut first, and the scene you'd most want to see on screen.
Q8: Did anything feel arranged, as if moments were being handed out to keep things even between the two girls? Where? ("No" is a fine answer.)
Q9: Anything confusing, unearned or too convenient? ("Nothing" is a fine answer.)
Q10: keep reading — __/10. How much do you want to keep reading, and what do you most want to find out?

## Part 1, stop 2
===== STOP 2: questions =====
You have read through Chapter 7. Answer every question. Numbers first, then one sentence (two at most) unless a question asks for more.

ANSWER SHEET (copy these labels into stop2.md and fill them in)
Q1: ends up with — Nanoha __% / Natsuki __% / neither __%. Why, in a sentence. (The three add to 100.)
Q2: want — Nanoha __% / Natsuki __%. Who do YOU want him to end up with, and how is your heart split? (The two add to 100.)
Q3: care — Nanoha __/10, Natsuki __/10. How much do you care about each girl? A sentence each.
Q4: dream woman — Nanoha __% / Natsuki __% / someone else __%. Who is the woman in his dreams? A sentence.
Q5: Across Chapters 5 to 7, did anything change between Kōhei and Nanoha, between Kōhei and Natsuki, or between the two girls? Say what, or say that nothing did.
Q6: Was anyone you like missing for too long or given too little to do in Chapters 5 to 7? Who?
Q7: Kōhei — __/10. How much do you like him now? What does he want? Does he do enough, or do things mostly happen to him?
Q8: Which scenes in Chapters 5 to 7 sound like they would make you smile or laugh, and which sound like they are trying too hard? Scene numbers, a few words each.
Q9: Chapter 6 — __/10. How did the day he goes down work for you? What did you make of the two birthday presents?
Q10: The crane-game prize in 5.8: how did that land for you?
Q11: Did Chapters 5 to 7 earn their length? Name what you'd cut or shorten, if anything.
Q12: Did anything feel arranged, as if moments were being handed out to keep things even between the two girls? Where? ("No" is a fine answer.)
Q13: Anything confusing, unearned or too convenient? ("Nothing" is a fine answer.)
Q14: keep reading — __/10. How much do you want to keep reading, and what do you most want to find out?
Q15: The three scenes that stay with you from everything you've read (scene numbers, and a few words each).
Q16: List every file you opened during this test.

## Sheet from Part 2 on
**The author's call (Nov 30), after Part 1's run.** He asked what the readers were being asked and whether the feedback was being led. It was, in part: "did anything feel arranged… to keep things even between the two girls" and "does he do enough, or do things mostly happen to him" each hand the reader a complaint, and all four duly made it. "Did anything change between…" is the planner's question, not a reader's: a reader knows whether they are bored, not whether a relationship has advanced. His words: "I'm not sure the pointed ones are even worth asking. Maybe the smiling one. The scene you cut, maybe." And: "we're being too primed to make sure there's some sort of plot development, some sort of relationship movement in every chapter. By rom-com visual novel or manga standards, this piece has a blistering pace. I don't think that's really our primary concern."

So from Part 2 on every stop uses the sheet below and nothing else. Part 1's two sheets above stay as the record of what its readers were asked; **read Part 1's findings with that in mind** (`part1-readers.md` now says which were asked for and which were volunteered).

- What Story checks itself, on the outline, and no longer asks readers: who is absent (the presence table), whether the turns between the two girls show, whether Kōhei acts.
- **Not a test at all, by his call:** whether something moves in every chapter. A chapter may simply be good company.
- A question about one scene ("How did 12.3 land for you?") is allowed only for a scene Story invented and needs a read on. It is sent as a separate message after that stop's answers are saved, and its answer goes in `stopNb.md`, so it can't color the open answers.
- Four readers on one model gave four identical scores to several questions in Part 1. Treat each number as one opinion.

===== STOP {N}: questions =====
You have read through {WHERE}. Answer every question. Numbers first, then one sentence (two at most) unless a question asks for more.

ANSWER SHEET (copy these labels into stop{N}.md and fill them in)
Q1: ends up with — Nanoha __% / Natsuki __% / neither __%. Why, in a sentence. (The three add to 100.)
Q2: want — Nanoha __% / Natsuki __%. Who do YOU want him to end up with, and how is your heart split? (The two add to 100.)
Q3: care — Nanoha __/10, Natsuki __/10. How much do you care about each girl? A sentence each.
Q4: dream woman — Nanoha __% / Natsuki __% / someone else __%. Who is the woman in his dreams? A sentence. (If the story has told you outright, write TOLD and her name.)
Q5: keep reading — __/10. How much do you want to keep reading, and what do you most want to find out?
Q6: The three scenes that stay with you from this sitting (scene numbers, and a few words each).
Q7: Anything confusing, or that didn't sit right with you? ("Nothing" is a fine answer.)
Q8: Did anything make you smile or laugh? Did anything fall flat? Scene numbers, a few words each. ("Nothing" is a fine answer to either.)
Q9: If one scene from this sitting had to go, which one, and why?
(At the last stop only) Q10: List every file you opened during this test.
