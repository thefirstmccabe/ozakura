# The clean-up pass that closes Pass 1: decision sheet

Written by the scene-list thread on Nov 29 for the thread that runs the pass. It holds the **final state** of everything the author and the scene-list thread settled on Nov 28–29, after the reader test. The running record, in the order it was argued and with several calls later reversed, is `review-notes-nov25.md` from "After the readers" to the end. Where the two differ, this sheet is the later word; if something here looks wrong, check the notes and ask him.

**The reasons are in `why-nov29.md`**, with what was weighed and turned down, so that settled things aren't argued again. When you edit canon, carry each change's one-line reason in place and point `story/canon-revisions.md` there.

**Nothing on this sheet is applied.** `story/scene-list.md` is still the third revision (Natsuki knows from September and is shown from outside until Ch37). Canon matches it. `trial-kyoto/scene-list.md` was a trial of an arrangement that has since changed (it has the girls' pact); its Kyoto night (25.6–25.8, 25.10) is still good, 25.9 and what hangs on it are not.

**Marks.** **Decided**: the author said so. **Lean**: he is leaning and hasn't closed it. **[P]**: Story's proposal; he accepted the direction or didn't object, but the detail is provisional and belongs in the review page's "needs you" filter. **Open**: not settled.

## The job
1. **Audit first.** He asked for it (Nov 29): "it makes sense to audit the full story to see if there's any [conforming] changes we need to make early, even beyond what we've already talked about. E.g., the biggest decision is the Kyoto stuff." Walk every chapter of `story/scene-list.md` against this sheet. List the changes each chapter needs, the early chapters included, and anything this sheet doesn't settle. **Show him the list before applying anything** (his standing rule: propose and discuss first).
2. **On his go, apply:** the scene list (IDs never renumber: additions get a letter or the next free number at a chapter's end, cuts leave gaps); canon in place with dated notes, plus a block in `canon-revisions.md`; a pending block in the chapter map; pending bullets in `production/pilot-v2/scene-outline.md` for anything that touches Ch1–4 (check the log's holds first); the review notes; rebuilt tables and a new review page with the "needs you" filter; the log; commit, push, mirror to the Project.
3. **Then Pass 2** (each Part in full, with outline readers). Carry the checks in section F.

Mechanics: `build_page.py <list.md> <out.html> --key <key> --tables`; `trial-kyoto/make_trial.py` is a worked example of scripted edits (split the text at `<!-- tables:start -->` before whole-file replacements). `project_write` is refused unless the conversation holds a `project_read` or an earlier write of that doc, the docs come back inline and are large, so mirror one doc at a time.

## A. Who knows what, and when
1. **Natsuki learns who she was in Kyoto. Decided** (Nov 28, "locked"). It comes all at once in a dream, and the reader learns it with her. Staging, **Decided**: both girls go to sleep; the old life in brush and ink through a woman's own eyes, so it could be either girl; then the wedding morning in color in the mirror, copper hair. Her memories run past the wedding through the ordinary marriage year and stop before the last winter (**Decided**; exactly where is Story's, [P]). She decides that night not to use it.
2. **Her head stays open, and when we are in it the reader knows what she knows. Decided.** POV rule 3 (outside only from 18.6 to Ch37) goes. Before Kyoto she suspects a connection at most ("she suspects but doesn't know," Nov 28).
3. **Nanoha is not told in Kyoto, and there is no pact between the girls. Decided** (Nov 29: "Natsuki can keep it from him but the girls conspiracy I don't think works"). Nanoha sees Natsuki wake shaken and upset, asks, and doesn't press; she knows it is major and is almost certain it is about Kōhei. **Decided.**
4. **Natsuki asks him as herself in Kyoto. Lean** ("I still kinda like Natsuki asking him"; his staging of the roof assumes it). He answers after the festival.
5. **Nanoha's brave moment is the long steps in Kyoto** (26.2), telling him what September did to her. **Decided** ("She already had her big brave moment in Kyoto … We shouldn't force her to do more").
6. **The festival. Decided:** no speech at all (27.2 and 27.4 go, and Rika's stage-fright story in 12.5 goes with them). The night before, in Kōhei's head, he decides, and the reader is not told who. On the roof, from Natsuki's side, she sees him come up and is elated, then sees his face and knows. **[P], and needed:** he then asks Nanoha and says why aloud; without the why, "the decision is off-screen" comes back. With no speech the festival is Natsuki's day (her photographs are the class exhibit).
7. **Natsuki's own pursuit after she loses: the town's history and old records. Decided.** It grows from why she photographs places. Classical Japanese is her best subject (the school subject is Classics, koten; plant it early). The records are transcribed in a form she can read, she checks originals where she doubts a transcription, and **no adult helps. Decided.** She finds the old winter (people lost on paths they knew), a rōnin who died young under the tree near the stone, and the tree in bloom. Two earlier decisions limit it: her life after his death stays out of the story, and nothing explains the old stone (both Nov 27).
8. **Kōhei between Kyoto and the telling. Decided:** his dreams come more often and a few extra clues are planted, "so that it makes sense when he knows it's her as soon as she says it"; the pictures no longer hide who she is from the reader. **[P]:** about three small waking matches (the knot she ties, "You're late," her hands); he half-suspects and says nothing because he has just started going out with Nanoha; her face straight on is held back from him until the bloom (the hood at the wedding).
9. **Early December, before the hill road, Natsuki tells Kōhei and Nanoha together. Decided** (together; before the road). He recognizes it fast: "He's been noticing the same clues. He's been having the dreams." **Staging [P]:** she goes to Nanoha only to ask for the meeting; she shows them the record and means to give the history; he is the one who says the rest ("It's you"), and she doesn't lie. "I've known since Kyoto. I didn't want it to be why." "I thought it was you" moves here.
10. **The hill road, about Dec 10. Decided:** the wolf comes for Takatsuki and his shinai shatters. Kōhei and Nanoha come on Kazuo's motorcycle, and he has brought the real sword, the long one (he has both). It sees him and knows him; his hand goes to his throat. He faces it with the blade drawn and it backs away. The image: the two in silhouette, facing each other, by the headlight. They call Natsuki on the way; she arrives after it is gone, frantic. Light is used lightly here. **[P]:** a healed split across its skull; he takes the sword because of what she told them; the attack as a manga sequence ending on a full-screen CG; nobody explains either mark. 31.3 ("it never comes") and 38.1 change.
11. **Christmas: the kiss is stopped. Decided** (Nov 29, reversing his Nov 28 call). The bride in the hood is at his shoulder, and now all three know who she is.
12. **The bloom is the second reveal. Decided:** the love from his side, the wolf, his death, the promise. He dies in her arms **near** the boulder, under the tree, not on it (his correction; 34.3 says "on this spot").
13. **After the bloom it is grief, not a reopened choice. Decided** ("If we reopen it completely … the original choice feels like cheating"). The three days before he goes to her window stay ("a little doubt is okay"). **The kiss Christmas stopped is given on Valentine's. Decided.** **[P]:** at the boulder he says his part instead of only receiving her grace (September was his own, and he is with Nanoha); what he has to tell Nanoha is that he remembers loving her; she offers him the out and he doesn't take it.
14. **Ch37 is redone. Decided** ("getting redone anyway"). What it becomes is **Open**; the pact it explained is gone.
15. **More of Natsuki's side after the boulder. Decided,** left to the rewrite.

## B. The proverb and the vow
- **Ishida recites the two-lives proverb at the shrine wedding in Kyoto (25.5), and the dying vow stays plain** ("I'll wait. Don't be late. I promise," and his promise back). **Decided** (Nov 29; revises his Nov 28 "Yes" on the vow's form). The proverb is the pressure toward Natsuki; the characters answer it in January (she asked to be found, and he found her).
- "The promise is void" in 44.5 is Natsuki's promise to Nanoha (41.2), not the old one. Name it. Story's.

## C. The adults and the wolf
**Decided in direction** ("This is good, and I think it's the best we can do with a part of the story that's going to be awkward no matter what"); the detail is [P]:
1. The adults act in their own lane first and it fails: patrols, search parties, the local hunters out for a "big dog."
2. Genji is the adult who knows. He believes, is too old to go, and puts the lamp in Nanoha's hands.
3. Kōhei asks Kazuo and tells him all of it, the last rung of his asking.
4. Kazuo's disbelief is why he lets them go. **The author's idea:** set him up early as irreligious, a facts-and-material man who has no time for his father's shrine superstition.
5. The road takes only whom it is hunting and whom the lamp leads (the author's "the tree chooses"). At the bend the four are gone and Kazuo is on an ordinary road.
6. His help changes the ending: this time someone is waiting where the road lets out.
7. The stray-dog story becomes Kazuo's to tell.
- **No wolf rules. Decided:** "It just is. They don't know that it stays dead this time either. They know they did what they could and have defeated it for a while at least."

## D. What it costs them
- **Takatsuki.** The price is unchanged. One short scene sits with it, with Akane (Story's pick; he delegated it), and **their confession lands there, from her side, without a speech. Decided** ("sure").
- **Nanoha's gift is latent, and she is afraid to draw on it. Decided.** "She can feel the connection, but she's afraid to draw on it much. Because she doesn't know what it will do or how to use it. At the fight, she takes the risk." Not a girl who is psychic all along, and "finding what is lost" was not taken up. **The sign in the fight, Decided:** the cold, and a lock of her hair going white while she holds the lamp alone, which stays. No color draining. Her eyes are left alone. One beat in her head: at first it is warm and easy, which is the danger, and then the cold. **The exposition goes in the talk with Natsuki the night before (41.1–41.2). Decided.** **[P]:** the tell all year is that she won't touch the tree, December is her first small use, and in April she touches the trunk and it is only bark; a family precedent in 41.1 (of the Tachibana women who took the lamp out, one came back with white hair and one didn't come back); a recovery of weeks with him nursing her.
- **Her friend. Decided:** a light on her sill that never answers until the bloom; from the bloom, a face and a voice, seen and heard by Nanoha alone. **[P]:** the others see the light at most; nobody calls her "the fairy"; 36.2 becomes Nanoha relaying.
- **He never learns Nanoha knew it could kill her; that stays between the girls. Decided** (Nov 28).
- **His mother's recovery is slowed. Decided;** Story's to do.
- **Natsuki's parents don't say yes at once.** [P], shown to him and not yet answered: the stray-dog story is the obstacle; her mother sees the hospital room full first; she asks twice and the second time says the real reason; her father takes the posting alone. His correction: she has had friends, but "never had close enough friends that they will fill a hospital room."

## E. Clues, dread and setup
- **The 50-50 rule and one clue per girl are dropped. Decided.** Keep the supernatural moments; cut only the answering clue, the one that is there because the other girl just had one. Strong suspicion of Natsuki before Kyoto is fine. **The test, Decided:** whether readers feel dealt to, checked in Pass 2. Canon §6's reader targets and tripwires change with this.
- **Dread before Kyoto, [P]** ("What you're saying works"): town customs that turn out to be one custom (nobody on the hill road after dark, the curve mirrors, a porch light "for whoever's late," Genji's lamp at dusk); one near-miss a season before October's hiker; Chapter 0's curve mirror in the daytime backgrounds all year; Nanoha's light turning toward the hills once in summer.
- **The boulder is used earlier. Decided** (agreed): they sit on it at the first visit in spring; it is in the old-life glimpses; Natsuki is on it at dawn (21.1); her research names the place.
- **The Kyoto trip is announced a few chapters ahead. Decided** (agreed).

## F. Deferred, open, and for Pass 2
- **Summer (Ch10–15):** not cut now. "I'm not willing to surrender to the readers on Summer yet." Decide after Pass 2. What the readers said in detail is in `why-nov29.md` §12: their complaint is sameness (the same rivalry joke, doubled gags, repeated beats) more than length, which the dropped pairing rule should ease.
- **Yuzu: one chapter,** ending with her making clear she is not going to be the fourth point of their triangle. **Decided.**
- **From his reaction to the summer detail (Nov 29). Decided:** the paired trope scenes stay ("these are like standard tropey scenes"); **the cat dream stays** ("That's like the best bit in the whole thing"); **one of the two fevers changes** (his in Ch6, Natsuki's in Ch9; "kind of wonky"; which one is Story's, [P]). For Pass 2, Story's check: whether anything moves between the three of them from the pact to Obon.
- **Open by his choice:** what he writes on the form (44.6); the preparing sequence (42.1); the recall's length.
- **Left from his check of the trial:** how much of the autumn is in Natsuki's head.
- **Not discussed; Story's judgment in Pass 2:** the dating stretch and the marriage year are thin; Ch38 reads as a checklist; the Kyoto sightseeing could be shorter; five readers wanted a glimpse of who Natsuki loved afterward.
- **Pass 2 checks:** do readers feel dealt to; does the festival read as his choice; does the hill road pay off Chapter 0; is Nanoha's cost felt; do the adults read as helped-by, not shut out.

## G. Canon this reverses or changes (edit in place, and record in canon-revisions)
- Natsuki knows before Kōhei from the days after the wound care (Oct 18) → from Kyoto.
- POV rule 3 (Nov 27).
- Her memories only up to the wedding (Nov 27) → through the marriage year.
- "Nothing confirms the dream woman before the bloom" → before Kyoto for the reader, early December for Kōhei and Nanoha.
- §6 reader targets (about 50-50) and the clue rules.
- The vow in the form of the two-lives saying (Nov 28) → the proverb at Kyoto, the vow plain.
- The festival speech and its setup.
- The December road as written (it only stares); "the legend stays a legend and this wolf doesn't follow it" (Nov 25) stands.
- The adults know nothing (38.4); the stray-dog story as the children's.
- Her friend seen by all five (36.2).
- Where he dies (near the boulder).
- The Nov 28 proposals that were built into the trial and are now out: Nanoha knowing from Kyoto, the second pact, Christmas as the first kiss, the 35.3 callback.
