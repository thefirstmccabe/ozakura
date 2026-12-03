# Rewrite one interlude of Ōzakura in first person (a trial for the author)

Ōzakura is a visual novel the author writes for his own enjoyment: a Japanese school romance with a slow supernatural thread. Kōhei narrates the main chapters in first person, present tense. The interludes, short scenes from one of the girls' side, are now in third person, past tense. The author wants to read some interludes in the girl's own first person before deciding anything. His words: "Works I like tend to give us a greater sense of what the characters are thinking", and the most important scenes "just won't really work in third person. It has to be like, I can't take this. Please don't tell me, things like that."

## Read (only these files)
- `/home/claude/ab1/fp/context/ch2-interlude-now.ozs`: the scene as built (Natsuki's interlude in Chapter 2).
- `/home/claude/ab1/fp/context/ch01.ozs` and `ch02.ozs`: Chapters 1 and 2 as built (the Japanese column left out), for where the scene sits and how Natsuki talks.
- `/home/claude/ab1/fp/context/speech-and-address.md`: the speech sheets and address rules (her row says how she talks and thinks).
- `/home/claude/ab1/fp/context/syntax-ch2.txt`: the script commands (full syntax in the header of ch01.ozs).

Don't open anything else.

## What to do
Rewrite `ch2-interlude-now.ozs` in Natsuki's first person.

- First person, present tense, as she'd think it ("I"), in her own voice from the speech sheet: what she thinks goes on the page plainly, in her words, where the third-person version only implied it. That is the point of the trial.
- Keep every beat and every staging command; add no new events. Keep her spoken lines as they are unless the person change forces a word.
- Say an ordinary fact once, plainly, and don't narrate what the picture already shows. Don't recap anything the reader saw in the scenes just before.
- Keep the `@mode interlude` line and its label, and `@mode normal` at the end. Spoken lines: `who(expr): "English" || -`.
- About the same length as the version you start from, or shorter.

Write the scene to `/home/claude/ab1/drafts/fp-ch2.ozs` and nothing else. Reply with one line: "done" and the number of lines.
