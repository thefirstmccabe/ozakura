#!/usr/bin/env python3
"""One-off: apply the author's third review round (Nov 28) to story/scene-list.md, in place.

A record, like revise_nov27.py. It was run once on the Nov 27 list (commit d1d71b1). IDs don't
move: additions get letters, cuts leave gaps. Later edits go straight into story/scene-list.md.

    python3 production/scene-list/archive/revise_nov28.py story/scene-list.md
"""
import re
import sys

SCENE = re.compile(r"^- \*\*(\S+) ([^*]+?)\.\*\* (.*) \*\(([^()]*)\)\*$")
SCREEN = ("CG", "insert", "gag", "anim", "imagined", "ink", "song")
SOURCES = ("Built", "D", "Map", "P")


def is_screen(t):
    return t in SCREEN or t.startswith("CG×")


def is_source(t):
    return t in SOURCES or re.match(r"^SB\w+$", t)


def add_tag(tags, t):
    if t in tags:
        return
    if is_screen(t):
        i = 1
        while i < len(tags) and (tags[i] in ("Nanoha", "Natsuki") or is_screen(tags[i])):
            i += 1
        tags.insert(i, t)
    elif is_source(t):
        i = max([k for k, x in enumerate(tags) if is_source(x)] + [-1])
        if i < 0:
            i = len([x for x in tags if x not in ("Rev", "flag")]) - 1
        tags.insert(i + 1, t)
    elif t == "Rev":
        if "flag" in tags:
            tags.insert(tags.index("flag"), t)
        else:
            tags.append(t)
    else:  # a thread
        i = min([k for k, x in enumerate(tags) if is_source(x)] + [len(tags)])
        tags.insert(i, t)


# id -> edit. Keys: title, body (full), sub [(old, new)], head, add [tags], drop [tags],
# changed (text; adds Rev), flag (False = accepted, remove), call ('' removes; text replaces)
E = {
    "1.8": dict(sub=[("He wakes with only the feeling.", "He wakes with only the feeling. Brush and ink, like every image of the old life from here until the recall.")],
                add=["ink"], changed="Now brush and ink, as every dream and flash of the old life is. The pilot's dream CG gets redrawn."),
    "5.1": dict(add=["CG"], flag=False, changed="One CG for the strike."),
    "5.5": dict(add=["CG"], flag=False, call="", changed="One CG. The three tournament beats stay where they are for now (your note)."),
    "6.5": dict(body="Her hands on his wrist again, cool this time, and he can't tell which hands are real. The real ones are Nanoha's, checking on him; we never show whose they are, only that she is in the room when he surfaces, so the reader makes the guess he makes. Then he loses the fight to get up.",
                add=["ink"], changed="The real hands are Nanoha's, and the reader isn't told. The dream is brush and ink. Losing the fight to get up moves here from 6.6."),
    "6.6": dict(body="The house without him: the two girls wash up side by side; Akane waters Dad's plants on the balcony.", head="none",
                changed="Nobody's head now: he is upstairs in bed and can't see any of it."),
    "7.4": dict(add=["CG"], sub=[("gets ridiculously angry.", "gets ridiculously angry. One CG of the match itself.")], changed="Added a CG of the fighting game."),
    "7.5": dict(add=["CG"], sub=[("he's innocent.", "he's innocent. The rabbit's move is the same picture twice: how she left him, and how she finds him. A small status bar for his sentence is worth trying here [P].")],
                changed="A CG for the rabbit's move, as the same picture twice, and a status bar to try [P]."),
    "8.3": dict(add=["CG"], sub=[("takes the umbrella's edge.", "takes the umbrella's edge. One large image of her: beautiful, hair wet, laughing.")], changed="Added the large image of her, hair wet, laughing."),
    "8.4": dict(add=["insert"], flag=False, changed="Now the last page of the umbrella manga."),
    "8.7": dict(body="That night, the two windows, with her light on her sill, which he can't see and doesn't mention. Then mist, and eyes in it, and a fear he doesn't recognize. He tells no one.",
                add=["ink"], changed="Brush and ink. Her light is in the picture, not in his narration."),
    "9.3": dict(head="Nt", changed="Natsuki's head now, to even the two girls out before the kiss."),
    "9.4": dict(head="Nt", sub=[("Kind, strong, a little breakable.", "Tall, kind, strong, a little breakable.")], changed="Natsuki's head now. \"Tall\" joins the list."),
    "9.5": dict(head="Nt", changed="Natsuki's head now."),
    "10.1": dict(add=["CG"], changed="Added a CG."),
    "11.2": dict(add=["CG"], flag=False, changed="One CG."),
    "12.3": dict(drop=["CG"], add=["gag"], sub=[("For one evening they're allies.", "For one evening they're allies. Gag manga: the two of them drawn very exaggerated and angry.")],
                 changed="Now gag manga, with the two girls in an exaggerated angry style."),
    "12.4": dict(head="Nt", changed="Natsuki's head now."),
    "12.5": dict(head="Nt", sub=[("won't say who.", "won't say who. Rika tells the story of the stage at fourteen [P: who tells it]: Nanoha froze in front of the whole school, and Kōhei got her off it without anyone laughing.")],
                 changed="Natsuki's head now. The stage story is told here; its own scene (27.3) is cut."),
    "12.9": dict(add=["CG"], sub=[("at work all night.", "at work all night. The same picture twice, night and morning.")], changed="A CG for the rabbit's move, as the same picture twice."),
    "13.2": dict(body="All the girls in yukata, in one big CG, and each of them fishes for a compliment. Kōhei is lame at it. Takatsuki, in a men's yukata, is good at it until he gets to Akane. Stalls and goldfish; his by-the-book ring toss, with Akane coaching; Natsuki photographs everything.",
                 changed="Added the compliments: Kōhei is lame at it, Takatsuki fine until Akane. Takatsuki wears a men's yukata."),
    "13.4": dict(body="Rika, who likes a little drama, points out that the whole class calls her Nacchan and he's still on her surname. Neither of them answers. Nanoha glares daggers at Rika.",
                 changed="Added Nanoha glaring at Rika, who likes a little drama."),
    "13.5": dict(sub=[("and he looks at her.", "and he looks at her. She is radiant, and she looks back.")], changed="She is radiant, and looks back."),
    "14.1": dict(sub=[("Akane asked for.", "Akane asked for. The ones Akane mainly wants have Takatsuki in them, and Natsuki doesn't point it out.")], changed="Akane mainly wants the ones with Takatsuki; Natsuki lets it pass."),
    "14.5": dict(add=["CG"], flag=False, changed="One CG."),
    "15.3": dict(add=["insert"], sub=[("say you're only resting.", "say you're only resting. The legend is drawn as manga while he tells it.")], changed="Now shown: the legend as manga while he tells it (my pick of your \"CG or manga\")."),
    "15.4": dict(body="All three on the couch, the others around them. Nanoha picks the film, as a ploy, and is the one who is truly terrified. Natsuki loves these and fakes being scared, badly. He has one on each arm, and only one of them means it.",
                 add=["gag"], flag=False, changed="Nanoha picks the film now, as a ploy, and is the one truly scared; Natsuki fakes it. Gag manga."),
    "16.2": dict(add=["CG"], flag=False, changed="One CG."),
    "16.5": dict(sub=[("It is a memorial to both of them, and nothing on it says so.", "Nothing on it says whose it is, and the story never tells the reader exactly.")], changed="The reader is never told exactly whose grave it is."),
    "16.7": dict(add=["CG"], flag=False, changed="One CG."),
    "17.3": dict(add=["insert"], flag=False, changed="The fight manga starts here."),
    "17.4": dict(sub=[("With the man down he keeps hold of his collar and draws back again.", "With the man down he hauls him up by the collar, get up, we're not done, and draws back again.")], changed="He pulls the man back up: \"we're not done.\""),
    "17.6": dict(body="From her side, a full page: blood on his face and his shirt, and the hand he put into the wall is a mess, though nothing is broken. He offers it to her. She sees someone frightening, and backs away.",
                 head="Na", drop=["CG"], add=["insert"], changed="Nanoha's head and a full manga page, as canon has it (the list had his head and a CG)."),
    "17.7": dict(add=["insert"], flag=False, changed="The fight manga ends here."),
    "18.5": dict(add=["insert"], flag=False, changed="Part of the wordless manga."),
    "18.6": dict(body="The last page of the night, and the last time we are in her head until the girls' talk (Ch37): she types to Chie, \"I wouldn't have run,\" and deletes it. None of it feels in her control.",
                 head="Nt", add=["insert"], changed="Natsuki's head, as the last page of the night's manga. Her head closes when she puts the phone down."),
    "18.8": dict(sub=[("Are you ready to accept my help now?", "Are you ready to accept my help?")], changed="\"Now\" is gone from his line."),
    "19.1": dict(body="He sleeps until afternoon, goes next door, and tells Kazuo alone, all of it, including that he isn't sure he'd have stopped. Kazuo hears it and says it plainly: winning wasn't the job, getting her home was; he won, and she still ended up on the ground. Fight when it's right and it doesn't endanger the person you're protecting. Then he apologizes for his own part: he offered for a year and a half and never insisted. Upstairs, Nanoha's window stays shut.",
                 changed="Kazuo's accounting of the night moves here from October (it was in 24.6). \"He tells Emi that night\" is gone: Kōhei isn't there for it."),
    "19.2": dict(sub=[(" Natsuki asks her up to the roof that same day, before she's cornered.", "")], changed="The ask moves to the roof scene, which is Nanoha's."),
    "19.3": dict(sub=[("Natsuki tells her.", "Natsuki asks her up to the roof that same day, before she's cornered, and tells her."), ("she's still smiling", "her face hasn't changed")],
                 changed="Opens with the ask. Her face is neutral now, not smiling."),
    "19.4": dict(sub=[("and it's \"Natsuki-san\" again.", "and it's \"Natsuki-san\" again. All through this Natsuki is oddly sad, a little off, and not only sorry.")], changed="Natsuki is oddly sad or off here, not only sorry."),
    "19.5": dict(sub=[("and she didn't put him there.", "and she didn't put him there: the same picture twice, at night with her asleep and her light nearby, and in the morning with the rabbit moved.")], changed="How we show she didn't move him: the same picture twice."),
    "19.8": dict(body="A few days' suspension at home, with a guardian called in: Kazuo sits in the parent's chair [P]. A few weeks' suspension from the club, and no outside matches until April. The club itself could have lost regionals over one member, which is what Takatsuki was protecting by reporting at once. Next time it's expulsion from the school; only his family situation and Takatsuki's word are saving him.",
                 changed="Closer to what a school would do: home suspension, a guardian called in [P], and the club's regionals at risk. From general practice; kendo wasn't checked specifically."),
    "20.1": dict(body="His yes at dawn cost nothing. This does: he steps aside and lets Emi through his mother's door, the thing he has been hiding. The door closes, and he stays in the hall.",
                 changed="Split: his part ends at the door. The room is 20.1a."),
    "20.2": dict(sub=[("Kazuo has found", "Kazuo and Emi have found")], call="", changed="Confirmed, and Emi is in it with him (your note)."),
    "21.2": dict(sub=[("She tells him plainly", "On the bridge, walking home [P]: she tells him plainly")], changed="Placed on the bridge [P], where 23.6 ends."),
    "21.3": dict(body="A third-year calls her out to the gate at lunch. At the table, Kōhei, Nanoha, Takatsuki and Akane, her seat is empty, and Rika comes back with the news: she didn't say no right away. We watch him hear it, and Nanoha watch him [P].",
                 changed="The confession stays offstage; the scene is the lunch table [P]."),
    "22.2": dict(add=["CG"], flag=False, changed="One CG."),
    "22.3": dict(add=["gag"], flag=False, changed="A short gag manga."),
    "23.4": dict(add=["CG"], sub=[("Nanoha watches him watch.", "Nanoha watches him watch. One CG: the three in the seats, and she is looking at him.")], changed="Added a CG."),
    "24.6": dict(body="Kazuo said what he thought of that night the day after it (19.1). Tonight he could take the sword back, and doesn't.",
                 changed="The accounting moved to the day after the fight (19.1). This keeps only the sword."),
    "25.1": dict(body="Ishida lectures the boys' room on temple history. At breakfast the girls report that Rika claimed the middle futon and fell asleep first [P].",
                 changed="Stays in his head: the girls' room is reported at breakfast [P]."),
    "26.5": dict(head="A", sub=[("She is beside herself, and ties it to her bag.", "She is beside herself, shows him almost none of it, and ties it to her bag.")], changed="Akane's head now."),
    "27.2": dict(sub=[("on the stage where she froze at fourteen.", "on the stage where she froze at fourteen, the story Rika told at the sleepover (12.5).")], changed="Carries the stage memory in a line, now that its scene is cut."),
    "28.1": dict(sub=[("He has no idea", "Akane knows where he's going from how he says \"I'm heading out.\" He has no idea")], changed="Akane's knowing moves here from the old 28.2."),
    "28.2": dict(title="Properly", body="The same week, at the table he has eaten at for sixteen years, he bows and tells Kazuo and Emi he is dating their daughter. Emi has known for a decade. Kazuo lets him sweat for ten seconds. Mio demands tribute. Nobody at school is told.",
                 add=["CG", "D"], changed="Now the bow at her parents' table, moved up from Ch29 (it was 29.1), with a CG. The old 28.2 had no event; its facts are here and in 28.1."),
    "28.4": dict(body="From outside, with no narration. One CG of her room: the flattened moving boxes come back out from behind her wardrobe. Over it, her text thread with Chie [P]: \"Where to this time?\" Her answer. \"Have you told them?\" No reply. Her father's next posting starts in April. She tells nobody here.",
                 add=["CG"], changed="How it's shown: one CG and her texts with Chie [P]."),
    "30.2": dict(add=["CG"], flag=False, changed="One CG."),
    "30.3": dict(head="A", changed="Akane's head now."),
    "31.3": dict(add=["insert"], flag=False, changed="The manga carries through from 31.1."),
    "31.5": dict(sub=[("objecting to all of it for the first half of the ride.", "objecting to all of it until they're moving; once they go, he stops complaining.")], changed="He stops complaining once they go."),
    "31.8": dict(add=["CG"], sub=[("Nobody answers.", "Nobody answers: a comic CG of them trying to look innocent. Takatsuki reports a big stray dog at the police box, which is the story the five will tell in March.")],
                 changed="Added the comic CG, and Takatsuki's stray-dog report (your yes to Q10)."),
    "33.5": dict(add=["CG"], changed="Added a CG."),
    "R.5": dict(sub=[("and it doesn't stop.", "and it doesn't stop. He is taking wounds too.")], changed="He is getting wounded too."),
    "R.6": dict(sub=[("he gives it his throat to get inside its reach, and strikes it in the head.", "he drops his guard and stands open, as if spent, so that it commits to his throat, and as it bites he strikes it in the head. It is what he does in kendo all year, the strike that shouldn't have worked.")],
                changed="How he baits it: he stands open as if spent, and strikes as it bites. It is his bad habit in kendo."),
    "R.7": dict(sub=[("\"I'll wait. Don't be late.\" His last words are the promise.", "\"I'll wait. Don't be late. I promise.\" His last words are the promise too.")],
                call="One of mine is still unconfirmed: the vow's form, the old saying that husband and wife are bound for two lives, so the promise is spent in this one and nothing hangs over Nanoha. Yes?",
                changed="She says she promises, too."),
    "34.1": dict(body="He wakes knowing all of it.", drop=["CG"], changed="Split: his waking is his. Hers is 34.1a, from outside."),
    "34.3": dict(sub=[("\"You're late,\" she says, for the last time", "\"You're late,\" she says, through tears, for the last time")], call="", changed="Confirmed, and she says it through tears."),
    "35.2": dict(sub=[("It's funny, and it stings.", "It's funny, and it stings. Nanoha asks about December, and her friend is vague.")], changed="Added: asked about December, her friend is vague. What she knows waits for 36.2."),
    "36.2": dict(body="The body makes Nanoha's friend say what she knows, once, to all five, who can all see her now: its road is its strength, and on a road that never ends it never tires. Something like it was here long ago. The tree can shelter but not hunt, and she doesn't know how to kill it. Takatsuki and Akane, who met it in December, get the old life too. Takatsuki likes evidence, and after all this he doesn't ask for any.",
                 add=["CG"], changed="The fairy's telling moves here from before he chooses (it was 35.4), told once to all five. Takatsuki no longer asks for evidence."),
    "36.4": dict(add=["CG"], flag=False, changed="One CG."),
    "41.4": dict(sub=[("They talk about after", "At dinner Mom, who knows nothing, tells Akane to be careful at Nanoha-chan's tomorrow, with him at the table [P]. Later, at the windows, they talk about after")],
                 changed="Mom's \"be careful\" moves here as one line [P]; its own scene (41.3) is cut."),
    "41.6": dict(body="For once he climbs across the gap. She is in her bed and he is on the floor beside it, holding her hand. Emi looks in, sees, smiles, and says nothing.",
                 changed="Her in bed, him on the floor holding her hand; Emi sees and says nothing."),
    "42.5": dict(sub=[("Nanoha puts more of herself in.", "Nanoha puts more of herself in, and as she does a branch of the great cherry withers.")], changed="Added: a branch withers as she spends herself. Akane sees it (42.5a)."),
    "42.6": dict(body="Mist takes him and the wolf away from the lamp. Nanoha tells Natsuki to go, and says she'll hold it. Natsuki knows what that will cost her, and goes. Alone with the lamp, Nanoha spends the last of what let her see: the last thing it shows her is her friend, saying goodbye properly this time, and unbothered, because she isn't going anywhere. From here she is spending herself.",
                 add=["CG", "uncanny"], changed="The goodbye moves here from after the kill (it was 43.5). Her sight runs out now, and from here she is spending more than that."),
    "43.4": dict(changed="Unchanged, but Takatsuki's lead-up is new (43.3a)."),
    "43.5": dict(title="What it cost", body="Natsuki, who knows what Nanoha was spending, gets back to her first. She is on the ground by the lamp, breathing, and can't stand [P].",
                 head="Nt", drop=["uncanny"], add=["P"], changed="The goodbye moved to 42.6. This is now Natsuki reaching her first [P]."),
    "43.6": dict(add=["CG"], flag=False, call="", changed="Confirmed: the stray-dog story and the hidden sword. One CG."),
    "44.1": dict(sub=[("His mother signs the forms.", "Nanoha only looks spent, the way she did in February, and sleeps for a day [P]. His mother signs the forms.")], changed="Added: Nanoha looks only spent, so he has no reason to ask [P]."),
    "44.2": dict(body="Nanoha sweeping at the shrine; the light under the branch is just light. She tells him she can't see her friend anymore, and that this time they got to say goodbye. He can't fix it and doesn't try. He takes her sight for the whole price, and she lets him [P]: she never lies to him, and he never asks the right question. That she knew it could kill her stays between the two girls.",
                 changed="The argument is gone. He never learns the risk; it stays between the girls."),
    "44.3": dict(head="A", add=["CG"], flag=False, changed="Akane's head now, and one CG."),
    "44.4": dict(add=["CG"], flag=False, changed="One CG."),
    "44.8": dict(sub=[("he asks her again. She says yes.", "he asks her again. She says yes. One branch of the tree is bare in the bloom; the girls can read it, and he can't [P].")], changed="Added the bare branch [P]."),
}

# new scenes: after which ID, then the full line and its Changed text
NEW = {
    "20.1": ("- **20.1a Behind the door.** Inside the room, without him, as a short manga: Emi and his mother. \"I know you're hurting, but your son is falling apart.\" He never hears it. *(head:none · insert · family · D · P · Rev)*",
             "New: the moms' talk is shown from inside the room, in nobody's head (your call)."),
    "34.1": ("- **34.1a Across town.** From outside, one picture: Natsuki has watched him die. She breaks, and she is not surprised. *(head:none · Natsuki · CG · D · Rev)*",
             "New: her waking, split from his, shown from outside because her head is closed until Ch37."),
    "42.5": ("- **42.5a The branch.** At the tree, Akane watches a branch of the great cherry wither and die in front of her. It is the only part of the fight she can see. *(head:A · insert · D · Rev)*",
             "New: your cut to Akane, as a beat of her own."),
    "43.3": ("- **43.3a The leg.** Takatsuki looks at his leg, which is very badly mangled, and then drags himself toward it anyway. *(head:T · insert · D · Rev)*",
             "New: your lead-up to the kill, in Takatsuki's head, since Kōhei is too busy to see it."),
    "44.1": ("- **44.1a You'd never believe it.** Later Kazuo asks him what really happened. \"You'd never believe it.\" Kazuo accepts that he doesn't need to know, if it's over. *(head:K · family · D · Rev)*",
             "New, from your note."),
    "44.2": ("- **44.2a Usagi-san.** One morning the rabbit has turned around again. She can't see her friend, and now she knows she is still there [P]. *(head:Na · Nanoha · CG · uncanny · P · Rev)*",
             "New [P]: the rabbit tells her that her friend hasn't gone."),
}

CUT = {"27.3", "29.1", "35.4", "41.3"}

CHAPTER = {  # chapter number -> [(old, new)] on its meta and Changes lines
    "19": [("He tells Kazuo, who owns his part of it;", "He tells Kazuo, who says what he got wrong and owns his own part of it;")],
    "21": [("Cast: K, Na, Nt, A, Rika", "Cast: K, Na, Nt, T, A, Rika")],
    "24": [("and Kazuo tells him what his father regretted and what he has to become.", "and Kazuo tells him what his father regretted, and lets him keep the sword.")],
    "28": [("Yuzu, Chie, Mio, Fairy", "Yuzu, Chie, Mio, Emi, Kazuo, Fairy"), ("They're a couple in front of everyone,", "He tells her parents properly,")],
    "29": [("Cast: K, Na, T, A, Emi, Kazuo, Mom", "Cast: K, T, A, Mom"), ("He tells her parents properly, starts asking people for things,", "He starts asking people for things,")],
    "35": [("her friend, whole and talking, and what she knows", "her friend, whole and talking, and vague about December")],
    "36": [("all five now know all of it,", "Nanoha's friend tells all five what she knows,")],
    "41": [("Cast: K, Na, Nt, A, Mom", "Cast: K, Na, Nt, A, Emi, Mom")],
    "42": [("The wolf, and the road it makes", "The wolf, and the road it makes; Nanoha's sight going"), ("is gone in seconds.", "is gone in seconds, and Nanoha, alone with the lamp, says goodbye to her friend and keeps spending.")],
    "43": [("; Nanoha's sight going", "")],
    "44": [("Uncanny: none: the tree is only a tree", "Uncanny: Nanoha: the rabbit has turned around again [P]")],
}


def main(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    out, seen, chap, i = [], set(), None, 0
    chap_done = {k: 0 for k in CHAPTER}
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^### Ch (\d+) ", line)
        if line.startswith("### "):
            chap = m.group(1) if m else None
        if chap in CHAPTER and (line.startswith("*When:") or line.startswith("**Changes:**")):
            for old, new in CHAPTER[chap]:
                if old in line:
                    line = line.replace(old, new)
                    chap_done[chap] += 1
        m = SCENE.match(line)
        if not m:
            if re.match(r"^\s+- \*Changed:\*", line):  # reset last round's marks
                i += 1
                continue
            out.append(line)
            i += 1
            continue
        sid, title, body, tagstr = m.groups()
        subs = []
        i += 1
        while i < len(lines) and lines[i].startswith("  - "):
            subs.append(lines[i])
            i += 1
        if sid in CUT:
            seen.add(sid)
            continue
        tags = [t.strip() for t in tagstr.split("·")]
        tags = [t for t in tags if t != "Rev"]
        subs = [s for s in subs if "*Changed:*" not in s]
        # living still and CG are one thing now
        if "still" in tags:
            k = tags.index("still")
            tags.remove("still")
            if not any(t == "CG" or t.startswith("CG×") for t in tags) and "song" not in tags:
                tags.insert(k, "CG")
        e = E.get(sid)
        if e:
            seen.add(sid)
            if "title" in e:
                title = e["title"]
            if "body" in e:
                body = e["body"]
            for old, new in e.get("sub", []):
                if old not in body:
                    sys.exit(f"{sid}: text not found: {old!r}")
                body = body.replace(old, new)
            if "head" in e:
                tags[0] = "head:" + e["head"]
            for t in e.get("drop", []):
                if t not in tags:
                    sys.exit(f"{sid}: no tag {t} to drop")
                tags.remove(t)
            for t in e.get("add", []):
                add_tag(tags, t)
            if e.get("flag") is False:
                if "flag" not in tags:
                    sys.exit(f"{sid}: wasn't flagged")
                tags.remove("flag")
                subs = [s for s in subs if "*Flag:*" not in s]
            if "call" in e:
                had = any("*Your call:*" in s for s in subs)
                if not had:
                    sys.exit(f"{sid}: had no Your call")
                subs = [s for s in subs if "*Your call:*" not in s]
                if e["call"]:
                    subs.append("  - *Your call:* " + e["call"])
            add_tag(tags, "Rev")
            subs.insert(0, "  - *Changed:* " + e["changed"])
        out.append(f"- **{sid} {title}.** {body} *({' · '.join(tags)})*")
        out.extend(subs)
        if sid in NEW:
            seen.add("new:" + sid)
            out.append(NEW[sid][0])
            out.append("  - *Changed:* " + NEW[sid][1])
    missing = [k for k in list(E) + list(CUT) if k not in seen] + [k for k in NEW if "new:" + k not in seen]
    if missing:
        sys.exit(f"not found: {missing}")
    short = [k for k, v in chap_done.items() if v != len(CHAPTER[k])]
    if short:
        sys.exit(f"chapter edits not all applied: {short}")
    open(path, "w", encoding="utf-8").write("\n".join(out))
    print(f"edited {len(E)}, added {len(NEW)}, cut {len(CUT)}")


if __name__ == "__main__":
    main(sys.argv[1])
