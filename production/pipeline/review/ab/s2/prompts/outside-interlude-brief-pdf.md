# Write one scene of Ōzakura: 4.4, Interlude: Nanoha, and the first childhood flashback

Ōzakura is a visual novel the author writes for his own enjoyment: a Japanese school romance with a slow supernatural thread, in English text over Japanese voices, told mostly in Kōhei's first-person present tense. Its readers already read works like this (school romance visual novels and manga) and enjoy the genre's conventions. You are drafting one scene from its outline. Write it as well as you can; it will be read as a finished scene, in the game engine, next to other drafts of the same scene, and nobody will tell the reader who wrote which.

## The files you have
They follow this brief in the same PDF, each between ===== markers. In the scripts, the Japanese voice text on spoken lines has been replaced by `-` and line-ID tags removed, since this draft is English only. In this PDF, a non-breaking hyphen (‑) at the end of a line stands for a plain hyphen (-), a long line wraps onto an indented next line, and the emoji in Chapter 2's text messages don't display.
- `ch01.ozs`, `ch02.ozs`, `ch03.ozs`: Chapters 1 to 3 as built. This is what the reader has read. Chapter 4's first scene comes between Chapter 3 and this one; what happens in it is summarized below.
- `speech-and-address.md`: the speech sheets and the address and pronoun rules, including those for the childhood flashbacks. They include the author's own notes: a line has to do a job; how humor should work; every callback carries its own context.
- `syntax-ch2.txt`: the Chapter 2 script commands (the full syntax is in the header of ch01.ozs).

Use nothing else.

## The scene
**4.4 Interlude: Nanoha, and FB1 from her side.** Sunday night, April 13, in Nanoha's room. An interlude: third person, past tense, close on Nanoha, like the interludes in Chapters 1 and 2.

What happened earlier that day (Chapter 4's first scene, not written yet, so the reader has just seen it): the study group met at the Fujisawa kitchen table. It was Natsuki's first visit; she noticed that Nanoha knew where Kōhei's cups go and which window sticks ("Have you been coming here forever?"), and she noticed his mother's closed door and didn't ask. When Kōhei got up to start dinner, Natsuki put him back in his chair: "You worked a shift. Sit." He sat. Later Natsuki asked how long he and Nanoha had been going out; his "We're not" came too fast, with a laugh; Takatsuki confirmed it without looking up, Akane glanced at Nanoha, and Nanoha smiled: "He'd have to have time." Natsuki went home at dusk. And the day before (Chapter 3), under the Ōzakura's low branch, Nanoha saw a small point of light; the reader saw it too, and Kōhei's narration never mentioned it.

Beats to keep (the wording is yours, and so is everything between them; the quoted lines are the outline's, so keep them):
- That night, hair in the bedtime bun, she turns Usagi-san to face the wall: "He knows what he did."
- Then the thing she hasn't let herself think about since Saturday: the light under the tree. "…You came back." She remembers.
- **FB1, one evening when they were about seven.** Her friend the light is gone without a goodbye. The grown-ups humor her and the other kids make fun of her. Kōhei is the one who believes her: he has searched the shrine grounds with her for weeks, and they leave cookies on the boulder every day. At dusk she runs to a glint on the boulder, "…You came back," and it's only a bottle cap. He doesn't laugh.
- Walking them home after dark, Genji (her grandfather, the shrine's old priest) has them thank the path behind them: "Thank you for seeing us home." Nobody explains why; it's one of his habits, like "Just stopping for a rest" in Chapter 3, and it should leave a faint chill.
- It's implied, never said, that this is when she fell in love with him.
- Back in the present, she thinks of Natsuki telling him to sit, and that she would never have said it; she'd have just helped. Her regret, turned inward.
- Across the gap, his light is on. She doesn't open the window.

What the scene does: it gives Nanoha's inner life at the same depth as Natsuki's, and shows that her line to something uncanny (the light) is older than Natsuki's arrival. The reader learns the childhood friend was a light and that Kōhei believed her. Not yet: what the light is, or any link to Kōhei's dream of another life. The light doesn't appear in the flashback.

## How to write it
- About 45 to 70 lines in all (narration plus dialogue).
- Start the file with these lines, and end it with `@mode normal`:
  ```
  == c4_nanoha | Interlude: Nanoha
  @mode interlude Interlude: Nanoha
  @bg bg_houses_night_lit
  @bgm nanoha
  ```
- Spoken lines carry no Japanese in this draft: write `nanoha(smile): "English line" || -`. Everything else follows the .ozs syntax. A thought she doesn't say aloud goes in narration.
- Use only these assets:
  - Backgrounds: `bg_houses_night_lit` (the two houses at night, both upstairs windows lit; it stands in for her room) for the present, and `bg_shrine_tree_day` (the Ōzakura with the boulder below it) for the flashback; switch with `@bg NAME fade`.
  - Present-day Nanoha appears only in her face window: `nanoha(EXPR):`, EXPR one of smile, happy, tease, deadpan, blush, sad, surprised.
  - In the flashback the children and Genji have no pictures: write `nanoha_child: "…" || -`, `kohei_child: "…" || -` and `genji: "…" || -`, with no expression.
  - Music, if you want it: `@bgm nanoha`, `@bgm childhood`.
- No CGs, inserts, phone messages or animation. No line ID tags.
- A Japanese term not yet glossed in Chapters 1–3 is glossed in braces on first use, `{term|gloss}`; better still, say it in English.

Reply with the scene file and nothing else: start with the `==` line, end with `@mode normal`, no code fences and no commentary. Write spoken lines with a plain hyphen: `|| -`.
