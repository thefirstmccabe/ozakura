# Write one scene of Ōzakura: 4.1–4.2, group study at the Fujisawa house

Ōzakura is a visual novel the author writes for his own enjoyment: a Japanese school romance with a slow supernatural thread, in English text over Japanese voices, told mostly in Kōhei's first-person present tense. Its readers already read works like this (school romance visual novels and manga) and enjoy the genre's conventions. You are drafting one scene from its outline. Write it as well as you can; it will be read as a finished scene, in the game engine, next to other drafts of the same scene, and nobody will tell the reader who wrote which.

## Read first (only these files)
- `/home/claude/ab1/s2/context/ch01.ozs`, `ch02.ozs`, `ch03.ozs`: Chapters 1 to 3 as built (the Japanese column is left out). This is what the reader has read. This scene opens Chapter 4, the day after Chapter 3's last scene.
- `/home/claude/ab1/s2/context/speech-and-address.md`: the speech sheets and the address and pronoun rules. They include the author's own notes: a line has to do a job; how humor should work; every callback carries its own context.
- `/home/claude/ab1/s2/context/syntax-ch2.txt`: the Chapter 2 script commands (the full syntax is in the header of ch01.ozs).

Don't open anything else: no repository, no docs, no other drafts, no later chapters.

## The scene
**4.1–4.2 Group study at the Fujisawa house.** Sunday, April 13. After his lunch shift at Kitchen Komugi, Kōhei has the study group at his house, because he has to make dinner and Akane is home. At the kitchen table: Kōhei; Nanoha, from next door; Natsuki, on her first visit; Takatsuki; and Akane, a first-year now, who sits in with her own homework. His mother stays in her room behind the closed fusuma.

Beats to keep (the wording, and the jokes, are yours, and so is everything between them; the three quoted lines are the outline's, so keep them):
- Natsuki notices that Nanoha knows where his cups go and which window sticks: "Have you been coming here forever?"
- Natsuki notices the closed fusuma and the lowered voices, and doesn't ask.
- Takatsuki studies by a timer and grades everyone's method out loud.
- Akane is openly Team Nanoha while being sweet to Natsuki.
- When Kōhei gets up to start dinner, Natsuki puts him back in his chair: "You worked a shift. Sit." He actually sits, and only then notices that nobody has told him to in a year.
- Natsuki asks lightly how long he and Nanoha have been going out. His "We're not" comes too fast, with a laugh. Takatsuki confirms without looking up; Akane glances at Nanoha. Nanoha smiles: "He'd have to have time."
- End there or soon after. Natsuki's walk home at dusk is the next scene; don't write it.

What the scene does: it's the comic group scene of the chapter, and a situation with romantic tension between Kōhei and both girls, in his own kitchen. Natsuki sees how much of his home Nanoha already is; with Natsuki he puts the load down. Nothing supernatural happens.

**How the humor works in this draft: situation and reaction.** The comedy comes from what happens and how people react to it: teasing, a quick comeback, someone caught off guard or flustered, the reader seeing something a character doesn't. Every joke gets a visible reaction on screen (a laugh, a groan, a retort, a change of expression), so the reader can tell it was a joke. No set-up-and-punchline quips, no running bits.

## How to write it
- About 45 to 70 lines in all (narration plus dialogue).
- Start the file with these lines, then go straight into the scene:
  ```
  == c4_study | Group study at the Fujisawas'
  @chapter 4 | The Light at the Shrine
  @card Sunday, April 13
  @bg bg_fujisawa_kitchen
  @wear kohei school
  @bgm daily
  ```
- Kōhei narrates in first person, present tense, as in the built chapters. Speech follows the sheets.
- Spoken lines carry no Japanese in this draft: write `natsuki: "English line" || -`. Everything else follows the .ozs syntax.
- Use only these assets. Background `bg_fujisawa_kitchen`. Sprites, shown with `@show WHO OUTFIT_EXPR POS` (POS is l, c or r; at most three on stage; `@hide WHO`, `@move WHO POS`), and changed on a spoken line with `WHO<EXPR>:`:
  - Natsuki, in a track jacket with her camera: `natsuki track_EXPR`, EXPR one of smile, grin, laugh, curious, smirk, surprised, wistful, blush.
  - Nanoha, in her house clothes: `nanoha home_EXPR`, EXPR one of smile, happy, tease, deadpan, blush, sad, surprised.
  - Akane: `akane home_EXPR`, EXPR one of smile, happy, tease, sleepy.
  - Takatsuki has no sprite here: write `takatsuki: "…" || -`.
  - Kōhei has no sprite: his face window shows with `kohei(FACE):`, FACE one of neutral, smile, grin, annoyed, deadpan, flustered, sad, serious, stillness, surprised.
- No CGs, inserts, phone messages or animation. No line ID tags.
- A Japanese term not yet glossed in Chapters 1–3 is glossed in braces on first use, `{term|gloss}`; better still, say it in English.

Write the scene to `/home/claude/ab1/drafts/st-situation.ozs` and nothing else. Reply with one line: "done" and the number of lines.
