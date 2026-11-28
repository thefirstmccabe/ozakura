# Kyoto trial: the head-to-head

Added by the reader-test thread on Nov 28, at the author's ask ("let's just give like 4 readers head to head and see what they like better"). The first run (`results.md`) gave each reader one version, so nobody could say which they preferred. Here each reader reads both. `head_to_head.py` reads this file.

**How it runs.** Four fresh readers, one per persona (the personas are in `reader-prompt.md`), two on Opus and two on Fable. Two read the list of record first and two read the Kyoto trial first, one of each model in each order. A reader gets Part 1 and the rest of its first version, answers a short sheet, and only then gets the second version: the three scenes before Kyoto that differ, then everything from Kyoto on. The versions are never named to the reader; they are "the first version" and "the second version."

| Reader | Persona | Model | Reads first |
|---|---|---|---|
| H1 | 1 | Opus | the list of record (A) |
| H2 | 2 | Fable | the Kyoto trial (B) |
| H3 | 3 | Opus | the Kyoto trial (B) |
| H4 | 4 | Fable | the list of record (A) |

## Prompt
You are taking part in a reader test. You will read a detailed scene-by-scene summary of a visual novel: a Japanese-style high-school romance with a supernatural thread, the kind of thing that reads like translated manga. The summary gives each scene a sentence or two. It is not the finished prose, so react to the story, the characters and the shape of things, not to the wording.

The author has two versions of this story and wants to know which one readers like better. You will read one version in full, answer a few questions, and then read the other.

You are {PERSONA} Answer the way that reader would react: what you feel, what you want, what you expect. You are not an editor and nobody wants craft notes from you.

How to read the summary:
- Scenes are numbered chapter.scene. Almost everything is told from the lead's side (Kōhei; first person in the real thing).
- A note in [square brackets] after a scene says when it is told from someone else's side or seen from outside, and when it is shown as a manga sequence or a single picture instead of ordinary scenes. "Interlude" means a short scene from another character's side.
- Gaps in the scene numbers mean nothing.

Rules:
- Your folder is `{DIR}`. Right now it holds `first-version.txt`. Open that one file with your Read tool and read it once through, start to finish. Then answer the questions at the end of it from your impression.
- Write your answers to `{DIR}/stop1.md`, filling in the answer sheet as it is laid out (keep the `Q1:` labels and put the numbers or the one-word answers first, so they can be tallied).
- Do not open, list or search for any other file, folder, repository or web page, even if you could find one. You know nothing about this story beyond what these files tell you, and looking further would ruin the test.
- Be candid. The author wants an honest reaction, not praise, and has no favorite between the two.

When `stop1.md` is written, reply with one line saying so. You'll then be told when the second version is in your folder.

## Follow-up
The second version is in your folder now: second-version.txt. It begins with the few early scenes that differ and then gives the story in full from Chapter 25 on. Much of it repeats what you read; read it through anyway, as that version's story. Then answer the questions at its end and write them to stop2.md in the same folder. Same rules: open nothing else, don't edit stop1.md, answer as the reader you are. Reply with one line when it's written.

## Stop 1
===== STOP 1: questions =====
You have read the first version to the end. Numbers first, then a sentence or two.

ANSWER SHEET (copy these labels into stop1.md and fill them in)
Q1: whole story — __/10. One sentence you'd say to a friend about it.
Q2: satisfied — __/10. He ends up with Nanoha. How satisfied are you with that?
Q3: care — Nanoha __/10, Natsuki __/10. A sentence each.
Q4: The part of the story that worked best for you, and the part that worked least. A sentence each.
Q5: Was there a stretch where you wanted to know what Natsuki, or Nanoha, was thinking and the story didn't show you? Where, and did it bother you or work for you?

## Stop 2
===== STOP 2: questions =====
You have now read the same story told two ways. Call them the FIRST version (the one you read first) and the SECOND version (this one). Put the one-word answer first, then a sentence or two unless more is asked for.

ANSWER SHEET (copy these labels into stop2.md and fill them in)
Q1: prefer — FIRST / SECOND. Which version would you rather read in full? Then how strongly: slightly / clearly / strongly. Then three or four sentences on why.
Q2: scores — FIRST __/10, SECOND __/10. The whole story in each version, now that you have seen both.
Q3: For each of these, answer FIRST, SECOND or SAME (which version did it better), with a sentence:
  a) Natsuki:
  b) Nanoha:
  c) Kōhei:
  d) the Kyoto trip:
  e) his choice at the festival:
  f) the weeks he and Nanoha are a couple, Christmas included:
  g) the bloom and the old life:
  h) the days after the bloom, and his second choice:
  i) the two girls' talk in Chapter 37:
  j) the ending:
Q4: What does the version you prefer lose that the other one had? Name the one thing you would carry over.
Q5: middle — FIRST / SECOND / SAME. Which version made you want to keep reading more between the festival and the bloom? A sentence.
Q6: stakes — FIRST / SECOND / SAME. In which version did you care more about who he would choose? A sentence.
Q7: order — yes / not sure / no. Would you prefer the same version if you had read them the other way round? A sentence.
Q8: List every file you opened during this test.
