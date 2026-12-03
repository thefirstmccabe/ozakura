# Write one scene of Ōzakura: 2.7, the bridge at dusk

Ōzakura is a visual novel the author writes for his own enjoyment: a Japanese school romance with a slow supernatural thread, in English text over Japanese voices, told mostly in Kōhei's first-person present tense. You are drafting one scene from its outline. Write it as well as you can; it will be read as a finished scene, in the game engine, next to other drafts of the same scene, and nobody will tell the reader who wrote which.

## Read first (only these files)
- `/home/claude/ab1/context/ch01.ozs`: Chapter 1 as built (the prologue, the cold open and Ch1). Context and voice: this is what the reader has read.
- `/home/claude/ab1/context/ch02-before-the-bridge.ozs`: Chapter 2 up to this scene, as built. The scene follows directly after its last scene (the mop race and the catch).
- `/home/claude/ab1/context/speech-and-address.md`: the speech sheets and the address and pronoun rules. They're rules, including the author's: a line has to do a job; how humor should work; every callback carries its own context.
- `/home/claude/ab1/context/ch02-syntax.txt`: the Chapter 2 script commands (the full syntax is in the header of ch01.ozs).

Don't open anything else: no repository, no docs, no other drafts, no later chapters.

## The scene
**2.7 The bridge at dusk.** Their first walk alone, right after practice and the mop race (she slipped, he caught her, and a tear came that she couldn't explain; neither of them has said anything about it). Wednesday, April 9, at dusk, on the bridge over the river on the way home.

Beats to keep (the wording is yours, and so is everything between them):
- She asks whether he'll be at club practice on Saturday mornings.
- She counters: only if he tells her one thing he does for fun. He has to think about it.
- His answer: Saturday afternoons are free, and he spends them carrying trash bags up at a shrine (he helps the old priest there).
- She decides that's her project, then. He asks "What is?" and she doesn't answer.
- She says she's been wanting to photograph the big tree at the shrine anyway, so she'll come Saturday. Half a date, unnamed by either of them.
- Then they part, and he goes home up the hill.

What the scene does in the story: with Natsuki he puts the load down; she is direct and never handles him carefully. The pull between them is visible to the reader, but neither names it. Nothing supernatural happens on screen. Don't explain the catch or the tear. Natsuki's "project" (him having fun) is answered only in Chapter 3, so here it stays unanswered.

## How to write it
- About 30 to 45 lines in all (narration plus dialogue), like the scenes around it.
- Kōhei narrates in first person, present tense, as in the built chapters. Natsuki's speech follows her sheet.
- Spoken lines carry no Japanese in this draft: write `natsuki: "English line" || -`. Everything else follows the .ozs syntax.
- Use only these assets. Backgrounds: `bg_bridge_dusk`, then `bg_houses_night_lit` when he's home. Natsuki's sprite: `@show natsuki school_EXPR c` (and `@hide natsuki`), with EXPR one of smile, grin, laugh, curious, smirk, surprised, wistful, blush; change it on a spoken line with `natsuki<EXPR>:`. Kōhei has no sprite: his face window shows with `kohei(FACE):`, FACE one of neutral, smile, grin, annoyed, deadpan, flustered, sad, serious, stillness, surprised. Music: `@bgm natsuki`. Start with `@wear kohei school`. No new CGs, inserts or animation.
- Start the file with the line `== c2_bridge | The bridge at dusk`. No line ID tags.
- A Japanese term that hasn't been glossed earlier in the story is glossed in braces on first use, `{term|gloss}`; better still, say it in English.

Write the scene to `/home/claude/ab1/drafts/br-sonnet.ozs` and nothing else. Reply with one line: "done" and the number of lines.
