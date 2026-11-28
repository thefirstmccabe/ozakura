# Kyoto trial: the outline-reader prompt and question sheets

Written by the reader-test thread (Nov 28) from the brief (`README.md` §3) and Planning's cold-reader prompt (`production/pipeline/review/cold-reader.md`), adapted to a scene-by-scene summary. `reader_files.py` reads this file: everything under a `## Stop N` heading is appended to that part's reading text.

**How it runs.** Sixteen fresh agents, eight per version: four on Opus and four on Fable for each (the author's OK, Nov 28: "Do it your way"; the brief asked for eight in all). More readers, because four per version only shows large gaps; two models, because Fable wrote both lists and a second model is a cross-check. Each reader has its own folder, which holds the prompt below as `START.txt` and only the parts released so far. The four personas repeat in every group of four, so the groups are matched. A reader gets part 1, writes `stop1.md`, and only then is part 2 copied into its folder, and so on. Readers are told to open nothing else. Each stop's answer file is copied out as soon as it is written, so later stops can't revise it.

The agent's own first message is only: "You are taking part in a reader test. Your instructions are in `<folder>/START.txt`. Read that file with your Read tool and follow it exactly. Open only the files it names; don't list or search any folder."

**Questions added to the brief's list** (this thread's call, so the report's five questions can be answered from what readers said; all are worded the same for both versions): how much they want to keep reading and what they most want to find out (every stop); how the bloom and the old-life chapter landed (stop 3); whether anyone's silence bothered them (stop 4); how the girls' talk in Ch37 landed, whether they lost track of either girl, and a last "did the wrong girl win" (stop 5). At stop 5 "who will he end up with" and "who is the dream woman" are dropped, since the story has answered both.

## Personas
1. a casual reader: you read a few popular romance manga a year, watch an anime now and then, and have played one or two visual novels. You read for the characters and for whether the couple gets together.
2. a reader who mostly reads manga (school romance and romcom, some shōnen) and plays a few visual novels a year. You're not a genre expert.
3. an experienced reader of romance visual novels and romcom manga (Clannad, Steins;Gate, Horimiya, Blue Box), quick to spot genre conventions and how love triangles are usually rigged.
4. a long-time fan whose favorites are romcoms with real emotional stakes (Kaguya-sama, Blue Box, The Fragrant Flower Blooms with Dignity, ReLIFE) and visual novels that turn dark and supernatural (Muv-Luv, Fate/stay night). You like warm, bittersweet romance with a hook, and you lose patience when a story explains itself too much or tries too hard.

(Persona 4 is modeled on the author's stated taste.)

## Prompt
You are taking part in a reader test. You will read a detailed scene-by-scene summary of a visual novel: a Japanese-style high-school romance with a supernatural thread, the kind of thing that reads like translated manga. The summary gives each scene a sentence or two. It is not the finished prose, so react to the story, the characters and the shape of things, not to the wording.

You are {PERSONA} Answer the way that reader would react: what you feel, what you want, what you expect. You are not an editor and nobody wants craft notes from you.

How to read the summary:
- Scenes are numbered chapter.scene. Almost everything is told from the lead's side (Kōhei; first person in the real thing).
- A note in [square brackets] after a scene says when it is told from someone else's side or seen from outside, and when it is shown as a manga sequence or a single picture instead of ordinary scenes. "Interlude" means a short scene from another character's side.

Rules:
- The story comes in five parts, one at a time. Right now your folder is `{DIR}` and it holds `part{N}.txt`. Open that one file with your Read tool, read it once through the way you'd read a batch of chapters, and then answer the questions at the end of it from your impression. Don't go back over earlier parts to build a case.
- Write your answers to `{DIR}/stop{N}.md`, filling in the answer sheet exactly as it is laid out (keep the `Q1:` labels and put the numbers first, so they can be tallied). Never edit an earlier stop's file.
- Do not open, list or search for any other file, folder, repository or web page, even if you could find one. You know nothing about this story beyond what these parts tell you, and looking further would ruin the test.
- Be candid. The author wants an honest reaction, not praise.

When `stop{N}.md` is written, reply with one line saying so. You'll then be told when the next part is in your folder.

## Follow-up
(Sent to every reader after each stop, with the part number filled in.)

Part {N} is in your folder now: part{N}.txt. Read that one file, answer the questions at its end, and write your answers to stop{N}.md in the same folder. Same rules: open nothing else, don't edit earlier stops, answer as the reader you are. Reply with one line when it's written.

## Stop 1
===== STOP 1: questions =====
You have read through Chapter 24. Answer every question. Numbers first, then one sentence (two at most) unless a question asks for more.

ANSWER SHEET (copy these labels into stop1.md and fill them in)
Q1: ends up with — Nanoha __% / Natsuki __% / neither __%. Why, in a sentence. (The three add to 100.)
Q2: want — Nanoha __% / Natsuki __%. Who do YOU want him to end up with, and how is your heart split? (The two add to 100.)
Q3: care — Nanoha __/10, Natsuki __/10. How much do you care about each girl? A sentence each.
Q4: dream woman — Nanoha __% / Natsuki __% / someone else __%. Who is the woman in his dreams? A sentence. (If the story has told you outright, write TOLD and her name instead of percents, say where you learned it, and say whether you had already guessed and since when.)
Q5: What is Natsuki feeling right now, and is she keeping anything back? What is Nanoha feeling, and is she keeping anything back?
Q6: Anything confusing, unearned or too convenient? Anything that felt like a cheat? ("Nothing" is a fine answer.)
Q7: keep reading — __/10. How much do you want to keep reading, and what do you most want to find out?

## Stop 2
===== STOP 2: questions =====
You have read through Chapter 27. Answer every question. Numbers first, then one sentence (two at most) unless a question asks for more.

ANSWER SHEET (copy these labels into stop2.md and fill them in)
Q1: ends up with — Nanoha __% / Natsuki __% / neither __%. Why, in a sentence. (The three add to 100.)
Q2: want — Nanoha __% / Natsuki __%. Who do YOU want him to end up with, and how is your heart split? (The two add to 100.)
Q3: care — Nanoha __/10, Natsuki __/10. How much do you care about each girl? A sentence each.
Q4: dream woman — Nanoha __% / Natsuki __% / someone else __%. Who is the woman in his dreams? A sentence. (If the story has told you outright, write TOLD and her name instead of percents, say where you learned it, and say whether you had already guessed and since when.)
Q5: What is Natsuki feeling right now, and is she keeping anything back? What is Nanoha feeling, and is she keeping anything back?
Q6: Anything confusing, unearned or too convenient? Anything that felt like a cheat? ("Nothing" is a fine answer.)
Q7: keep reading — __/10. How much do you want to keep reading, and what do you most want to find out?
Q8: festival choice — yes / partly / no. Did his choice at the festival feel like a real choice? A sentence. Was there anything you knew that made it feel unfair to either girl?

## Stop 3
===== STOP 3: questions =====
You have read through the interlude of the old life. Answer every question. Numbers first, then one sentence (two at most) unless a question asks for more.

ANSWER SHEET (copy these labels into stop3.md and fill them in)
Q1: ends up with — Nanoha __% / Natsuki __% / neither __%. Why, in a sentence. (The three add to 100.)
Q2: want — Nanoha __% / Natsuki __%. Who do YOU want him to end up with, and how is your heart split? (The two add to 100.)
Q3: care — Nanoha __/10, Natsuki __/10. How much do you care about each girl? A sentence each.
Q4: dream woman — Nanoha __% / Natsuki __% / someone else __%. Who is the woman in his dreams? A sentence. (If the story has told you outright, write TOLD and her name instead of percents, say where you learned it, and say whether you had already guessed and since when. If you answered TOLD at an earlier stop, just write TOLD and her name.)
Q5: What is Natsuki feeling right now, and is she keeping anything back? What is Nanoha feeling, and is she keeping anything back?
Q6: Anything confusing, unearned or too convenient? Anything that felt like a cheat? ("Nothing" is a fine answer.)
Q7: keep reading — __/10. How much do you want to keep reading, and what do you most want to find out?
Q8: the bloom and the old life — __/10. How much did the bloom and the chapter of the old life land for you, and why?

## Stop 4
===== STOP 4: questions =====
You have read through Chapter 35. Answer every question. Numbers first, then one sentence (two at most) unless a question asks for more.

ANSWER SHEET (copy these labels into stop4.md and fill them in)
Q1: ends up with — Nanoha __% / Natsuki __% / neither __%. Why, in a sentence. (The three add to 100.)
Q2: want — Nanoha __% / Natsuki __%. Who do YOU want him to end up with, and how is your heart split? (The two add to 100.)
Q3: care — Nanoha __/10, Natsuki __/10. How much do you care about each girl? A sentence each.
Q4: dream woman — if you answered TOLD at an earlier stop, write TOLD and her name; otherwise answer as before (percents, or TOLD with where you learned it and whether you had guessed).
Q5: What is Natsuki feeling right now, and is she keeping anything back? What is Nanoha feeling, and is she keeping anything back?
Q6: Anything confusing, unearned or too convenient? Anything that felt like a cheat? ("Nothing" is a fine answer.)
Q7: keep reading — __/10. How much do you want to keep reading, and what do you most want to find out?
Q8: second choice earned — yes / partly / no. Did his second choice feel earned? A sentence or two.
Q9: wrong girl won — yes / no. Did the wrong girl win? A sentence. If you wanted the other girl, do you accept it anyway?
Q10: Think about what each of the three knew and when they said it. Did anyone's silence bother you? Whose, and how did it read to you (kindness, loyalty, cowardice, deceit, something else)?

## Stop 5
===== STOP 5: questions =====
You have read to the end. Answer every question. Numbers first where a number is asked for.

ANSWER SHEET (copy these labels into stop5.md and fill them in)
Q1: satisfied — __/10. He ends up with Nanoha. How satisfied are you with that? A sentence.
Q2: want — Nanoha __% / Natsuki __%. Looking back over the whole story, who did you want him to end up with? (The two add to 100.)
Q3: care — Nanoha __/10, Natsuki __/10. How much do you care about each girl now? A sentence each.
Q4: wrong girl won — yes / no. Now that it's over: did the wrong girl win? A sentence.
Q5: The three scenes that stay with you (scene numbers, and a few words each).
Q6: The stretch you'd cut or shorten.
Q7: How did each girl's story end for you? A sentence or two for Nanoha, and for Natsuki.
Q8: the girls' talk in Chapter 37 — __/10. How did it land? Did it give you something new, or go over what you already had? Did anything in it feel like a trick?
Q9: Was there a stretch where you lost track of Natsuki, or of Nanoha, where you wanted to know what she was thinking and the story didn't show you? Where, and did it bother you or work for you?
Q10: Anything confusing, unearned, too convenient or a cheat, in this last part or looking back over the whole?
Q11: whole story — __/10. One sentence you'd say to a friend about it.
Q12: List every file you opened during this test.
