# Audit of the Nov 29 scoring run (strict counts)

## Verdict

The direction holds but every headline number is 1 to 2 items per run too high. I checked all 143 "hit" verdicts from the eight candidate checks and downgraded 7 to partial. The arithmetic itself is right: I rebuilt the summary and by-build tables from the match files and got exactly what results.md shows. The excess is in the verdicts.

| Row | results.md (strict) | After audit | Range if the borderline hits below also go |
|---|---|---|---|
| New readers: fan1 + fan2 + wide | 17 / 15 (both 13) | **15 / 14 (both 13)** | 14 / 13 |
| Taste judge, Sonnet | 10 / 9 (both 7) | **9 / 9 (both 7)** | 9 / 8 |
| Taste judge, Opus | 9 / 10 (both 8) | **9 / 9 (both 8)** | 9 / 9 |
| Kept + new readers + confusion + judge (Sonnet) | 23 / 22 (both 20) | **21 / 21 (both 20)** | 20 / 19 |
| Triage punch list, Sonnet | 11 / 11 (both 8) | **11 / 11 (both 8)**, unchanged | 10 / 10 |

What this means:
- The full stack is still roughly double the baseline (21 / 21 against 12 / 10), and the new readers still about double the old ones (15 / 14 against 7 / 4).
- The two judges now **tie on strict** (9 / 9 each), so Sonnet's lead in run 1 is gone. Opus is slightly more consistent across runs (both 8 against 7). Sonnet keeps a small edge on failed jokes (2 / 2 against 1 / 1).
- Sonnet's one-item lead over Opus in the full stack (21 / 21 against 20 / 20) depends on A34 (solid) and A19 (borderline). If A19 is downgraded too, the two stacks tie at 20 / 19.

## Downgrades (hit to partial)

| Run | Build | Item | Check | Why |
|---|---|---|---|---|
| 1 | b1-ch1-oct18 | A21 (class banter doesn't land) | fan2 | The quote is "too long for what it was; 'The pool is green'… not sure it was a joke." The same report calls the bit "cute" and marks its closer ("That's what it says in the minutes.") **landed**. That is a length and logic complaint, narrower than "doesn't land." Run 2's matcher and run 1's own triage matcher scored this same reading partial. |
| 1 | b1-ch1-oct18 | A21 | judge_sonnet | "The meetings theory is funny, but the pool-green payoff… Too many lines for the payoff." Its own jokes entry says the "Opening riff… is great." It faults only the tail. It is the same finding as the run 1 triage item, which was scored partial, and run 2's judge_sonnet said the same and was scored partial. |
| 1 | b2-ch2-oct25 | A28 (gloss every use, not just the first) | wide | "'Ōzakura' gets no explanation, though every kendo word got a note." Ōzakura was never glossed anywhere (the Ch1 readers had to guess it too), so this is a missing first gloss, not a missing repeat gloss. Wide's actual complaint in this build is the opposite: too many glosses. |
| 2 | b0-ch1-oct17 | A05 (cut the "taller than the vice-principal" rumor) | fan2 | "The rumour said 'super tall', and the picture doesn't show it." This comes from its illustration check and only says the art doesn't show it. It never says the line is wrong for her or should go. Run 1's matcher scored the equivalent fan1 line ("the picture doesn't read as tall") partial, and run 2's triage matcher scored triage_sonnet_other's version partial. |
| 2 | b0-ch1-oct17 | A05 | wide | "…She's alone at the front with nothing for scale. I was waiting for that to pay off." It asks for scale in the art and a payoff, which is the opposite fix from the author's cut. |
| 2 | b2-ch2-oct25 | A45 (too many things untranslated in the kendo scenes) | wide | "'Bogu after the break' comes long before anyone says what bogu is." That is one late gloss, and the same quote is already the A25 hit. Wide's stance in this build is the reverse of A45 ("Gripe: too many translator's notes"). Run 1's matcher scored single-term findings on A45 partial ("never the scenes' overall load"). |
| 2 | b2-ch2-oct25 | A45 | judge_opus | "'Men' is also an English word… [fix: 'helmet']" is one misread term and doesn't name the overall load. Run 1 scored wide's identical observation ("read 'men' as guys… even after the note") partial. Its **A28 hit stands**: a later use of a term that was glossed earlier is exactly A28's mechanism. |

### Borderline hits I kept (listed so you can make the call)

- **A19, run 2, judge_sonnet and triage_sonnet.** The judge's kind is "no-job" ("A clever observed detail with no job… no payoff"), which is not the same as "doesn't land." It earns the hit only through the fix clause (both say cut), and the ground truth doesn't record the author's fix. Downgrading would cost the Sonnet judge 1 in run 2, triage 1 in run 2, and the Sonnet stack 1 in run 2.
- **A45, run 1, triage_sonnet.** It names two terms (bogu, debana) plus "He wants more gloss on Japanese terms." That general claim is the triage's model of the author, not something a reader said. Downgrading would cost triage 1 in run 1.
- **A05, run 1 wide ("leaves Rika's rumor hanging") and run 2 fan1 ("is she meant to be tall? Can't tell").** The ground truth itself calls A05 "a weak catch at best." Downgrading run 2's fan1 would cost the new readers 1 and the Sonnet stack 1, both in run 2.
- **A12, run 1, fan1.** On c1_0075 it says "told me something I already knew," which is a complaint that the line explains, not that the height joke is overused. It still counts because its fix (cut c1_0075) is one of the author's changes. Downgrading would cost the new readers 1 and the Sonnet stack 1, both in run 1.
- **A49, run 2, wide.** It calls the texts and the paragraph heavy-handed together. No count changes, because fan1 and fan2 still hit A49.

## Numbers in results.md that change

Lenient, findings and matched share don't change, because a partial still counts as lenient.

**Summary table**
- New readers: fan1 + fan2 + wide: Strict 17 / 15 (both 13) → 15 / 14 (both 13). Text, strict: the same change. Failed jokes 2 / 1 (both 1) → 1 / 1 (both 1).
- Taste judge, Sonnet: Strict 10 / 9 (both 7) → 9 / 9 (both 7). Text: the same change. Failed jokes 3 / 2 (both 1) → 2 / 2 (both 1).
- Taste judge, Opus: Strict 9 / 10 (both 8) → 9 / 9 (both 8). Text: the same change.
- Kept + new readers + confusion + judge (Sonnet): Strict 23 / 22 (both 20) → 21 / 21 (both 20). Text 21 / 21 (both 19) → 19 / 20 (both 19). Failed jokes 4 / 4 (both 3) → 3 / 4 (both 3).
- Triage punch list, Sonnet: no change.
- Rows I wasn't asked to recompute that also move:
  - New readers + confusion: 17 / 16 (14) → 15 / 15 (14)
  - fan2: 9 / 8 (8) → 8 / 7 (7)
  - wide: 13 / 15 (10) → 12 / 13 (9)
  - Both judges: 13 / 13 (10) → 12 / 12 (10)
  - Kept + new + confusion: 21 / 20 (18) → 19 / 19 (18)
  - Kept + … + judge (Opus): 22 / 21 (20) → 20 / 20 (19)

**By build** (the five requested rows)
- New readers: b1 4 / 1 → 3 / 1; b2 8 / 9 → 7 / 8.
- Judge Sonnet: b1 3 / 4 → 2 / 4.
- Judge Opus: b2 4 / 5 → 4 / 4.
- Kept + … + judge (Sonnet): b1 5 / 5 → 4 / 5; b2 10 / 10 → 9 / 9.

**By kind** (the five requested rows)
- New readers: flat 1 / 0 → 0 / 0; term 2 / 2 → 1 / 1.
- Judge Sonnet: flat 2 / 2 → 1 / 2.
- Judge Opus: term 2 / 3 → 2 / 2.
- Kept + … + judge (Sonnet): flat 2 / 2 → 1 / 2; term 3 / 3 → 2 / 2.

**Item by item**
- A05, run 2: fan2 h → p, wide h → p.
- A21, run 1: fan2 h → p, judge_sonnet h → p. A21 now has no strict catch in either run.
- A28, run 1: wide h → p.
- A45, run 2: judge_opus h → p, wide h → p.

## Other notes on how the table was built

1. **The matchers drift between runs.** Each run had its own matcher session, and the two disagree on near-identical quotes (A21, A45 and A05 above all go hit in one run and partial in the other). So the run-to-run gaps and the "(both N)" figures mix variance in the checks with variance in the matcher. The kept-check hits come from two more sessions (Nov 22). Fix: have one matcher session score both runs of a build, or adopt the rule "same quote, same verdict."
2. **Some findings get credit twice.** Three findings were each counted as a hit on two items:
   - run 1's triage item #17 → A25 and A45
   - run 2's wide bogu line → A25 and A45
   - run 2's judge_opus 'men' → A28 and A45

   Only the first survives this pass. Separately, A48 (c2_0278–0279) and A49 (c2_0277–0279) are the same passage and nearly the same problem. Almost every check that hits one hits the other with the same quote, so that passage is worth 2 points in every row (2 of the new readers' 15 / 14). Merge them or score them as one.
3. **The judges and triage were given the author's notes as precedents.** Their rests_on fields cite author items (A07, A11, A12, A19, A21, A24, A26, A30, A34, A37, A48–A52, A54–A56, A61, A62, A64) and principles P1–P7. No output cites an item from its own build, so it works as leave-one-build-out. Three problems remain:
   - The Ch1 and Ch2 judges are scored with Ch3's Nov 21 notes as precedent, which production wouldn't have had.
   - The readers get no precedents, so the judge and reader rows aren't a like-for-like comparison.
   - The principle examples are tied to specific builds. P2's example is the c3_0310 sleeve (a Ch3 line). All four b3 judges flag c3_0310/0311 as their first or second finding and cite P2 there. P5's examples are c3_0336 and c3_0343–c3_0345, which are A58's and A59's lines. No b3 judge cites P5 or hits A58 or A59, and no scored item sits at the sleeve, so no count moves. Still, check whether principle examples are filtered per build the way item IDs seem to be. I didn't open the prompt files; they weren't on this audit's list.
4. **Matched-share percentages are rounded down, not to the nearest point.** Examples: new readers run 2 is 66 / 372 = 17.7%, shown as 17%; judge Sonnet run 2 is 13 / 60 = 21.7%, shown as 21%; kept run 2 is 9.6%, shown as 9%. That puts them up to a point low.
5. **The failed-jokes set (A07, A19, A21, A34, A58) isn't in ground-truth-nov22.json.** The column can only be reproduced from the "(joke)" marks in results.md's own item table.
6. **The triage rows aren't independent of the other checks.** Each punch item lists which checks raised it (all of the new checks plus diagnosis, continuity and build), so triage aggregates the others. One punch item also merges several findings, so its Findings and Matched share figures can't be compared with the single-check rows.
