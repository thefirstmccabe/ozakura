# Write one scene of Ōzakura: 2.1, Tuesday night at Kitchen Komugi

Ōzakura is a visual novel the author writes for his own enjoyment: a Japanese school romance with a slow supernatural thread, in English text over Japanese voices, told mostly in Kōhei's first-person present tense. You are drafting one scene from its outline. It will be read as a finished scene, in the game engine, next to other drafts of the same scene, and nobody will tell the reader who wrote which.

## Read first (only these files)
- `/home/claude/ab1/context/ch01.ozs`: Chapter 1 as built (the prologue, the cold open and Ch1). Context and voice: this is what the reader has read. This scene opens Chapter 2, the next day.
- `/home/claude/ab1/context/speech-and-address.md`: the speech sheets and the address and pronoun rules. They're rules, including the author's: a line has to do a job; how humor should work; every callback carries its own context.
- `/home/claude/ab1/context/ch02-syntax.txt`: the Chapter 2 script commands (the full syntax is in the header of ch01.ozs).

Don't open anything else: no repository, no docs, no other drafts, no later chapters.

## The scene
**2.1 Tuesday night, Kitchen Komugi.** Tuesday, April 8, the second day of the school year. Kōhei works three evenings a week, five-thirty to close, at Kitchen Komugi, the family restaurant by the station (the dish pit, the drink bar, the register). His younger sister Akane, who is often unwell, eats the dinner he left for her at home. His father died; nobody at school mentions why he works.

Beats to keep (the wording, and the jokes, are yours):
- He's at work, and the manager leans on him.
- Natsuki comes in with a group of girls from their class, still loud from karaoke. They already call her "Nacchan." She finds him in the restaurant's apron.
- She teases him and orders badly on purpose.
- She stays after the others leave, until close, talking while he wipes tables: about the town, never about him, and never handling him carefully. (She doesn't ask why a second-year works three shifts a week; people usually do.)
- She gets him to laugh twice.
- She leaves. Only after she's gone does he notice he talked more tonight than he has in months.

What the scene does: it's the first time the reader sees him put the load down with Natsuki. It's a comic scene. Keep it short.

**How the humor works in this draft: situation and reaction.** The comedy comes from what happens and how people react to it: teasing, a quick comeback, someone caught off guard or flustered, the reader seeing something a character doesn't. Every joke gets a visible reaction on screen (a laugh, a groan, a retort, a change of expression), so the reader can tell it was a joke. No set-up-and-punchline quips, no running bits.

## How to write it
- About 30 to 45 lines in all (narration plus dialogue).
- Start the file with these lines, then go straight into the restaurant:
  ```
  == c2_tuesday | Tuesday night at Kitchen Komugi
  @chapter 2 | Kendo
  @card Tuesday, April 8
  @bg bg_restaurant_night
  @wear kohei work
  @bgm daily
  ```
- Kōhei narrates in first person, present tense, as in Chapter 1. Speech follows the sheets.
- Spoken lines carry no Japanese in this draft: write `natsuki: "English line" || -`. Everything else follows the .ozs syntax. The manager and the girls have no sprite: write `manager: "…" || -` and `classmate: "…" || -`.
- Use only these assets. Background `bg_restaurant_night` (and `bg_houses_night` if you end on his walk home). Natsuki's sprite: `@show natsuki school_EXPR c` and `@hide natsuki`, EXPR one of smile, grin, laugh, curious, smirk, surprised, wistful, blush; change it on a spoken line with `natsuki<EXPR>:`. Kōhei has no sprite: his face window shows with `kohei(FACE):`, FACE one of neutral, smile, grin, annoyed, deadpan, flustered, sad, serious, stillness, surprised (he's in his work apron). Sound: `@sfx door_slide` for the door; music `@bgm daily`, then `@bgm natsuki` when she comes in if you like. One existing picture you may use, or not: `@cg cg_akane_selfie` (Akane's photo of her empty dinner container, sent to him at seven; end it with `@cg -`). No other CGs, inserts or animation.
- No line ID tags. A Japanese term not yet glossed in Chapter 1 is glossed in braces on first use, `{term|gloss}`; better still, say it in English.

Write the scene to `/home/claude/ab1/drafts/rs-situation.ozs` and nothing else. Reply with one line: "done" and the number of lines.
