# Nov 29 candidates against the Nov 22 baseline

Ground truth: 46 scored items, 32 catchable from the text, 5 failed jokes [P]. Each cell is run 1 / run 2, and in brackets how many items were caught in both runs. Strict = hit; lenient = hit or partial. Findings are per run; "matched" is how many matched an author item. 7 verdicts changed by the independent audit are applied.

| Configuration | Strict | Lenient | Text items, strict | Failed jokes, strict | Findings (r1 / r2) | Matched share |
|---|---|---|---|---|---|---|
| Baseline, all eight checks (Nov 22) | 12 / 10 (both 6) | 31 / 24 (both 20) | 10 / 9 (both 5) | 0 / 1 (both 0) | 689 / 708 | 10% / 8% |
| Old cold readers, the three together | 7 / 4 (both 4) | 15 / 10 (both 9) | 7 / 4 (both 4) | 0 / 0 (both 0) | 330 / 334 | 9% / 6% |
| New readers: fan1 + fan2 + wide | 15 / 14 (both 13) | 28 / 26 (both 22) | 15 / 14 (both 13) | 1 / 1 (both 1) | 401 / 372 | 18% / 17% |
| New readers + confusion reader | 15 / 15 (both 14) | 28 / 29 (both 25) | 15 / 15 (both 14) | 1 / 1 (both 1) | 479 / 449 | 18% / 18% |
| fan1 (Opus) | 12 / 11 (both 10) | 21 / 20 (both 17) | 12 / 11 (both 10) | 1 / 1 (both 1) | 136 / 119 | 18% / 19% |
| fan2 (Sonnet) | 8 / 7 (both 7) | 16 / 16 (both 12) | 8 / 7 (both 7) | 0 / 0 (both 0) | 111 / 115 | 16% / 13% |
| wide, back after a gap (Opus) | 12 / 13 (both 9) | 26 / 22 (both 20) | 12 / 13 (both 9) | 1 / 1 (both 1) | 154 / 138 | 20% / 20% |
| Confusion reader (Sonnet) | 6 / 7 (both 6) | 12 / 15 (both 10) | 6 / 7 (both 6) | 0 / 0 (both 0) | 78 / 77 | 19% / 22% |
| Taste judge, Opus | 9 / 9 (both 8) | 13 / 12 (both 12) | 9 / 9 (both 8) | 1 / 1 (both 1) | 61 / 61 | 21% / 19% |
| Taste judge, Sonnet | 9 / 9 (both 7) | 12 / 15 (both 10) | 9 / 9 (both 7) | 2 / 2 (both 1) | 72 / 60 | 15% / 21% |
| Both judges | 12 / 12 (both 10) | 18 / 18 (both 16) | 12 / 12 (both 10) | 2 / 3 (both 2) | 133 / 121 | 18% / 20% |
| Kept checks (continuity, diagnosis, lint, on-model, build) | 6 / 7 (both 3) | 23 / 19 (both 14) | 4 / 6 (both 2) | 0 / 1 (both 0) | 359 / 374 | 11% / 9% |
| Kept + new readers + confusion | 19 / 19 (both 18) | 35 / 35 (both 30) | 17 / 18 (both 17) | 1 / 2 (both 1) | 838 / 823 | 15% / 14% |
| Kept + new readers + confusion + judge (Opus) | 20 / 20 (both 19) | 35 / 35 (both 30) | 18 / 19 (both 18) | 2 / 2 (both 2) | 899 / 884 | 15% / 14% |
| Kept + new readers + confusion + judge (Sonnet) | 21 / 21 (both 20) | 36 / 36 (both 31) | 19 / 20 (both 19) | 3 / 4 (both 3) | 910 / 883 | 15% / 14% |
| **Proposed set [P]:** kept + fan1 + wide + judge (Sonnet) | 21 / 21 (both 20) | 36 / 36 (both 31) | 19 / 20 (both 19) | 3 / 4 (both 3) | 721 / 691 | 14% / 14% |
| Triage punch list, Sonnet | 11 / 11 (both 8) | 15 / 14 (both 10) | 11 / 11 (both 8) | 0 / 1 (both 0) | 73 / 72 | 17% / 18% |
| Triage, Sonnet: punch + other list | 12 / 12 (both 9) | 27 / 25 (both 20) | 11 / 11 (both 8) | 0 / 1 (both 0) | 178 / 148 | 18% / 17% |

## By build (strict, run 1 / run 2)

| Configuration | b0-ch1-oct17 | b1-ch1-oct18 | b2-ch2-oct25 | b3-ch3-nov2 |
|---|---|---|---|---|
| Baseline, all eight checks (Nov 22) | 1 / 2 of 6 | 2 / 3 of 7 | 6 / 4 of 22 | 3 / 1 of 11 |
| Old cold readers, the three together | 1 / 1 of 6 | 1 / 0 of 7 | 5 / 3 of 22 | 0 / 0 of 11 |
| New readers: fan1 + fan2 + wide | 1 / 1 of 6 | 3 / 1 of 7 | 7 / 8 of 22 | 4 / 4 of 11 |
| New readers + confusion reader | 1 / 1 of 6 | 3 / 2 of 7 | 7 / 8 of 22 | 4 / 4 of 11 |
| fan1 (Opus) | 0 / 1 of 6 | 2 / 0 of 7 | 6 / 6 of 22 | 4 / 4 of 11 |
| fan2 (Sonnet) | 1 / 0 of 6 | 0 / 0 of 7 | 5 / 5 of 22 | 2 / 2 of 11 |
| wide, back after a gap (Opus) | 1 / 0 of 6 | 2 / 1 of 7 | 7 / 8 of 22 | 2 / 4 of 11 |
| Confusion reader (Sonnet) | 0 / 0 of 6 | 1 / 1 of 7 | 3 / 4 of 22 | 2 / 2 of 11 |
| Taste judge, Opus | 1 / 1 of 6 | 3 / 3 of 7 | 4 / 4 of 22 | 1 / 1 of 11 |
| Taste judge, Sonnet | 1 / 0 of 6 | 2 / 4 of 7 | 4 / 4 of 22 | 2 / 1 of 11 |
| Both judges | 1 / 1 of 6 | 3 / 4 of 7 | 6 / 6 of 22 | 2 / 1 of 11 |
| Kept checks (continuity, diagnosis, lint, on-model, build) | 0 / 1 of 6 | 1 / 3 of 7 | 2 / 2 of 22 | 3 / 1 of 11 |
| Kept + new readers + confusion | 1 / 2 of 6 | 4 / 4 of 7 | 8 / 8 of 22 | 6 / 5 of 11 |
| Kept + new readers + confusion + judge (Opus) | 2 / 2 of 6 | 4 / 4 of 7 | 8 / 9 of 22 | 6 / 5 of 11 |
| Kept + new readers + confusion + judge (Sonnet) | 2 / 2 of 6 | 4 / 5 of 7 | 9 / 9 of 22 | 6 / 5 of 11 |
| **Proposed set [P]:** kept + fan1 + wide + judge (Sonnet) | 2 / 2 of 6 | 4 / 5 of 7 | 9 / 9 of 22 | 6 / 5 of 11 |
| Triage punch list, Sonnet | 0 / 0 of 6 | 1 / 4 of 7 | 7 / 5 of 22 | 3 / 2 of 11 |
| Triage, Sonnet: punch + other list | 0 / 0 of 6 | 2 / 5 of 7 | 7 / 5 of 22 | 3 / 2 of 11 |

## By kind (strict, run 1 / run 2)

| Configuration | callback | continuity | engine | explains | flat | look-voice | overplayed | staging | story | term | tone | unclear |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline, all eight checks (Nov 22) | 0 / 0 of 2 | 1 / 1 of 1 | 1 / 0 of 6 | 4 / 2 of 6 | 0 / 0 of 3 | 0 / 0 of 2 | 0 / 1 of 2 | 1 / 1 of 8 | 1 / 1 of 2 | 2 / 0 of 4 | 0 / 1 of 2 | 2 / 3 of 8 |
| Old cold readers, the three together | 0 / 0 of 2 | 1 / 1 of 1 | 0 / 0 of 6 | 2 / 0 of 6 | 0 / 0 of 3 | 0 / 0 of 2 | 0 / 0 of 2 | 0 / 0 of 8 | 1 / 1 of 2 | 1 / 0 of 4 | 0 / 0 of 2 | 2 / 2 of 8 |
| New readers: fan1 + fan2 + wide | 2 / 2 of 2 | 1 / 1 of 1 | 0 / 0 of 6 | 4 / 3 of 6 | 0 / 0 of 3 | 0 / 0 of 2 | 1 / 1 of 2 | 0 / 0 of 8 | 1 / 1 of 2 | 1 / 1 of 4 | 0 / 0 of 2 | 5 / 5 of 8 |
| New readers + confusion reader | 2 / 2 of 2 | 1 / 1 of 1 | 0 / 0 of 6 | 4 / 3 of 6 | 0 / 0 of 3 | 0 / 0 of 2 | 1 / 1 of 2 | 0 / 0 of 8 | 1 / 1 of 2 | 1 / 2 of 4 | 0 / 0 of 2 | 5 / 5 of 8 |
| fan1 (Opus) | 2 / 2 of 2 | 0 / 1 of 1 | 0 / 0 of 6 | 3 / 3 of 6 | 0 / 0 of 3 | 0 / 0 of 2 | 1 / 0 of 2 | 0 / 0 of 8 | 1 / 1 of 2 | 1 / 0 of 4 | 0 / 0 of 2 | 4 / 4 of 8 |
| fan2 (Sonnet) | 1 / 1 of 2 | 1 / 0 of 1 | 0 / 0 of 6 | 3 / 3 of 6 | 0 / 0 of 3 | 0 / 0 of 2 | 0 / 0 of 2 | 0 / 0 of 8 | 1 / 1 of 2 | 0 / 0 of 4 | 0 / 0 of 2 | 2 / 2 of 8 |
| wide, back after a gap (Opus) | 2 / 2 of 2 | 1 / 0 of 1 | 0 / 0 of 6 | 3 / 3 of 6 | 0 / 0 of 3 | 0 / 0 of 2 | 0 / 1 of 2 | 0 / 0 of 8 | 1 / 1 of 2 | 1 / 1 of 4 | 0 / 0 of 2 | 4 / 5 of 8 |
| Confusion reader (Sonnet) | 1 / 1 of 2 | 0 / 0 of 1 | 0 / 0 of 6 | 0 / 0 of 6 | 0 / 0 of 3 | 0 / 0 of 2 | 0 / 0 of 2 | 0 / 0 of 8 | 0 / 0 of 2 | 1 / 1 of 4 | 0 / 0 of 2 | 4 / 5 of 8 |
| Taste judge, Opus | 0 / 0 of 2 | 0 / 0 of 1 | 0 / 0 of 6 | 2 / 2 of 6 | 0 / 0 of 3 | 0 / 0 of 2 | 1 / 1 of 2 | 0 / 0 of 8 | 0 / 0 of 2 | 2 / 2 of 4 | 1 / 1 of 2 | 3 / 3 of 8 |
| Taste judge, Sonnet | 0 / 0 of 2 | 0 / 0 of 1 | 0 / 0 of 6 | 3 / 3 of 6 | 1 / 2 of 3 | 0 / 0 of 2 | 0 / 1 of 2 | 0 / 0 of 8 | 0 / 0 of 2 | 1 / 1 of 4 | 1 / 0 of 2 | 3 / 2 of 8 |
| Both judges | 0 / 0 of 2 | 0 / 0 of 1 | 0 / 0 of 6 | 3 / 3 of 6 | 1 / 2 of 3 | 0 / 0 of 2 | 1 / 1 of 2 | 0 / 0 of 8 | 0 / 0 of 2 | 2 / 2 of 4 | 1 / 1 of 2 | 4 / 3 of 8 |
| Kept checks (continuity, diagnosis, lint, on-model, build) | 0 / 0 of 2 | 0 / 0 of 1 | 1 / 0 of 6 | 2 / 2 of 6 | 0 / 0 of 3 | 0 / 0 of 2 | 0 / 1 of 2 | 1 / 1 of 8 | 0 / 0 of 2 | 1 / 0 of 4 | 0 / 1 of 2 | 1 / 2 of 8 |
| Kept + new readers + confusion | 2 / 2 of 2 | 1 / 1 of 1 | 1 / 0 of 6 | 5 / 5 of 6 | 0 / 0 of 3 | 0 / 0 of 2 | 1 / 1 of 2 | 1 / 1 of 8 | 1 / 1 of 2 | 2 / 2 of 4 | 0 / 1 of 2 | 5 / 5 of 8 |
| Kept + new readers + confusion + judge (Opus) | 2 / 2 of 2 | 1 / 1 of 1 | 1 / 0 of 6 | 5 / 5 of 6 | 0 / 0 of 3 | 0 / 0 of 2 | 1 / 1 of 2 | 1 / 1 of 8 | 1 / 1 of 2 | 2 / 3 of 4 | 1 / 1 of 2 | 5 / 5 of 8 |
| Kept + new readers + confusion + judge (Sonnet) | 2 / 2 of 2 | 1 / 1 of 1 | 1 / 0 of 6 | 5 / 5 of 6 | 1 / 2 of 3 | 0 / 0 of 2 | 1 / 1 of 2 | 1 / 1 of 8 | 1 / 1 of 2 | 2 / 2 of 4 | 1 / 1 of 2 | 5 / 5 of 8 |
| **Proposed set [P]:** kept + fan1 + wide + judge (Sonnet) | 2 / 2 of 2 | 1 / 1 of 1 | 1 / 0 of 6 | 5 / 5 of 6 | 1 / 2 of 3 | 0 / 0 of 2 | 1 / 1 of 2 | 1 / 1 of 8 | 1 / 1 of 2 | 2 / 2 of 4 | 1 / 1 of 2 | 5 / 5 of 8 |
| Triage punch list, Sonnet | 1 / 1 of 2 | 0 / 0 of 1 | 0 / 0 of 6 | 4 / 4 of 6 | 0 / 1 of 3 | 0 / 0 of 2 | 0 / 1 of 2 | 0 / 0 of 8 | 0 / 0 of 2 | 2 / 1 of 4 | 0 / 0 of 2 | 4 / 3 of 8 |
| Triage, Sonnet: punch + other list | 1 / 1 of 2 | 0 / 0 of 1 | 0 / 0 of 6 | 4 / 4 of 6 | 0 / 1 of 3 | 0 / 0 of 2 | 0 / 1 of 2 | 1 / 1 of 8 | 0 / 0 of 2 | 2 / 1 of 4 | 0 / 0 of 2 | 4 / 3 of 8 |

## Item by item

Which checks caught each item (h = hit, p = partial; run 1 | run 2).

| Item | Build | Kind | Run 1 | Run 2 |
|---|---|---|---|---|
| A02 An interlude's POV character uses face windows, not a sprite | b0 | staging | build p, lint p | — |
| A03 Ōno-sensei should be shown on screen (he speaks with no spri | b0 | staging | fan1 p | — |
| A04 Natsuki's arrival should stay on the front-of-class CG throu | b0 | staging | build p, continuity p, onmodel p, triage_sonnet_other p | build p, reader3 p, triage_sonnet_other p |
| A05 Natsuki isn't tall any more, so cut the 'taller than the vic | b0 | continuity | confusion p, diagnosis p, fan1 p, fan2 h, reader1 p, reader2 p, reader3 h, wide h | fan1 h, fan2 p, reader1 h, reader2 p, reader3 p, triage_sonnet_other p, wide p |
| A06 The cut is on the inside of the wrist, matching the CG | b0 | staging | triage_sonnet_other p, wide p | triage_sonnet_other p |
| A07 (joke) Rephrase 'Which I'm also fast at' | b0 | tone | confusion p, diagnosis p, fan2 p, judge_opus h, judge_sonnet h | confusion p, diagnosis h, judge_opus h |
| A10 Doesn't know what some of the Japanese foods are; wants a li | b1 | term | confusion h, fan1 h, fan2 p, judge_opus h, judge_sonnet h, reader2 h, reader3 p, wide h | confusion h, judge_opus h, judge_sonnet h, reader3 p, triage_sonnet h |
| A11 Cut 'The moment closed up, and it was fine.' and 'It was fin | b1 | explains | diagnosis p, judge_opus h, judge_sonnet h, triage_sonnet h, wide h | confusion p, diagnosis h, judge_opus h, judge_sonnet h, triage_sonnet h |
| A12 Too much is made of the height difference; change some lines | b1 | overplayed | fan1 h, judge_opus h, reader1 p, reader2 p, reader3 p, wide p | diagnosis h, fan1 p, judge_opus h, judge_sonnet h, reader1 p, reader2 p, reader3 p, triage_sonnet h, triage_sonnet_other p, wide h |
| A19 (joke) The line about the jacket being ironed like someone meant it | b1 | flat | — | diagnosis p, judge_sonnet h, triage_sonnet h, wide p |
| A20 Classroom murmuring about how pretty she is when she's intro | b1 | story | — | — |
| A21 (joke) The class-assignment banter doesn't really land | b1 | flat | confusion p, diagnosis p, fan2 p, judge_sonnet p, reader2 p, reader3 p, triage_sonnet p, wide p | confusion p, diagnosis p, fan1 p, fan2 p, judge_sonnet p, triage_sonnet p, wide p |
| A23 The smirk and deadpan are used too much; non-tense talk read | b1 | staging | lint h, triage_sonnet_other h | lint h, triage_sonnet_other h |
| A24 The container line at the end of the restaurant part is conf | b2 | unclear | build p, confusion h, continuity p, diagnosis p, fan1 h, fan2 h, judge_opus h, judge_sonnet h, triage_sonnet h, triage_sonnet_other p, wide h | build p, confusion h, continuity p, diagnosis h, fan1 h, fan2 h, judge_opus h, judge_sonnet h, triage_sonnet h, wide h |
| A25 Needs glosses (suburi, bogu) | b2 | term | diagnosis h, judge_opus h, triage_sonnet h | wide h |
| A26 'she' read as Rika | b2 | unclear | build h, confusion h, continuity h, diagnosis h, fan1 h, judge_opus h, judge_sonnet h, reader1 h, reader2 h, reader3 h, triage_sonnet h, wide h | build h, confusion h, continuity h, diagnosis h, fan1 h, judge_opus h, judge_sonnet h, reader1 h, reader2 h, reader3 h, triage_sonnet h, wide h |
| A28 Glosses on every use of a Japanese term, not just the first | b2 | term | diagnosis p, judge_opus p, reader1 p, reader2 p, reader3 p, triage_sonnet p, wide p | fan1 p, fan2 p, judge_opus h, reader1 p, reader2 p, reader3 p, wide p |
| A29 Don't show the full page before panel by panel | b2 | engine | triage_sonnet_other p | build p, triage_sonnet_other p |
| A30 'The floor belongs to whoever stays after practice' is confu | b2 | unclear | — | — |
| A31 Switch the music after practice (the practice cue is battle  | b2 | staging | — | — |
| A32 The catch animation doesn't show her falling and being caugh | b2 | staging | build p, fan1 p, triage_sonnet_other p, wide p | build p, fan1 p, fan2 p, onmodel p, triage_sonnet_other p, wide p |
| A33 His face flashed embarrassed, then normal (first time only) | b2 | engine | — | — |
| A34 (joke) 'Mostly vending machines' doesn't work | b2 | flat | judge_sonnet h | judge_sonnet h |
| A35 The same face flash (Kōhei's face before Natsuki's) | b2 | engine | — | diagnosis p, triage_sonnet_other p |
| A36 Texts need a 'tap to continue' note | b2 | engine | build p, triage_sonnet_other p | build p, triage_sonnet_other p |
| A37 Cryptic | b2 | unclear | confusion h, fan1 h, fan2 h, judge_opus h, reader1 p, reader3 p, triage_sonnet h, wide h | confusion h, fan1 h, fan2 h, judge_opus h, judge_sonnet p, triage_sonnet h, wide h |
| A38 A little Nanoha in Ch2 | b2 | story | continuity p, diagnosis p, fan1 h, fan2 h, reader3 h, wide h | continuity p, diagnosis p, fan1 h, fan2 h, reader1 h, reader2 h, reader3 h, wide h |
| A40 Texts: the girls use more emoji and stickers, each in her ow | b2 | look-voice | triage_sonnet_other p | diagnosis p, fan2 p, triage_sonnet_other p |
| A42 Full name on a character's first line in each chapter | b2 | unclear | confusion p, reader1 h, reader3 h, triage_sonnet p, wide h | confusion h, reader1 p, reader2 h, reader3 h, wide h |
| A45 Too many things untranslated in the kendo scenes | b2 | term | confusion p, diagnosis p, fan1 p, fan2 p, judge_opus p, reader1 p, reader2 p, reader3 p, triage_sonnet h, wide p | fan1 p, fan2 p, judge_opus p, reader1 p, reader2 p, reader3 p, wide p |
| A48 Is c2_0278 too on the nose? (c2_0279 cut) | b2 | explains | fan1 h, fan2 h, judge_sonnet h, reader1 h, triage_sonnet h, wide h | confusion p, fan1 h, fan2 h, judge_sonnet h, triage_sonnet h, wide h |
| A49 The interlude re-explains what the chat just showed ('The fa | b2 | explains | fan1 h, fan2 h, judge_sonnet p, reader1 h, triage_sonnet h, wide h | confusion p, fan1 h, fan2 h, judge_sonnet p, triage_sonnet h, wide h |
| A51 'Six schools' is the third use of the number | b2 | overplayed | — | fan2 p, judge_sonnet p |
| A52 Chie's backstory parked inside the held beat, so the dodge r | b2 | explains | continuity p, fan2 p, triage_sonnet_other p, wide p | continuity p, fan1 p |
| A53 Phone layout: the box takes a third of the screen; notch ove | b2 | engine | build p, triage_sonnet_other p | build p, triage_sonnet_other p |
| A54 Akane's empty-container photo reads as Kōhei controlling her | b3 | unclear | confusion p, diagnosis p, fan1 p, fan2 p, judge_opus p, judge_sonnet p, triage_sonnet p, wide p | confusion p, fan1 p, fan2 p, judge_opus p, judge_sonnet p, triage_sonnet p, wide p |
| A55 The tree scene: cut Natsuki's camera beat (too much) | b3 | explains | continuity p, diagnosis h, fan1 p, triage_sonnet_other p, wide p | diagnosis h, wide p |
| A56 'It lands somewhere I wasn't guarding.' is too on the nose | b3 | explains | diagnosis h, fan1 h, fan2 h, judge_opus h, judge_sonnet h, triage_sonnet h, wide p | confusion p, fan1 h, fan2 h, judge_opus h, judge_sonnet h, triage_sonnet h, wide h |
| A57 The text box covers part of Nanoha's face | b3 | engine | build h, fan1 p, triage_sonnet_other p, wide p | fan1 p, triage_sonnet_other p |
| A58 (joke) 'Trash bags.' leans on a Ch1–2 running bit he didn't remembe | b3 | callback | fan1 h, wide h | confusion p, fan1 h, wide h |
| A59 The bridge callback needs Ch2 fresh in mind | b3 | callback | confusion h, fan1 h, fan2 h, triage_sonnet h, wide h | confusion h, fan1 h, fan2 h, triage_sonnet h, wide h |
| A61 'I laugh before I can decide not to.' is too edgy | b3 | tone | reader1 p, reader2 p | — |
| A62 'lifts the camera before I can get a hand up' is unclear | b3 | unclear | build p | — |
| A64 The rain dodge reads oddly ('it' reads as the rain) | b3 | unclear | confusion h, diagnosis p, fan1 h, fan2 p, judge_sonnet h, reader1 p, triage_sonnet h, wide p | confusion h, diagnosis p, fan1 h, fan2 p, reader1 p, wide h |
| A65 Three cream cardigans (Akane's too much like Nanoha's) | b3 | look-voice | fan1 p, reader2 p, wide p | — |
| A66 Grandpa at the head of the table | b3 | staging | fan1 p, fan2 p, judge_opus p, triage_sonnet_other p, wide p | fan1 p, judge_opus p, judge_sonnet p, triage_sonnet p, triage_sonnet_other p, wide p |

## Liked items flagged as problems (by check, run 1 | run 2)

- L01: none | continuity, diagnosis, reader3, triage_sonnet
- L02: reader1, wide | fan1
