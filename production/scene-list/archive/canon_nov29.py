#!/usr/bin/env python3
"""One-off: the Nov 29 clean-up pass applied to story/canon.md, in place.

Kept for the record, like revise_nov29.py. Every edit is anchored on a string
that must occur in exactly one line; the script stops if an anchor is missing
or ambiguous, so it can't half-apply. Old text is kept and marked superseded.

Run once:  python3 production/scene-list/archive/canon_nov29.py story/canon.md
"""
import sys

path = sys.argv[1]
lines = open(path, encoding="utf-8").read().split("\n")


def find(anchor):
    hits = [i for i, l in enumerate(lines) if anchor in l]
    if len(hits) != 1:
        sys.exit(f"anchor found {len(hits)} times: {anchor!r}")
    return hits[0]


def append(anchor, text):
    i = find(anchor)
    lines[i] = lines[i].rstrip() + " " + text


def replace(old, new):
    i = find(old)
    if lines[i].count(old) != 1:
        sys.exit(f"substring not unique in its line: {old!r}")
    lines[i] = lines[i].replace(old, new)


def cell(anchor, text):
    """Append inside the last cell of a table row."""
    i = find(anchor)
    row = lines[i].rstrip()
    if not row.endswith("|"):
        sys.exit(f"not a table row: {anchor!r}")
    lines[i] = row[:-1].rstrip() + " " + text + " |"


def after(anchor, new_lines):
    i = find(anchor)
    lines[i + 1:i + 1] = new_lines


def before(anchor, new_lines):
    i = find(anchor)
    lines[i:i] = new_lines


# ---------------------------------------------------------------- header
replace("Last updated 2026-11-28 (", "Last updated 2026-11-29 (")
replace("then his third, Nov 28; revision record",
        "then his third, Nov 28, then the clean-up pass after the reader test, Nov 29; revision record")
append("Last updated 2026-11-29 (",
       "**Lines dated Nov 29** come from the clean-up pass that closes the scene list's Pass 1. Each carries its reason in a line; the full reasons, with what was weighed and turned down, are in `production/scene-list/why-nov29.md` (cited below as \"why §N\"), and the final state of every call is `production/scene-list/cleanup-brief.md`.")

# ---------------------------------------------------------------- §1 Chapter 0
replace("Chapter 0, cutting to black on the flashlights;",
        "Chapter 0, cutting to black as the wolf starts toward Takatsuki (Nov 29; was: on the flashlights);")
append("a flash-forward to Ch31 (the loop).",
       "**Changed Nov 29 (author):** it no longer ends on voices and flashlights. It cuts as the wolf starts to come at Takatsuki, before the shinai breaks, with an engine far off, and Ch31 goes on past the cut to an attack (§6, The threat). The night is about Dec 10. *Why:* the cold open has to pay off as danger (why §7).")
append("this night is the first time anyone meets the wolf awake",
       "**Reversed Nov 29 (author):** it is an attack. It follows and stares, then comes straight at Takatsuki, and his shinai shatters; Kōhei faces it with the long sword drawn, and it backs away (§6, The threat). \"It's not dangerous enough. It's not scary enough.\" (why §7)")
append("**The other side of it (Decided Nov 25, author):**",
       "**Nov 29 (author):** all of this stands. They call Natsuki on the way, and he brings the long sword. In February he tells Kazuo everything except the motorcycle (\"he just says they took bikes and Kaz still finds out later\"), so the wedding gag stays as it is (§6, The threat).")
append("**Dread ramp by season (Decided Oct 18):**",
       "**Nov 29:** who the woman was is no longer withheld from the reader (Kyoto; §6, Memories); the trade still is, until the recall. The beast thread and the past-life clues now meet in early December, by design: Natsuki's research finds the old winter, and on the hill road the wolf knows him. **Dread before Kyoto [P] (the author: \"What you're saying works\"):** the town's customs turn out to be one custom (you don't stop on the hill road after dark, and you thank it at the top; the curve mirrors; a porch light \"for whoever's late\"; Genji's lamp at dusk); one near-miss a season before October's hiker; Chapter 0's curve mirror in the daytime backgrounds all year; Nanoha's light turned toward the hills once in summer.")

# ---------------------------------------------------------------- §2 presentation and POV
append("**Inserts are full color** (Decided Oct 10;",
       "**Nov 29 (author):** color also comes once before the recall, in Natsuki's Kyoto dream: the wedding morning turns to color in the mirror (copper hair, her face), which is how the reader learns who she was (§6, Memories).")
replace("never Natsuki between Ch19 and Ch37.",
        "~~never Natsuki between Ch19 and Ch37~~ (moot since Nov 29: her head stays open, POV rule 3).")
append("**The festival (Ch27) flips it (changed Nov 25, author;",
       "(Nov 29: this stays, at the moment he asks her; there is no stage.)")

i = find("3. **Natsuki from the days after the wound care until the girls' talk (Ch37):**")
old = lines[i].split("3. ", 1)[1]
lines[i] = ("  3. **Natsuki's head stays open all the way through, and when we are in it the reader knows what she knows (Decided Nov 29, author).** "
            "Before Kyoto that is nothing she can name (\"she suspects but doesn't know\"); from the Kyoto night it is who she was (§6, Memories). "
            "Her unsent message to Chie (18.6) stays in her head. *Why:* the old rule \"forces us outside of Natsuki's head for like 20 chapters. Well, maybe not 20, like 17\" (why §1). "
            "**Superseded, kept for the record (Nov 27–28):** " + old)
append("4. **Rare others, each named:**",
       "**Nov 29:** Kazuo also gets the bend on the morning of the fight (42.2a).")
append("9. **A private scene Kōhei isn't in (Nov 28, author):**",
       "**Nov 29:** 34.1a is in her head now (rule 3). The Kyoto night is shown from outside until the mirror (25.6–25.7), in nobody's head, so it could be either girl.")

# ---------------------------------------------------------------- §3 the boulder
append("A broad natural **boulder** appears in both eras",
       "**Nov 29 (author, agreed):** it is used earlier and more: they sit on it at the first visit in spring, it is in the old-life pictures from Ch1, Natsuki is on it at dawn (Ch21), and her research names the place. He dies near it, under the tree, not on it (§5). *Why:* it was named once, in January, in a text with no pictures (why §13).")

# ---------------------------------------------------------------- §4 calendar
cell("| Nov–Dec | Visible couple time, including Christmas.",
     "**Nov 29 (author):** in late October, in Kyoto, Natsuki dreams who she was, and the reader learns it with her. In November she starts on the town's old records. About Dec 7 she tells Kōhei and Nanoha, together, who she was. About Dec 10 the wolf comes for Takatsuki on the hill road, an attack and no longer a scare, and the next day Takatsuki and Akane are told who the two were. At Christmas the first kiss is stopped (§6).")
cell("| **New Year** | The out-of-season bloom.",
     "**Nov 29:** this is the second reveal: the love from his side, the wolf, his death, the promise. Who she was is already known to the three of them.")
cell("| **Early Jan** | Kōhei and Natsuki compare memories.",
     "**Nov 29 (author), which supersedes the two notes before it:** it is grief, not a reopened choice. He tells Nanoha what the bloom gave him, she offers him the way out, and he stays. Her friend tells Nanoha what she knows at once, at their reunion; Nanoha brings it to the five after the body is found. The girls' talk becomes Natsuki's chapter (Ch37).")
cell("| Mid-Jan → late Feb/early Mar | The deaths begin and escalate toward the battle.",
     "**Nov 29:** the five have known since about Dec 10. In February the kiss Christmas stopped is given on Valentine's; the adults' own search finds nothing; Genji is told and believes; Kōhei tells Kazuo, who doesn't believe it and drives them up anyway (§6).")
append("**Available set pieces:** school trip, summer festival,",
       "**Nov 29 (author):** the trip's center is now the night Natsuki remembers who she was, the night of the kimono day (§6, Memories). There is no pact between the girls: on the second night each tells the other what she did that day. Natsuki asks him as herself in the back streets, and Nanoha tells him on the long steps what September did to her, which is her brave moment. The trip is announced a few chapters ahead (agreed).")
append("**Reader-ahead past-life scenes (Nov 25–26, author; was Open, parked):**",
       "**Nov 29 (author):** from Kyoto the reader is ahead of Kōhei. Natsuki's dream there gives her side (her childhood, the arrangement, the wedding morning in the mirror, the marriage year), and the reader learns who she was with her. The recall still tells the fatal walk and the trade once, and is the second reveal; it runs shorter on the wedding and the year, from his side. \"Her face and hair hidden\" holds for the two glimpses, which both come before Kyoto.")

# ---------------------------------------------------------------- §5 the past life
append("they were near the tree the whole time, walking in circles around it",
       "**Nov 29 (author):** he dies in her arms near the boulder, under the tree, not on it.")
append("**Proposals, not answered [P]:** her line, \"I'll wait. Don't be late.\";",
       "**Reversed Nov 29 (author; it revises his Nov 28 \"Yes\"):** the vow stays plain (\"I'll wait. Don't be late. I promise,\" and his promise back). The two-lives saying leaves the death scene: Ishida recites it at the shrine wedding in Kyoto (Ch25), where it is the pressure toward Natsuki, and the characters answer it in January (she asked to be found, and he found her). *Why:* fourteen of sixteen test readers couldn't tell which way the line cut (why §8). \"You're late\" in Ch34 stands.")
append("- **Costume:** she wears **a real kimono, simple and everyday, not elaborate**.",
       "**Changed Nov 29 (author):** the reader sees her hair and her face in Kyoto (Ch25), in the mirror on the wedding morning, in color; that is the confirmation now, not the bloom. Before Kyoto the hiding rule holds. **[P]:** after Kyoto Kōhei's dreams show more of her (her voice, her hair), and her face straight on is held back from him until the bloom (the hood at the wedding).")
append("**She chooses it.** Her wound is wanting to be someone's first choice",
       "**Nov 29 (author):** she decides it in Kyoto, the night she remembers: she won't use it, and she asks him as herself. She says it to him and Nanoha in early December (\"I've known since Kyoto. I didn't want it to be why.\"). **[P]:** so at the boulder in January he says his part instead of only receiving her grace: September was his own doing, and he is with Nanoha.")

# ---------------------------------------------------------------- §6 the triangle
after("The pact itself happens when **Nanoha brings food to a sick Natsuki** (scene bank 13a).",
      ["  - **The June pact is the only pact (Decided Nov 29, author).** There is no second agreement between the girls in Kyoto, and Nanoha is not told there: \"Natsuki can keep it from him but the girls conspiracy I don't think works.\" On the second Kyoto night each tells the other what she did that day, which is the June pact being kept, not a new one (why §2)."])
append("- **A real triangle (Decided Oct 18; replaces \"the triangle isn't symmetrical\"):**",
       "**Nov 29 (author): how the decision is shown.** He decides the night before, in his own head, and the reader isn't told who (\"in true manga / visual novel style\"). On the roof, from Natsuki's side, she sees him come up and is elated, then sees his face and knows. Then he asks Nanoha, and says why aloud ([P], and needed, or the decision is off-screen). There is no speech. Natsuki has asked him as herself in Kyoto, so he refuses a Natsuki who is asking. *Why:* all sixteen test readers called the choice only \"partly\" his (why §5).")
append("- **Nanoha's flaw: reserve (Decided Oct 21).**",
       "**Reversed Nov 29 (author):** no stage and no speech. Her payoff is the long steps in Kyoto (Ch26), where she tells him what September did to her: \"She already had her big brave moment in Kyoto … We shouldn't force her to do more.\" At the festival the asking is his (why §5). He still tells Natsuki first and reaches Nanoha before she has to come to him. The stage memory (FB5) goes with the speech.")
append("- **The imagined slap (Decided Oct 25):**",
       "**Nov 29 (author):** the bentō and the slap both stay, and the slap is what makes her afraid of what she has. They are leaks of a gift that is latent and feared, not rungs of one that waxes (§8, Nanoha).")
append("- **On the roof (Nov 25, author):** Nanoha: \"You could have any boy in the school.",
       "**Nov 29:** she no longer says it to Natsuki's face in Kyoto. On the long steps she acted, and on the second night each girl only tells the other what she did (Ch26).")

# ---------------------------------------------------------------- §6 the Fujisawa family, the mentor
append("- **Mom takes back some of the weight:** part-time bookkeeping she does from home",
       "**Nov 29 [P]:** the work is found in September and first arrives in early October; the shifts he gives back come in November (next line).")
append("- **Within this year her recovery is partial, with setbacks.**",
       "**Slowed (Decided Nov 29, author; the steps are Story's, [P]):** the same steps over five months. The first bookkeeping work arrives in early October (Ch22) and a bad day follows it; she takes the household accounts back in November, when Kōhei gives back two shifts a week; he stops checking her sums in February. *Why:* twelve test readers found it quick, and he agrees (why §13).")
replace("- **The adults know nothing (Decided Nov 26, author),** before or after.",
        "- ~~**The adults know nothing (Decided Nov 26, author),** before or after.~~")
append("~~**The adults know nothing (Decided Nov 26, author),** before or after.~~",
       "**Reversed Nov 29 (author; decided in direction, the detail is [P]):** the adults are asked. \"The whole thing is about Kōhei asking for help. And then at the pivotal moment, they just cut adults out of it.\" Their own search fails first; Genji is told and believes; Kōhei tells Kazuo all of it except the motorcycle, and Kazuo, who doesn't believe a word, drives them up and waits where the road lets out (§6, The threat; why §9).")
append("5. **Middle school, her turn to be stuck (about 13–14):**",
       "**Retired Nov 29 (author):** with no stage at the festival, nobody tells it at the sleepover and nothing restates it.")

# ---------------------------------------------------------------- §6 Dating
append("- **Their first kiss (Decided Nov 27, author: \"Let's keep that\"):**",
       "**Changed Nov 29 (author):** the Christmas kiss is still stopped, and by then all three know whose face is under the hood. At the window after, he tells Nanoha what he saw, and that he won't kiss her with someone at his shoulder; she says she can wait. The wait is his own rule. **The real one is given on Valentine's (Ch39), not in Ch35,** because January is grief and not a second choice (Memories, below). *Why:* a Christmas kiss given knowing would make January a repeat (why §6). (On Nov 28 he had called for Christmas to be the first kiss, in the version with the girls' pact; that was never written here and went with the pact.)")
append("make her **aware that something strange, tied to the past life, is happening between Kōhei and Natsuki**",
       "**Nov 29 (author):** in Kyoto she sees Natsuki wake shaken and upset, asks, and doesn't press. She knows it is major and is almost certain it is about Kōhei. She is told in early December.")

# ---------------------------------------------------------------- §6 Memories and disclosure
append("- **Kōhei's recurring dreams (Decided Oct 24):**",
       "**Nov 29 (author):** between Kyoto and the telling his dreams come more often. He tells the two girls about the dreams of her at the early-December telling, which is why he knows it as soon as she says it (\"He's been noticing the same clues. He's been having the dreams\").")
append("1. **Her:** the woman binding his wrist (the dream that closes Ch1).",
       "(Nov 29 [P]: after Kyoto her voice and her hair come into it; her face never does.)")
append("- **A fourth, once (Nov 26, author):** an earlier dream of the wedding",
       "**Nov 29:** it falls on the same Kyoto night as Natsuki's dream (25.10). He sees no face and no hair; the reader has just seen both.")
append("- **What choosing Nanoha again costs him (Decided Nov 26, author):**",
       "**Nov 29 [P]:** with no second choice in January, it ends on Valentine's, the night of their first kiss.")
append("- **Fragments accumulate all year** for both Kōhei and Natsuki.",
       "**Nov 29 (author):** hers come sooner, in Kyoto, before he chooses (below); his come at the bloom.")
append("- **Changed Nov 25 (author): the recall is total, and it comes in a dream the night of the bloom.**",
       "**Nov 29 (author): the recall is the second of two reveals.** Natsuki already has her childhood, the wedding and the marriage year from Kyoto, and knows from the records that he died young; the bloom gives her the last winter, his death and the promise, and gives him all of it. For the reader it is the love from his side, the wolf, his death and the promise, and it runs shorter on the wedding and the year. *Why two:* \"Once that she's the wife, and second, what the deal with the wolf is and what happened after\" (why §3). Color is no longer only here: the Kyoto mirror has it too (§2).")
append("- **Structure stays (Decided Oct 18):** the choice comes in October, the reveal at New Year.",
       "**Changed Nov 29 (author):** Natsuki, and the reader with her, learn who she was in Kyoto, before the choice. She doesn't use it, so his choice is still made without it. Kōhei and Nanoha learn in early December, after it. The bloom keeps how that life ended.")

before("- **Natsuki knows before Kōhei (Decided Oct 18, after discussion; reconfirmed the same day).**", [
    "- **Natsuki learns who she was in Kyoto, and the reader learns it with her (Decided Nov 28–29, author, \"locked,\" after a reader test; it replaces the next bullet and what hangs under it).**",
    "  - **The night:** the night of the kimono day (Ch25). The two girls go to sleep side by side. The old life comes in brush and ink through a woman's own eyes, so it could be either girl, and in order: her childhood and the arrangement, then the wedding morning in color in the mirror (copper hair), then the marriage year. Her memories stop before the last winter (exactly where is Story's, [P]). She decides that night not to use it.",
    "  - **Why:** the old arrangement \"forces us outside of Natsuki's head for like 20 chapters.\" Her memories run past the wedding because \"they aren't actually in love at that point and it's an arranged marriage,\" so the wedding alone gives her nothing to grieve. In the test none of sixteen readers said the wrong girl won (why §1). The cost accepted: the bloom loses \"who.\"",
    "  - **Before Kyoto** she suspects a connection at most (\"she suspects but doesn't know\"). Her body knows things and she gives herself ordinary reasons; no theory.",
    "  - **Nanoha is not told in Kyoto, and the girls make no pact.** She sees Natsuki wake, asks, and doesn't press (why §2).",
    "  - **She asks him as herself** in Kyoto (Ch26), and he answers after the festival. **[P]:** why she steps back in after stepping aside in September: stepping aside was her hiding, and asking plainly is the fair way.",
    "  - **Her own pursuit after she loses is the town's history and its old records.** It grows from why she photographs places. Classical Japanese is her best subject (the school subject is Classics, *koten*; planted early). She reads the records in transcription and checks originals where she doubts one, and no adult helps. She finds the old winter (people lost on paths they knew), a rōnin who died young under the tree near the boulder, and the tree in bloom. Two Nov 27 decisions limit it: her life after his death stays out of the story, and nothing explains the old stone. *Why:* \"there's not anywhere else to go with the photography alone\" (why §4).",
    "  - **In early December (about Dec 7), before the hill road, she tells Kōhei and Nanoha together.** People are being lost now, so what she found is a warning, and a warning isn't using it. **Staging [P]:** she goes to Nanoha only to ask for the meeting; she shows them the record and means to give only the history; he is the one who says the rest (\"It's you\"), and she doesn't lie: \"I've known since Kyoto. I didn't want it to be why.\" He knows it at once because of the dreams and about three small waking matches after Kyoto ([P]: a knot she ties, \"You're late,\" her hands); he half-suspected and said nothing, because he had just started going out with Nanoha. \"I thought it was you\" is said here. *Why together, and why before the road:* why §3.",
    "  - **Takatsuki and Akane learn who the two were the day after the hill road** (Ch31), not in January. Three people managing what two others know is what he took out.",
])
replace("- **Natsuki knows before Kōhei (Decided Oct 18, after discussion; reconfirmed the same day).**",
        "- **Superseded Nov 29 (the bullet above); kept for the record.** **Natsuki knows before Kōhei (Decided Oct 18, after discussion; reconfirmed the same day).**")
append("- **Rule (Working; agreed as a point-of-view rule Nov 27, §2):** from then until Ch37,",
       "**Gone Nov 29,** with POV rule 3 (§2).")
append("- **Where her memories stop (Decided Nov 27, author):**",
       "**Reversed Nov 29 (author):** through the marriage year, stopping before the last winter (above).")
append("- **What follows (Story, agreed in the same exchange):**",
       "**Nov 29:** still true in outline, with the seam moved: from Kyoto she has the beginning through the marriage year, he has the end in fragments, and the last winter is the part neither has whole until the bloom. So in December his dread dreams still come from a part she doesn't have.")
append("- **Also discussed, no change:** he asked what Story thinks of \"Natsuki knows sooner,\"",
       "**Nov 29:** tested with readers, and changed (above).")
append("- **Proposals, not answered [P]:** the reader should know she is hiding something without knowing what,",
       "**Nov 29:** both are moot: the reader knows what she knows, and she tells him herself in December.")
append("- **The bloom creates real uncertainty (Decided Oct 18):**",
       "**Changed Nov 29 (author):** after the bloom it is grief, not a reopened choice. \"If we reopen it completely … the original choice feels like cheating to the reader.\" The three days before he goes to her window stay (\"A little doubt is okay, as long as we don't treat it as a full reopening\"). **[P]:** what he has to tell Nanoha is that he remembers loving her; she offers him the way out, and he doesn't take it (why §6).")
append("- **The girls' scene, Ch37 (Decided Oct 18; since Nov 27 it comes after the body is found):**",
       "**Redone Nov 29 (author: \"getting redone anyway\"):** the pact it explained and \"since summer\" are gone, and nobody accounts for who knew what. **It becomes Natsuki's chapter (decided in direction; the detail is [P]):** she is grieving a husband and has nobody to tell (Chie can't be told); Nanoha, who is living beside his grief, comes to the one other person who lost that man. It ends on \"Natsuki,\" plain, the last step of the girls' names.")
append("2. Kōhei goes to Nanoha himself and tells her about the earlier relationship",
       "**Superseded in part Nov 29:** see \"The order since Nov 29,\" below.")
after("3. Nanoha and Natsuki speak privately later (Nov 27: after the body is found, mid-January).", [
    "  - **The order since Nov 29 (author).** Early December: Natsuki tells Kōhei and Nanoha who she was, and after the hill road Takatsuki and Akane are told (above). After the bloom: (1) Kōhei and Natsuki lay out what each has at the boulder, with nothing left to hide, and grieve; he says his part [P]. (2) He tells Nanoha what the bloom gave him (the wolf, how he died, the promise, and that he remembers loving her), and stays; there is no first kiss here. Her friend tells Nanoha what she knows at once, at their reunion (his note: \"Shouldn't she ask it sooner?\"), and Nanoha brings it to the five after the body is found. (3) Natsuki's chapter (Ch37).",
])
append("- **Proposal:** because she already sensed something, the disclosure confirms rather than blindsides her.",
       "**Nov 29:** this is early December now: she has been waiting since Kyoto.")
append("Exact memory symmetry between Kōhei and Natsuki, and how much the reader knows relative to each, are Open.",
       "**Settled Nov 29:** Natsuki has the beginning through the marriage year from Kyoto, and the reader has what she has; Kōhei has fragments until the bloom; both get the end at the bloom.")

# ---------------------------------------------------------------- §6 reader targets
append("- **Reader targets:** three questions stay divided until the story answers them (Decided Oct 18).",
       "**Changed Nov 29 (author):** the 50-50 target in (1) and one clue per girl are dropped: they were \"an early artifact of rules I set that I shouldn't have.\" Strong suspicion of Natsuki before Kyoto is fine (suspecting is not knowing). (1) is answered at the festival and not reopened. (3) is answered for the reader in Kyoto, and for Kōhei and Nanoha in early December. (2), Natsuki's support near 40% or better, stays. **The test now:** whether readers feel dealt to, checked in Pass 2 (why §11).")
replace("- **Invariants, kept hard:** nothing confirms the dream woman before the bloom;",
        "- **Invariants, kept hard:** ~~nothing confirms the dream woman before the bloom~~ (Nov 29: before Kyoto for the reader, early December for Kōhei and Nanoha);")
append("- **Budgets, set in the arc outline:**",
       "**Nov 29:** not one clue per girl. Keep the supernatural moments, and cut only the answering clue, the one that is there because the other girl just had one.")
append("2. Don't answer one girl's hint with the other's in the next chapter. Let it sit.",
       "(Nov 29: this is the part of the pairing that survives. No answering clues.)")
replace("something confirms the dream woman before the bloom; readers stop rooting",
        "~~something confirms the dream woman before the bloom~~ (Nov 29: before Kyoto); readers stop rooting")
append("- **Tripwires (Decided Nov 1, author), checked at the end of each arc;",
       "**Nov 29:** \"readers say they can see the balancing\" is the main test now. The Kyoto arrangement is reopened only if Pass 2 readers say the wrong girl won, or Natsuki's support falls well under 40% across two arcs (why §1). **[P], Story's reading:** \"the ending as settled\" is a tripwire only up to the festival, since nothing reopens the choice after it.")
append("- **The dream-woman lean drifts up and is never confirmed before the bloom (Decided Oct 18;",
       "**Changed Nov 29 (author):** the reader is told in Kyoto (Ch25), in the mirror, so the bands after Ch25 are void, and the bloom's shock is what it shows (the wolf, his death, the promise). Before Kyoto most readers may guess, and that is fine; his model is Muv-Luv (why §2, §11).")
append("- **How (Oct 18):** Nanoha gets red herrings with true explanations",
       "**Nov 29:** \"I thought it was you\" is said in early December, at the telling, and is no longer his doubt after the bloom. At the bloom Natsuki knew from the records that he died young; now she has watched it. Her thesis is said in December (\"I didn't want it to be why\"), so Ch34 carries his part.")

# ---------------------------------------------------------------- §6 the threat and the climax
append("- **The first encounter is in mid-December (Decided Nov 27, author: \"I like this direction\"; it was late January).**",
       "**Changed Nov 29 (author):** it is about Dec 10, and it is an attack. \"It's not dangerous enough. It's not scary enough.\" The wolf comes for Takatsuki and his shinai shatters. Kōhei and Nanoha come on the motorcycle, and he has brought the real sword, the long one ([P]: because of what Natsuki told them three days before). It sees him and knows him; his hand goes to his throat; he faces it with the blade drawn, and it backs away. The image is the two in silhouette, facing each other, by the headlight; light itself is used lightly (\"don't want to overdo it\"). They call Natsuki on the way, and she arrives after it is gone, frantic. **[P]:** a healed split across its skull; nobody explains either mark; the attack is a manga sequence that ends on a full-screen CG. The next day the five share everything, who the two were included. **So \"December has to stay a scare\" is reversed, and its cost accepted:** from Dec 10 the five know there is a wolf, and the adults' own effort (patrols, then search parties and hunters) starts from Takatsuki's stray-dog report (why §7, §9).")
append("- **Ch31 (December):** Takatsuki never has to fight it; the rescue arrives first.",
       "**Changed Nov 29:** it comes at him and breaks his shinai, and it backs away from a drawn blade. His notes are accurate. **[P]:** what he concludes from them, a wolf that won't come at a ready blade, is why Kōhei will have to drop his guard.")
append("- **Who can get you out (author, Nov 25; Working):** not just anyone.",
       "**Nov 29 (author): no lamp rule** (\"I'm not really sold on the whole lamp mechanism\"). Nothing depends on an object; her light is her friend, as in December. **Why her father isn't brought in** is a choice, said once, not something she can't do: he would pick her up and run, and the old life has shown you can't run from it; Kazuo agrees to wait at the bottom because he thinks nothing will happen. **The lamp stays only as a custom** (Genji's lamp at dusk, the porch lights \"for whoever's late\"), and pays off as Genji's light where the road lets out (why §14).")
append("- **The story the five tell [P] (the author, Nov 27: \"We better pick a story\"):**",
       "**Changed Nov 29 (author):** the story becomes Kazuo's to tell, to the hospital and the police, and he is the one who gets the sword out of sight. He was told beforehand, so afterward he has nothing to ask ([P]: \"I didn't believe you.\" / \"You drove us anyway.\"). Takatsuki's December report stands, and the adults' own effort starts from it.")
append("- **Authorities** investigate competently but lack the friends' access.",
       "**Nov 29 (author; decided in direction, \"the best we can do with a part of the story that's going to be awkward no matter what\"; the detail is [P]):** (1) the adults act in their own lane first, and it fails: patrols, search parties, the local hunters out for a \"big dog.\" (2) Genji is the adult who knows: he is told why they are asking, believes, and is too old to go; on the morning of the fight he keeps his lamp lit at the tree, where the road lets out. (3) Kōhei asks Kazuo and tells him all of it except the motorcycle, the last rung of his asking, and asks for what an adult can give: the truck, and being where the road lets out. (4) Kazuo's disbelief is why he lets them go (the author's idea: he is irreligious, a facts-and-material man with no time for his father's shrine superstition, set up early). (5) At the bend the four are gone and he is on an ordinary road; he can't find the way in, because only she can. (6) His help changes the ending: this time someone is waiting where the road lets out. **No wolf rules:** \"It just is. They don't know that it stays dead this time either. They know they did what they could and have defeated it for a while at least.\" (why §9)")
append("- **The plan, and what happens to it (Decided Nov 26, author;",
       "**Nov 29:** Kōhei carries the long sword; Kazuo drives them up and waits where the road lets out, with Akane and Genji.")
append("She protects people near the tree and senses the beast or its location.",
       "**Nov 29 [P]:** December is her first small use of it on purpose, and her hands go cold.")
append("She can exhaust herself holding it within one path so it can't escape, at the risk of losing herself.",
       "**Nov 29 (author):** her gift is latent, and she is afraid to draw on it: \"She can feel the connection, but she's afraid to draw on it much. Because she doesn't know what it will do or how to use it. At the fight, she takes the risk.\" **The sign in the fight:** the cold, and a lock of her hair going white while she holds the road alone, which stays white. One beat in her head: at first it is warm and easy, which is the danger, and then the cold. No color draining, her eyes are left alone, and there is no lamp. The exposition goes in her talk with Natsuki the night before (scene bank 24b). **[P]:** the tell all year is that she won't touch the tree, and in April she touches the trunk and it is only bark; her recovery takes weeks, with him nursing her (so \"she looks only spent\" is replaced; he takes the white lock, the weeks and her lost sight for the whole price). **Dropped:** a family precedent, Tachibana women who took the lamp out, which was Story's invention in the audit: \"I also don't know where Nanoha would hear about other women in her family dying.\" She learns the risk from her friend (why §10, §14).")
append("- **The sword (Decided Nov 26, author; was provisional heirlooms):**",
       "**Nov 29 (author):** the storehouse bundle is a pair, long and short. He carries the long one, in December and in the fight.")

# ---------------------------------------------------------------- §7 ending
append("- **Victory costs a real price (Decided Oct 18):**",
       "**Nov 29 (author):** Nanoha's cost has to be felt and shown (\"As it is now, she's losing something she basically already lost and nobody cares\"): she also keeps a lock of white hair, and [P] takes weeks to recover. Takatsuki's price is unchanged; one short scene sits with it, with Akane, and their confession lands there, from her side, without a speech (\"sure\"; why §10).")
append("- **How (Decided Nov 27, author: \"I like 1 and 3\"; scene placement is [P]).**",
       "**Nov 29 (author):** her pursuit from November is the town's history (§6, Memories). And her parents don't say yes at once, in two short beats: the stray-dog story is the obstacle (this is the town where their daughter was mauled); her mother sees the hospital room full first (she has \"never had close enough friends that they will fill a hospital room\"); she asks twice, and the second time says the real reason; her father takes the posting alone. \"The promise\" that is void is her promise to Nanoha the night before the fight, not the old one.")

# ---------------------------------------------------------------- §8 characters
append("- **His mother:** through August she hasn't recovered enough to be dependable",
       "**Nov 29:** slowed (§6, Mom's recovery).")
append("Her grandfather is the shrine caretaker; her father is the mentor.",
       "**Nov 29 (the author's idea):** Kazuo is irreligious, a facts-and-material man with no time for his father's shrine superstition. It is set up early ([P]: from Ch3), and it is why he can drive his daughter up the hill in March (§6, The threat).")
append("- **Her ability waxes over the year (Nov 25, author; replaces Oct 25's",
       "**Changed Nov 29 (author):** latent and feared, not a ladder, and she isn't psychic all along (that \"raises a bunch of other issues, things she should know that she doesn't\"). The bentō and the slap stay, as leaks, and the slap is what makes her afraid of what she has. December is her first small use on purpose; at the fight she takes the risk (§6). **[P], Story's reading:** in Kyoto she needs no gift to know something happened, since she is an arm's length away when Natsuki wakes.")
after("She genuinely loves **horror movies.**", [
    "  - **Classical Japanese is her best subject (Decided Nov 29, author).** The school subject is Classics, *koten*; it is planted early ([P]: Ch4) and is what lets her read the town's old records in the autumn (§6, Memories).",
])
append("- **Photography,** with room for her own ambition; the specific project or career is Open.",
       "**Nov 29 (author):** after she loses, her own pursuit is the town's history and old records, which grows from why she photographs places (§6, Memories). [P] The class's festival exhibit is the town in photographs, most of them hers.")
append("\"She can't just be bashful all the time\": she's herself with him most of the time",
       "**Nov 29 (author: \"sure\"):** the confession does land, in Ch44, from her side and without a speech, in the scene that sits with his leg. The permission scene stands, and she isn't told about it.")
append("- **In the climax (Nov 26, author):** she stays out of the fight.",
       "**Nov 29 [P]:** she waits there with Kazuo, his truck and Genji, and the story for the adults is Kazuo's to tell.")
append("- **Mid-December, how he's drawn in (accepted Oct 10 for January; moved to December Nov 27, author):**",
       "**Changed Nov 29 (author):** about Dec 10 it comes for him and his shinai shatters; he still carries Akane out himself. He and Akane are told who the two were the next day, not in January. Nobody but Nanoha sees or hears her friend, so he never \"meets the fairy\": Nanoha relays what she says.")
append("- **Romance (Decided Nov 25, author; revises Oct 10's \"none\" and the same day's \"starts out dense\"):**",
       "**Nov 29:** the confession lands in Ch44, from her side (§8, Akane).")
append("- **The work kōhai:** a cute, troublesome girl at the restaurant",
       "**Nov 29 (author):** she gets one chapter (Ch12, as a summer hire), ending with her making clear she is not going to be the fourth point of their triangle.")
append("- **More of her (author, Nov 26: she won't feel like an important childhood friend returned otherwise):**",
       "**Nov 29 (author):** the light on the sill never answers until the bloom; from the bloom she has a face and a voice, seen and heard by Nanoha alone. At their reunion Nanoha asks her what she knows at once. **[P]:** the others see the light at most, and nobody in the story calls her \"the fairy.\"")
append("- **New Year bloom (changed Nov 26, author):** nothing supernatural happens at the shrine but the bloom.",
       "**Nov 29:** the last sentence is reversed (next line).")
append("- **Jan–Mar:** visible to the whole group, Takatsuki included",
       "**Reversed Nov 29 (author):** she is seen and heard by Nanoha alone, and Nanoha relays what she says. \"Even though I've been hand waving a lot of magic, I don't know if we can hand wave why only they can see it all that easily\" (why §10). The first time anyone else sees her is the epilogue.")
replace("when Nanoha is left alone with the lamp (42.6)",
        "when Nanoha is left alone holding the road (42.6; Nov 29: there is no lamp)")

# ---------------------------------------------------------------- §9
replace("one has a real one; the adults know nothing (§6).",
        "one has a real one; ~~the adults know nothing~~ (Nov 29: the adults are asked, and their own search finds nothing; §6).")

# ---------------------------------------------------------------- §10 scene bank
append("13b. **Kōhei sick at home; both girls bring food (requested Oct 10).**",
       "**Nov 29 (author):** of the story's two fevers this is the one that changes, in Pass 2 (\"kind of wonky\"): he goes down from overwork with no fever, and [P] the porridge war becomes the two girls competing to keep the house quiet. Not applied yet.")
append("21. **The January disclosure:** the past life revealed,",
       "**Nov 29:** who she was is disclosed in early December, by Natsuki, to the two of them together; January keeps the grief and what the bloom gave them, and the girls' conversation is Natsuki's chapter (§6).")
append("21a. **Farewell to the past selves (Proposal):**",
       "**Nov 29:** she has said it in December, so here he says his part [P].")
append("- **The bride in the wataboshi (the author's idea, Oct 17; Working):**",
       "**Nov 29:** it is his dream on the Kyoto night (25.10), and it still shows him no face and no hair; the reader has just seen both, in her dream.")
append("- **Changed Oct 24 (author):** he says \"I love you\" and starts to say more (the proposal).",
       "(Nov 29: her reserve broke on the Kyoto steps, Ch26; there is no festival speech.)")
replace("And this is not their first kiss, which is in Ch35.)",
        "And this is not their first kiss, which is in Ch35; Nov 29: on Valentine's, Ch39.)")
append("24b. **Nanoha's cost (Decided Oct 21):**",
       "**Nov 29 (author):** this talk also carries the exposition of her gift: something from the tree that she can feel and has been afraid to draw on.")

# ---------------------------------------------------------------- §11 open questions
append("- ~~Reader-ahead interludes.~~ Nov 25–26: two glimpses and the recall (§4).",
       "Nov 29: and the Kyoto night (§6).")
append("- ~~POV.~~ Settled Nov 26 (§2).", "Rule 3 changed Nov 29.")
append("- Natsuki's independent ambition. (She stays: Nov 26; how: Nov 27, §7.)",
       "Nov 29: after she loses, the town's history and old records (§6); a career is still Open.")

open(path, "w", encoding="utf-8").write("\n".join(lines))
print("canon: Nov 29 edits applied")
