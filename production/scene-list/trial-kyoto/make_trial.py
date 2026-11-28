#!/usr/bin/env python3
"""Build the Kyoto trial version of the scene list from the list of record.

    python3 production/scene-list/trial-kyoto/make_trial.py story/scene-list.md production/scene-list/trial-kyoto/scene-list.md

One-off (Nov 28). It applies only the changes forced by one move: Natsuki learns who she was in
Kyoto, the reader learns it with her, and Nanoha learns the same night. `story/scene-list.md` and
canon are NOT changed by this. IDs follow the list's rule: nothing renumbers, cuts leave gaps;
new scenes take a letter, or the next free number at the end of a chapter.
"""
import re
import sys

SCENE = re.compile(r"^- \*\*(\S+) ([^*]+?)\.\*\* (.*) \*\(([^()]*)\)\*$")
SCREEN = ("CG", "insert", "gag", "anim", "imagined", "ink", "song")
NEW_ = "New to you. "
YES = "You said yes in the thread; check it in place. "


def is_screen(t):
    return t in SCREEN or t.startswith("CG×")


def is_source(t):
    return t in ("Built", "D", "Map", "P") or re.match(r"^SB\w+$", t)


def add_tag(tags, t):
    if t in tags:
        return
    if t in ("Nanoha", "Natsuki"):
        tags.insert(1, t)
    elif is_screen(t):
        i = 1
        while i < len(tags) and (tags[i] in ("Nanoha", "Natsuki") or is_screen(tags[i])):
            i += 1
        tags.insert(i, t)
    elif is_source(t):
        i = max([k for k, x in enumerate(tags) if is_source(x)] + [len(tags) - 1])
        tags.insert(i + 1, t)
    elif t == "Rev":
        tags.append(t)
    else:
        i = min([k for k, x in enumerate(tags) if is_source(x)] + [len(tags)])
        tags.insert(i, t)


# id -> edit: title, body, head, add, drop, changed, call
E = {
    "18.6": dict(body="The last page of the night: she types to Chie, \"I wouldn't have run,\" and deletes it. None of it feels in her control.",
                 changed="Her head no longer closes here, so the line about it being the last time is gone."),
    "19.6": dict(body="She faces him and calls him that. He says plainly that he kissed Natsuki back. She asks why he didn't tell her himself. \"She asked me to let her.\" It's true, and it isn't good enough.",
                 changed="Added the exchange that January calls back to (35.3). It was a proposal in canon and missing from the list."),
    "23.2": dict(head="Nt", body="From her side: he tells her things about her own kendo that nobody has, and she finds she's listening. She likes being seen this exactly, and doesn't ask herself why it feels familiar.",
                 changed="Natsuki's head now. September and October are open to her.",
                 call=NEW_ + "I moved this one scene into her head to show the autumn is hers again. Enough, or do you want more of September and October from her side?"),
    "26.1": dict(body="The day after. Lost on purpose in the back streets, the two of them. She photographs him, and doesn't show him this one. He doesn't know it is a goodbye.",
                 changed="Now the day after she remembered. The scene is the same and reads differently."),
    "26.2": dict(body="The long steps at dusk. She finally says what September did to her, and he listens to all of it. She has known since last night what she is up against, and this is her starting to stop hiding.",
                 changed="Now the day after Natsuki told her. Saying the hard thing is her first move under the second pact."),
    "26.6": dict(body="The light couldn't follow her to Kyoto. It's on her sill when she gets home, and it is the only one she can tell what Natsuki told her.",
                 changed="Added: she tells the light what she can't tell anyone else."),
    "27.2": dict(body="Nanoha is down to give the class's address in the gym, on the stage where she froze at fourteen, the story Rika told at the sleepover (12.5). This time she knows exactly what she is up against, and she goes up anyway.",
                 changed="She goes up knowing about the past life."),
    "27.5": dict(head="Nt", body="From her side: he finds her on the roof and tells her before anyone. She knew in the gym. She has the one thing that might change his mind. She says the kind thing instead, and asks him to go.",
                 changed="Natsuki's head now: this is her holding to what she decided in Kyoto.",
                 call=NEW_ + "I moved his telling her into her head, since it's her hardest moment and it used to be shown from outside. OK, or keep it in his?"),
    "28.4": dict(head="Nt", body="Flattened moving boxes come back out from behind her wardrobe. Her father's next posting starts in April, and at first it is almost a relief. She tells Chie where. She tells nobody here.",
                 changed="Natsuki's head now. It no longer has to be shown from outside."),
    "28.5": dict(body="The two girls alone, printing Natsuki's festival photos. It's \"Natsuki-chan\" again, on harder ground: one of them won, and each knows what the other did to keep it fair.",
                 changed="The friendship comes back with both of them knowing."),
    "30.5": dict(title="What she knows", body="Nanoha watches the two of them spar and sees what she now knows is there: something old going on that neither of them is doing. She asks him nothing, and it costs her.",
                 changed="She isn't working it out any more; she knows. The photograph scene (30.4) is folded in here."),
    "32.3": dict(title="First kiss", body="Snow starts. They lean in, and nothing interrupts: their first kiss, on Christmas Eve, two weeks after the scare on the hill road and a week before anything worse.",
                 add=["Nanoha"], drop=["uncanny"], changed="Now their real first kiss. The bride in the hood is gone."),
    "32.4": dict(head="Nt", body="Fried chicken for one, and Chie on the phone asking the real question. Natsuki tells her the truth about how she is, and leaves out the part nobody would believe. Then she talks about the snow.",
                 changed="Natsuki's head now.",
                 call=NEW_ + "Mine: Chie gets the truth about how she feels, but not the past life. OK, or does Chie get told?"),
    "32.5": dict(body="Past midnight, across the gap. She has what she wanted, and she knows what is coming for it. For one night she lets herself not think about Kyoto.",
                 changed="\"Snow\" is gone with the flinch. The scene is now Nanoha letting herself have the night.",
                 call=NEW_ + "I told you this scene would go with the flinch. I kept it with a new job, one quiet beat of Nanoha knowing. Keep it, or cut it so Christmas ends on the kiss?"),
    "R.2": dict(body="Through his eyes, in color: the same wedding the reader saw in her mirror in Kyoto, from the other side. A marriage arranged for an heir, between two people who are interested in each other and not yet in love.",
                changed="The reader has her side already, so this is his."),
    "R.3": dict(body="About a year of it, and no children, told briefly and from his side, since the reader has hers: where he fell in love.",
                changed="Shorter, and his side: her side of the year is in Kyoto (25.6).",
                call=NEW_ + "The recall was meant to tell the old life once, in full. With her side shown in Kyoto, I've made the wedding and the year short and his, so the weight is on the ending. OK?"),
    "34.1a": dict(title="Interlude: Natsuki, waking", head="Nt", body="She wakes with the part she didn't have: the last winter, his death, the promise. She has known who she was since Kyoto. She did not know she watched him die.",
                  changed="Natsuki's head now. \"Not surprised\" was a clue for a mystery that no longer exists."),
    "34.2": dict(body="At the boulder they lay out what each of them has. He has all of it now. She tells him what she has had since Kyoto: \"I didn't tell you, because I didn't want this to be why.\" Then she tells him Nanoha knows. They both know what was on the hill road in December, and that maybe it was never really killed.",
                 changed="She tells him she has known since Kyoto, and that Nanoha knows.",
                 call=YES + "Natsuki is the one who tells him, here, because it is her secret."),
    "34.4": dict(body="\"I don't want you to love me because of her.\" It's her decision. She made it in October, and now he knows she did.",
                 changed="The decision is two months old by now, and he has just learned that."),
    "35.3": dict(body="He comes to tell her, and she already has the first half. He asks why she never said. \"She asked me to let her.\" It was his answer in September, and it wasn't good enough then either. Then the part she didn't have: a death, the tree, and what December was. She listens with her hands flat on the table.",
                 changed="She already knew about the wife. His own September answer comes back at him.",
                 call=YES + "Her answer is his own line from September, turned around."),
    "35.6": dict(body="She notices he says \"Natsuki\" now. She doesn't make it easy; she tells him to go and be sure. She has had two months to get ready to say it.",
                 changed="She has been preparing for this since Kyoto."),
    "35.7": dict(body="He works a shift, walks home, and knows: that life was whole and it's finished, and this one he gets to choose. He chooses her and kisses her. It isn't their first, but it is the first he gives her knowing everything.",
                 changed="Their first kiss is at Christmas now, so this one is the first with nothing hidden."),
    "37.1": dict(title="What it cost them", head="Nt", body="With a body found and the town afraid, the two of them finally talk about the autumn. Natsuki tells her what the dream added, his death and a promise kept. Nanoha tells her what it was to know since Kyoto and say nothing to him.",
                 add=["Natsuki", "P"], drop=["Nanoha"], changed="The reveal this chapter was built for now happens in Kyoto. This is what I'd put in its place.",
                 call=NEW_ + "Ch37 lost its job, since Nanoha and the reader have known since Kyoto. I've left it as two scenes: the girls saying what the autumn cost each of them, then the walk home. Keep it like this, fold it into Ch36, or give the chapter something else?"),
}

# after which ID -> [(line, changed, call)]
NEW = {
    "21.2": [("- **21.2a Interlude: Natsuki.** Why she told him: she broke the pact, and stepping out of the way is the only fair thing left. Why she was at the tree at dawn she can't say, and she tells herself it was the view. *(head:Nt · Natsuki · P · Rev)*",
              "New: her head is open again in September. Her body does things and she gives herself ordinary reasons.",
              NEW_ + "Mine: one interlude to show how her head works before Kyoto. She has no theory about a past life, only reasons she half believes. OK?")],
    "25.5": [
        ("- **25.6 Asleep.** Lights out in the girls' room, Rika asleep between them. Both girls go to sleep, and we don't yet know whose night this is. Then the old life, in brush and ink, through a woman's own eyes: a veranda and a man training below it, a cut on a wrist being bound and \"You're late,\" a household's ordinary year. From behind her eyes it could be either girl. *(head:none · insert · ink · uncanny · D · P · Rev)*",
         "New: your staging. Both girls asleep, then the memories from her point of view, so the reader can't tell which girl it is.",
         YES + "Her memory runs through the ordinary year of the marriage and stops before the last winter. She doesn't know how it ended."),
        ("- **25.7 The mirror.** The wedding morning. She is being dressed, and in the mirror the ink turns to color: the white hood not yet on, copper hair, Natsuki's face. *(head:none · Natsuki · insert · ink · CG · D · P · Rev)*",
         "New: the reveal in color, with her hair.",
         YES + "The color reveal is her reflection while she is dressed, because her own eyes can't show her hair."),
        ("- **25.8 Interlude: Natsuki, awake.** She wakes from it overwhelmed, and knowing: she was his wife for about a year, and she loved him. What she decides, lying there until it is nearly light, is that she won't use it. If he chooses her, it has to be her he chooses. *(head:Nt · Natsuki · CG · D · P · Rev)*",
         "New: she knows, the reader knows, and she decides the same night.", None),
        ("- **25.9 Interlude: Nanoha, lights out.** The same night, toward dawn. Nanoha has been awake too: she heard her wake, and can feel it across the room. She asks. Natsuki doesn't lie: \"I'm telling you so you know I won't use it.\" Nanoha says what she came to Kyoto to say, that she is angriest at herself, because Natsuki can act and she can't. A second pact: Natsuki stays silent, and Nanoha stops hiding. *(head:Na · Nanoha · uncanny · D · P · Rev)*",
         "New: Nanoha learns the same night (it replaces the lights-out talk, 26.3).",
         YES + "Nanoha asks and Natsuki tells her that night, and they make a second pact."),
        ("- **25.10 The hood.** Down the hall, the same night, he dreams a wedding from outside. The bride wears the white hood, and he can't see her face or her hair. The reader has just seen both. *(head:K · CG · ink · uncanny · D · P · Rev)*",
         "Moved here from Ch26 (it was 26.4), onto the same night.", None),
    ],
}

CUT = {"26.3", "26.4", "30.4", "37.2", "37.3", "37.4"}

TEXT = [  # (old, new) on the whole file, each exactly once
    ("# Ōzakura scene list, Pass 1 (third revision)", "# Ōzakura scene list, trial version: Kyoto"),
    ("both of them in Kyoto. At the cultural festival", "both of them in Kyoto, where Natsuki remembers who she was, the reader learns it with her, and she tells Nanoha the same night. At the cultural festival"),
    ("and comes back to her by choice, with their first real kiss.", "and comes back to her by choice, knowing now that both girls kept it from him."),
    ("and the girls have it out.", "and the two girls say what the autumn cost them."),
    ("Uncanny: Natsuki: she ties his sash like someone who has done it for years*", "Uncanny: Natsuki: she ties his sash like someone who has done it for years, and that night she remembers; Nanoha: she feels it across the room; Kōhei: a dream of a wedding, the bride's face hidden*"),
    ("and Nanoha starts watching Natsuki's hands.", "and that night Natsuki remembers who she was, the reader learns it with her, and she tells Nanoha."),
    ("### Ch 26 — Lights Out", "### Ch 26 — The Day After"),
    ("Uncanny: Nanoha: she can sense what Natsuki is holding back; Kōhei: a dream of a wedding, the bride's face hidden*", "Uncanny: none new*"),
    ("He gets an hour with each girl and a dream of a wedding, and goes home knowing he has to choose.", "He gets an hour with each girl, not knowing what both of them now know, and goes home knowing he has to choose."),
    ("Nanoha: something in Natsuki's photograph of him; Town:", "Nanoha: watching what she knows about; Town:"),
    ("and Nanoha starts to see that whatever is strange about Kōhei is strange about Natsuki too.", "and Nanoha watches the past she knows about sit in the room with them."),
    ("Uncanny: Kōhei: a bride in a white hood, while he's awake*", "Uncanny: none*"),
    ("two weeks after a scare, until the past reaches into the middle of their first kiss.", "first kiss included, two weeks after a scare and a week before the bloom."),
    ("The reader gets the whole old life and exactly how it ended,", "The reader gets the part of the old life nobody had, which is how it ended,"),
    ("mourn that life together and let it be over, at her insistence.", "mourn that life together and let it be over, at her insistence, and he learns that she has known since Kyoto."),
    ("and then chooses her again knowing what he gives up. It is their first real kiss.", "and then chooses her again knowing what he gives up, and knowing both girls kept it from him."),
    ("### Ch 37 — Since Summer", "### Ch 37 — Since Kyoto"),
    ("Cast: Na, Nt, Chie · Uncanny: none*", "Cast: Na, Nt · Uncanny: none*"),
    ("Nanoha works out that Natsuki has known since summer and never used it, and the girls are friends again on harder ground.", "With everything known on all sides, the two girls say what the autumn cost each of them, and drop the last formality."),
    ("; her waking, 34.1a).", ")."),
]


def main(src, dst):
    lines = open(src, encoding="utf-8").read().split("\n")
    out, seen, i = [], set(), 0
    while i < len(lines):
        line = lines[i]
        m = SCENE.match(line)
        if not m:
            if re.match(r"^\s+- \*Changed:\*", line):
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
        tags = [t.strip() for t in tagstr.split("·") if t.strip() != "Rev"]
        subs = [s for s in subs if "*Changed:*" not in s]
        e = E.get(sid)
        if e:
            seen.add(sid)
            title = e.get("title", title)
            body = e.get("body", body)
            if "head" in e:
                tags[0] = "head:" + e["head"]
            for t in e.get("drop", []):
                if t not in tags:
                    sys.exit(f"{sid}: no tag {t}")
                tags.remove(t)
            for t in e.get("add", []):
                add_tag(tags, t)
            add_tag(tags, "Rev")
            subs.insert(0, "  - *Changed:* " + e["changed"])
            if e.get("call"):
                subs = [s for s in subs if "*Your call:*" not in s] + ["  - *Your call:* " + e["call"]]
        out.append(f"- **{sid} {title}.** {body} *({' · '.join(tags)})*")
        out.extend(subs)
        for new_line, changed, call in NEW.get(sid, []):
            seen.add("new:" + new_line.split()[1])
            out.append(new_line)
            out.append("  - *Changed:* " + changed)
            if call:
                out.append("  - *Your call:* " + call)
    want = list(E) + list(CUT)
    missing = [k for k in want if k not in seen]
    if missing:
        sys.exit(f"not found: {missing}")
    s = "\n".join(out)
    cut_at = s.index("<!-- tables:start -->")  # the generated tables repeat chapter lines; they are rebuilt afterwards
    s, tail = s[:cut_at], s[cut_at:]
    for old, new in TEXT:
        if s.count(old) != 1:
            sys.exit(f"{s.count(old)} hits: {old[:60]!r}")
        s = s.replace(old, new)
    s = re.sub(r"\*\*Lede:\*\* [^\n]+", "**Lede:** A trial, not the plan. It is the scene list with one move made and only the changes that move forces: Natsuki learns who she was in Kyoto, the reader learns it with her, and Nanoha learns the same night. \"Show: changed\" lists everything the trial touches; \"Show: needs you\" lists my guesses.", s, count=1)
    s = re.sub(r"\*\*Status \(Nov 28\):\*\* [^\n]+", "**Status (Nov 28): TRIAL.** The list of record is still `story/scene-list.md`, and canon is unchanged; both hold the old arrangement (she knows from September, shown from outside until Ch37). This file was built from that list by `production/scene-list/trial-kyoto/make_trial.py` for a reader comparison (`production/scene-list/trial-kyoto/README.md`). The author picks one after the readers; then a clean-up pass over the whole story, then canon. What was settled in discussion is in `production/scene-list/review-notes-nov25.md`, \"Natsuki: who knows what, and when.\"", s, count=1)
    s, n = re.subn(r"\(3\) from the end of the kiss night.*?nobody's head;", "(3) in this trial Natsuki's head never closes: before Kyoto her interludes show what her body does and the ordinary reasons she gives herself, and from the night in Kyoto (25.6–25.9) she knows who she was, and so does the reader;", s, count=1)
    if n != 1:
        sys.exit("POV rule 3 not found")
    a = s.index("- **Q14.**")
    b = s.index("\n", a)
    s = s[:a] + "- **Q14.** This trial is one answer to it: she learns in Kyoto, the reader learns with her, and Nanoha learns the same night. Readers compare it with the list of record. *(What I'd do: this version.)*" + s[b:]
    a = s.index("## What changed in this revision")
    b = s.index("## Changes from the chapter map")
    s = s[:a] + """## What changed in this revision
Everything here is the trial's difference from the list of record. Nothing before Ch18 changes.
- **Her head never closes.** September and October are open to her again (21.2a, 23.2), and so are the scenes that used to be shown from outside: his telling her on the roof (27.5), the posting (28.4), Christmas alone (32.4), her waking after the dream (34.1a).
- **The Kyoto night (25.6–25.10), new, at the end of Ch25:** both girls asleep; the old life in brush and ink through a woman's own eyes; the wedding morning in color, in a mirror, with her hair; Natsuki awake and deciding; Nanoha asking, and the second pact; and his dream of the hooded bride the same night. The lights-out talk (26.3) and his dream (26.4) move into it.
- **Ch26 is the day after** (retitled): the hour with each girl is unchanged in what happens and now carries what both of them know.
- **Nanoha knows from Kyoto.** She goes onto the festival stage knowing (27.2). The photograph scene (30.4) folds into her watching them spar (30.5). At Christmas she lets herself have one night (32.5).
- **Christmas is their real first kiss (32.3).** The bride in the hood is gone.
- **The recall (R.2, R.3)** shows the wedding and the year from his side, shorter, and puts its weight on the ending.
- **January:** Natsuki tells him at the boulder that she has known since Kyoto, and that Nanoha knows (34.2). Nanoha's answer to "why didn't you say" is his own from September (35.3). His second choice ends on a kiss that isn't their first (35.7).
- **Ch37 lost its job** and is two scenes for now (37.1, 37.5).
- **Gaps:** 26.3, 26.4, 30.4, 37.2, 37.3, 37.4. **New:** 21.2a, 25.6–25.10.
- **Not changed, though it will need a look in the clean-up pass:** the chapter titles and "Changes" lines elsewhere, the eve of the fight (Ch41), and the ending.

""" + s[b:]
    open(dst, "w", encoding="utf-8").write(s + tail)
    print(f"edited {len(E)}, added {sum(len(v) for v in NEW.values())}, cut {len(CUT)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
