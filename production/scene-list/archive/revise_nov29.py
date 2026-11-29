#!/usr/bin/env python3
"""One-off: apply the clean-up pass that closes Pass 1 (Nov 29) to story/scene-list.md, in place.

A record, like revise_nov27.py and revise_nov28.py. It was run once on the third revision
(commit 4174067). What it applies is the decision sheet (../cleanup-brief.md) as the author
reviewed it on the audit page (../audit-nov29.md, ../audit-nov29/items.txt), with the calls made
in the thread afterwards. IDs don't move: additions get letters or the next free number at a
chapter's end, cuts leave gaps. Later edits go straight into story/scene-list.md.

    python3 production/scene-list/archive/revise_nov29.py story/scene-list.md
    python3 production/scene-list/build_page.py story/scene-list.md <out.html> --key pass1r4 --tables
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
    elif t == "D" and "P" in tags:
        tags.insert(tags.index("P"), t)
    elif is_source(t):
        i = max([k for k, x in enumerate(tags) if is_source(x)] + [-1])
        if i < 0:
            i = len([x for x in tags if x not in ("Rev", "flag")]) - 1
        tags.insert(i + 1, t)
    elif t == "Rev":
        tags.append(t)
    elif t in ("Nanoha", "Natsuki"):
        tags.insert(1, t)
    else:  # a thread
        i = min([k for k, x in enumerate(tags) if is_source(x)] + [len(tags)])
        tags.insert(i, t)


# id -> edit. Keys: title, body (full), sub [(old, new)], head, add [tags], drop [tags],
# changed (text; adds Rev), call (text; adds a "Your call" line)
E = {
    "P.0": dict(sub=[("Her legs give out. Voices, flashlights, cut to black.", "Her legs give out. It starts toward him, and somewhere far off there is an engine. Cut to black.")],
                changed="The ending matches the rebuilt hill road (Ch31): it starts to come at him, with an engine far off, and no voices or flashlights (Q5)."),
    "1.1": dict(sub=[("in Mom's place.", "in Mom's place. From here on, the curve mirror from Chapter 0 is in the daylight backgrounds of the hill road.")], add=["P"],
                changed="Added: Chapter 0's curve mirror in the daylight backgrounds [P]. A background element; nothing is rebuilt until you re-review Ch1–3."),
    "1.8": dict(body="He sits on a boulder under a low branch while a woman binds a cut on his wrist and scolds him for being late. No face. He wakes with only the feeling. Brush and ink, like every image of the old life.",
                add=["P"], changed="He sits on the boulder, so the rock is in the old life from Ch1 [P]. The picture was being redrawn in ink anyway."),
    "3.1": dict(sub=[("He gets home from his shift to find", "He gets home from his shift, up the hill road he never stops on and thanks at the top, as everyone here does, to find")], add=["P"],
                changed="Added: the hill-road custom, as it has to be, since he walks that road home most nights (my call C2): you don't stop on it, and you thank it at the top."),
    "3.4": dict(body="Under the tree they sit on the boulder everyone sits on. Natsuki puts her hand flat on the trunk; Nanoha, who grew up under it, doesn't touch it. For a split second the tree stands in snow. He definitely sees it. It isn't clear whether the girls do, and nobody says anything.",
                add=["P"], changed="They sit on the boulder (yours). Nanoha doesn't touch the tree and Natsuki does [P]: the start of Nanoha's tell."),
    "3.5": dict(sub=[("Over tea Genji tells the new girl the tree's legend:", "Over tea Natsuki asks about the tree, as she asks in every new town, and Genji tells her its legend:")], add=["P"],
                changed="Natsuki asks for the legend [P]: her interest in a place's history starts here."),
    "3.6": dict(sub=[("Emi's mountain of food;", "Emi's mountain of food; Kazuo, hearing which story his father has been telling, has no time for it, a tree is a tree;")], add=["P"],
                changed="Added: Kazuo has no time for his father's legend (your idea, placed here [P])."),
    "4.1": dict(sub=[("Takatsuki grades everyone's study method.", "Takatsuki grades everyone's study method. Classics is the one subject Natsuki needs no help with: six schools, and the old texts were the same at every one.")], add=["P"],
                changed="Added: Classics is Natsuki's best subject (yours to plant early; placed here [P])."),
    "4.3": dict(body="Leaving at dusk. At the gate Emi tells her why every porch light on the street is already on: for whoever's late. Far up the hill a lamp is being carried toward the tree. She photographs the two lit windows. Her text to Chie isn't about whether he's taken. It's about how fast he said it.",
                add=["P"], changed="Added two town customs [P]: the porch lights \"for whoever's late,\" and a lamp going up the hill."),
    "5.6": dict(sub=[("Mio referees.", "Mio referees. Kazuo is just back from a morning with the volunteer search for a day-hiker, who turned up fine, swearing the trail markers repeated.")],
                changed="Added: spring's near-miss, with Kazuo out on the search [P]."),
    "8.6": dict(sub=[("what she won't say to people.", "what she won't say to people. It never answers.")], changed="Added: it never answers (yours)."),
    "10.4": dict(sub=[("It's real.", "It's real: the first small leak of something Nanoha has and doesn't know about.")],
                 changed="Stays (Q11), now as the first leak of what Nanoha has."),
    "12.4": dict(sub=[("Natsuki awards the point.", "Natsuki awards the point. Then Yuzu, bringing the bill while he is in the kitchen, tells the two of them cheerfully that she flirts with everyone, it's good for tips, and she is not signing up as the fourth point of whatever this is. She means it, and that is all there is to Yuzu.")],
                 changed="Yuzu's one chapter ends here (yours): she tells the two girls she isn't a fourth point [P: said to them, with him out of earshot]. Her November scene (28.3) is cut."),
    "12.5": dict(body="Nanoha's room: Natsuki, Rika and Akane. The rivalry is a joke everyone's in on, and Akane admits there's someone she likes and won't say who.",
                 changed="Rika's stage story is cut, with the festival speech (yours)."),
    "15.3": dict(sub=[("The legend is drawn as manga while he tells it.", "The legend is drawn as manga while he tells it. Kazuo snorts: that one is his father's. Genji says nothing.")], add=["P"],
                 changed="Added: Kazuo snorts at it and Genji doesn't [P]."),
    "15.5": dict(sub=[("because she can't sleep.", "because she can't sleep. In the picture, the light on her sill is turned toward the hills; nobody remarks on it.")], add=["P"],
                 changed="Added, in the picture only: her light is turned toward the hills [P]."),
    "16.2": dict(sub=[("he says someone always has.", "he says someone always has. Kazuo leaves that to his father. The same evening an old man comes down from the family graves at the wrong end of town, sure he had walked ten minutes; everyone blames the heat.")], add=["dread"],
                 changed="Added: Kazuo leaves the lamp to his father, and summer's near-miss [P]."),
    "16.3": dict(sub=[("A sword, older than anyone can say. Genji tells him to take it home, and he does.", "A pair of swords, long and short, older than anyone can say. Genji tells him to take them home, and he does.")],
                 changed="The bundle is a pair, long and short (Q8)."),
    "16.4": dict(sub=[("walks the town with her camera.", "walks the town with her camera, reading the old roadside markers as she goes, the way she does in every new town.")], add=["P"],
                 changed="Added: she reads the old markers [P]."),
    "16.5": dict(sub=[("a weathered marker nobody tends, clears the weeds without knowing why,", "a weathered marker nobody tends, too worn to read. She clears the weeds without knowing why,")], add=["P"],
                 changed="Added: she tries to read it and can't [P]. Nothing explains the stone."),
    "16.7": dict(sub=[("with the real sword,", "with the long sword,")], changed="Wording: the long sword of the pair."),
    "18.2": dict(sub=[("out of a nurse's daughter's cabinet.", "out of a nurse's daughter's cabinet. Her hands know what to do before she does.")],
                 changed="Wording: her hands know and she doesn't know why. Before Kyoto she suspects a connection at most (yours)."),
    "18.6": dict(body="The last page of the night: she types to Chie, \"I wouldn't have run,\" and deletes it. None of it feels in her control.",
                 changed="Her head no longer closes here (yours): \"the last time until Ch37\" is gone."),
    "19.2": dict(sub=[("School starts.", "School starts, and homeroom lays out the term: the school trip to Kyoto in late October, the cultural festival in November.")], add=["P"],
                 changed="Added: the term's calendar, so the Kyoto trip is announced ahead (yours; placed here [P])."),
    "19.3": dict(sub=[("It frightens Nanoha more than anything else that day.", "It frightens Nanoha more than anything else that day, and it is why she is afraid of what she has.")],
                 changed="Stays (Q11): this is what makes her afraid of what she has."),
    "19.4": dict(sub=[("and not only sorry.", "and not only sorry: something about that night she can't account for.")], add=["P"],
                 changed="Her being off has a new meaning: something she can't account for, not a secret she is keeping [P]."),
    "20.2": dict(body="Kazuo's help turns practical: he and Emi start looking for bookkeeping Mom could do from the back room. It takes until October to find, and until then the only change is that the door opens for Emi.",
                 changed="Slowed (yours; the steps are mine): the work arrives in October (22.4), and he gives back shifts in November (29.3)."),
    "21.1": dict(sub=[("Natsuki standing alone under the great cherry.", "Natsuki sitting alone on the boulder under the great cherry.")], changed="She is sitting on the boulder (yours)."),
    "21.6": dict(body="He and Akane come home together to meat-and-potato stew: Emi at their stove, and Mom out of the back room and at the table, telling her it wants more sugar, the way Dad liked. She doesn't cook yet.",
                 add=["P"], changed="Slowed: Emi cooks, and Mom comes out to the table to correct the sugar [P]."),
    "22.4": dict(title="The shoebox", body="The first bookkeeping work Kazuo and Emi found arrives: a shoebox of a neighbor's receipts. Mom does it at the kitchen table in an afternoon. He checks it at midnight, and it's right.",
                 changed="Now the first bookkeeping work arriving (from 20.2). Her taking the household accounts back moves to November (29.3)."),
    "22.5": dict(sub=[("The back-room door is shut again", "The day after, the back-room door is shut again")], add=["P"],
                 changed="Now follows her first try at the work: a step forward, then a bad day [P]."),
    "22.6": dict(body="Lunch is five people being careful, and they have to pick their groups for Kyoto anyway. The class picks its festival exhibit: the town in photographs. He watches both of them and looks away from both.",
                 add=["P"], changed="Added: the trip groups and the festival exhibit [P]."),
    "23.2": dict(head="Nt", body="He tells her things about her own kendo that nobody has. From her side: she likes being seen this exactly, and doesn't ask herself why it feels familiar.",
                 changed="Natsuki's head now (Q10)."),
    "24.5": dict(sub=[("Kazuo could take the sword back tonight, and doesn't.", "To Kazuo the swords are old steel out of his father's storehouse, and he could take them back tonight. He doesn't.")],
                 changed="Wording: to Kazuo they are old steel and nothing more [P]."),
    "25.2": dict(sub=[("Natsuki's camera on everything.", "Natsuki's camera on everything. At one temple she reads an old inscription Ishida can't.")], add=["P"],
                 changed="Added: she reads an inscription Ishida can't [P]. Classics again, hours before the dream."),
    "25.5": dict(sub=[("the bride in a white hood.", "the bride in a white hood. Ishida recites the old saying as it goes by: husband and wife are bound for two lives.")],
                 changed="Added: Ishida recites the two-lives saying (yours)."),
    "26.1": dict(body="The day after she remembered. Lost on purpose in the back streets, the two of them. She photographs him, and doesn't show him this one. Then she asks him, as herself, to go out with her, and tells him to answer after the festival.",
                 changed="She asks him as herself (your lean, now decided, Q4)."),
    "26.3": dict(body="Their second night in the dark: two rivals who each made her move today. Natsuki says it first: \"I asked him. He'll answer after the festival.\" Nanoha: \"I told him about September.\" Nothing about the dream. It is the June pact, do this fairly, being kept.",
                 drop=["uncanny"], add=["P"], changed="Rewritten (Q2): each tells the other what she did that day. Nanoha no longer says she can't act, since on the steps she did."),
    "26.6": dict(sub=[("It's on her sill when she gets home.", "It's on her sill when she gets home, and she tells it what she saw: Natsuki waking, and not saying.")],
                 changed="Added: she tells the light what she saw in Kyoto [P]."),
    "27.1": dict(body="The day before, 2-B hangs its exhibit: the town in photographs, most of them Natsuki's. Ishida runs it like a campaign. Tomorrow, with no speeches to give, the festival is hers: a town she has lived in for seven months, standing in front of her pictures of it.",
                 add=["D"], changed="With no speech, the festival is Natsuki's day (yours)."),
    "27.5": dict(head="Nt", body="From her side. On the roof, in the middle of her day, she sees him come up the stairs and is elated. Then she sees his face, and knows. He tells her before anyone. She has the one thing that might change his mind, and doesn't use it. She says the kind thing, and asks him to go.",
                 changed="Natsuki's head now (yours): elated, then she sees his face."),
    "27.6": dict(sub=[("and tells her, using her name for the first time in years.", "and asks her, using her name for the first time in years, and says why, out loud, in terms that are only hers.")], add=["P"],
                 changed="He asks, and says why aloud ([P], and needed, or the decision is off-screen)."),
    "28.4": dict(head="Nt", body="One CG of her room: the flattened moving boxes come back out from behind her wardrobe. Over it, her text thread with Chie [P]: \"Where to this time?\" Her answer. \"Have you told them?\" No reply. Her father's next posting starts in April. She tells nobody here, and at first it is almost a relief.",
                 changed="Natsuki's head now (yours): at first it is almost a relief."),
    "28.6": dict(sub=[("turned toward the hills.", "turned toward the hills. Nanoha doesn't follow it.")], add=["P"],
                 changed="Added: she doesn't follow it [P]. She is still holding back."),
    "28.7": dict(body="At practice Natsuki ties off a first-year's armor cords, and he knows the knot. That night a dream of her that has her voice and her hair in it, and no face; then the eyes again, close enough to see they're set in something pale.",
                 add=["D", "P"], changed="His dreams of her come more often and show more of her, never her face (yours; the detail is [P]). The first waking match: a knot she ties [P]."),
    "29.2": dict(sub=[("they say yes badly.", "they say yes badly. He comes in late from a shift that day, and Natsuki, not looking up, says \"You're late.\"")], add=["uncanny", "P"],
                 changed="Added: the second waking match, \"You're late,\" from her [P]."),
    "29.3": dict(body="Mom asks for the household accounts back. He hands them over, and checks them at midnight anyway. With her earning, he gives back two shifts a week.",
                 add=["P"], changed="Now her taking the accounts back (from 22.4), and the shifts he gives back (from 20.2). He stops checking in February (41.4)."),
    "30.2": dict(sub=[("Akane does the bandaging and files the report.", "Natsuki, a nurse's daughter, does the bandaging, and Akane files the report. He watches her hands, and knows them. By now he half-suspects, and says nothing: he has just started going out with Nanoha.")], add=["uncanny"],
                 changed="Natsuki bandages now, and he watches her hands: the third waking match [P]."),
    "30.5": dict(sub=[("Nanoha watches the two of them spar and understands", "Since Kyoto Nanoha has known there was something. Watching the two of them spar, she understands")], add=["P"],
                 changed="Wording: she has been watching since Kyoto [P]."),
    "31.3": dict(body="It doesn't do what the story says. It follows, stops, stares. Then it comes, straight at him. He meets it with perfect form, and his shinai shatters.",
                 changed="It comes for him now, and the shinai shatters (yours)."),
    "31.4": dict(sub=[("they have to go to them this minute.", "they have to go to them this minute. Because of what Natsuki told them three days ago, he takes the long sword. They call Natsuki on the way.")], add=["P"],
                 changed="Added: the long sword, because of what Natsuki told them [P]; they call Natsuki on the way (yours)."),
    "31.6": dict(body="Where the road goes wrong she gets off and follows her light into the trees as if there were a path, and there is. It is the first time she has used what she has on purpose, a little of it, and her hands go cold. The light only finds the way; it doesn't stop anything.",
                 changed="Natsuki is on her way now, not across town. Added: Nanoha's first small use of what she has, and her hands go cold [P]."),
    "31.7": dict(body="The road is a road again. Takatsuki, holding half a shinai, carries Akane himself. Natsuki arrives after it is gone, frantic.",
                 changed="No flashlights or voices. Natsuki arrives after it is gone (yours)."),
    "31.8": dict(sub=[("Takatsuki reports a big stray dog at the police box, which is the story the five will tell in March.", "Takatsuki reports a big stray dog at the police box, with a broken shinai as evidence, and the adults' own effort starts from it: patrols on the hill road.")], add=["P"],
                 changed="The stray-dog report now starts the adults' own effort [P]. In March the story is Kazuo's to tell."),
    "31.9": dict(body="The five together. Natsuki puts the history in front of all of them, and the three tell the other two the rest: who she was, and who he was. Then Kōhei tells them what he has been dreaming since June: the eyes, and the road that won't end.",
                 changed="Natsuki was there last night. Takatsuki and Akane learn who the two were here, not in January (Q3)."),
    "32.3": dict(sub=[("He flinches, and it doesn't happen. She doesn't know why.", "He flinches, and it doesn't happen. All three of them know by now whose face is under the hood.")],
                 changed="The kiss stays stopped (yours). Nanoha knows who the bride is now."),
    "32.4": dict(head="Nt", body="Fried chicken for one, and Chie on the phone asking the real question. Natsuki talks about the snow. Chie isn't told about the old life, and in her head we see what not telling costs.",
                 changed="Natsuki's head now (yours). Chie isn't told."),
    "32.5": dict(body="Past midnight Nanoha asks what happened, and \"Snow\" won't do: she knows who the bride is. He tells her what he saw, and that he won't kiss her with someone standing at his shoulder. She says she can wait. It is his rule, and she lets it be.",
                 add=["D"], changed="He tells her why (Q6). The wait is his own rule, and Valentine's ends it."),
    "33.3": dict(sub=[("The crowd cheers. Genji doesn't.", "The crowd cheers. Kazuo says it has been a warm winter. Genji doesn't cheer.")], add=["P"],
                 changed="Added: Kazuo's sensible explanation [P]."),
    "33.4": dict(sub=[("Nanoha just stopped being able to see her.", "Nanoha just stopped being able to see her. Nobody else sees or hears her, now or later.")],
                 changed="For Nanoha alone (yours)."),
    "R.2": dict(body="Through his eyes, in color, and shorter: the reader saw this morning from her side in Kyoto. The bride in the white hood, and for him the first time her face. A marriage arranged for an heir, between two people who are interested in each other and not yet in love.",
                add=["P"], changed="Shorter, from his side (your check of the trial); it is where he first sees her face [P]."),
    "R.3": dict(body="About a year of it, from his side, and no children. This is where they fall in love: her teasing, his late returns, the cut on his wrist, her counting his habits from the veranda. Her side of it the reader has; his is new.",
                changed="From his side, shorter (your check of the trial)."),
    "R.7": dict(body="Under the tree, near the boulder, she kneels in the snow with him in her arms. He is dying, so she does most of the talking: she'll wait for him, and he is to find her. \"I'll wait. Don't be late. I promise.\" His last words are the promise too. The tree blooms over them, and the dream ends there, for both of them.",
                changed="The vow is plain; the two-lives sentence is gone (the saying is Ishida's, 25.5). He dies in her arms near the boulder (yours)."),
    "34.1a": dict(head="Nt", body="In her head: she had the year, and she knew from the records that he died young. Now she has watched it, and held him. She breaks.",
                  changed="Natsuki's head now (yours). She knew he died; now she has watched it."),
    "34.2": dict(body="At the boulder they lay out what each of them has. Nothing is hidden: she has had the year since Kyoto and he has known that since December, and now both of them have the end. They both know what was on the hill road, and that maybe it was never really killed.",
                 changed="\"Since summer\" is gone: nothing is left to hide (yours)."),
    "34.3": dict(sub=[("a man who died on this spot.", "a man who died near this spot, under this tree.")], changed="Near this spot, not on it (yours)."),
    "34.4": dict(title="His part", body="She said \"not because of her\" in December. So he says his part: September was his own doing and not the old life's, and he is with Nanoha. He doesn't leave it to her to be kind.",
                 add=["P"], changed="Now his part [P]: he says it, and doesn't only receive her grace."),
    "35.2": dict(body="Those three days Nanoha has her friend back: ten years of hurt on one side, and on the other someone very old, fond and a little vague about how long it's been. It's funny, and it stings. Nanoha asks about December at once, and her friend tells her what she knows, which isn't much: its road is its strength, and on a road that never ends it never tires. Something like it was here long ago. The tree can shelter but not hunt, and she doesn't know how to kill it.",
                 changed="She asks at once and is told here, not in mid-January (your note on 36.2)."),
    "35.3": dict(body="She already knows about the wife. What he tells her now is what the bloom gave him: the wolf, how he died, the promise, and that he remembers loving her. She listens with her hands flat on the table.",
                 add=["P"], changed="What he tells her is new [P]: she has known who Natsuki was since December."),
    "35.6": dict(title="The way out", body="She notices he says \"Natsuki\" now. She offers him the way out, and means it. He doesn't take it. He isn't unsure; he is grieving, and he asks whether she can stand that for a while. She can.",
                 add=["P"], changed="It is grief, not a second choice (yours): she offers the way out and he doesn't take it [P]."),
    "36.2": dict(body="The body makes Nanoha bring the five what her friend told her at New Year. She relays it; the others see a light at her shoulder at most. Its road is its strength; the tree can shelter but not hunt; nobody knows how to kill it. Takatsuki likes evidence, and after all this he doesn't ask for any.",
                 changed="Nanoha relays: her friend is hers alone (yours). She has known since New Year (35.2). Takatsuki and Akane already have the old life, from 31.9."),
    "36.3": dict(sub=[("sends everyone home in groups.", "sends everyone home in groups. The adults do their part: search parties walk the hill, and the local hunters go out after a big dog. Nothing is found.")], add=["D", "P"],
                 changed="Added: the adults' own effort (yours in direction; the detail is [P])."),
    "37.1": dict(title="Nobody to tell", head="Nt", body="The days after the boulder, from her side. She goes to school, runs the first-years' drills, prints her photographs. She has lost a husband, and there is nobody to say it to. To Chie she types \"I was married once,\" deletes it, and sends a picture of the snow.",
                 drop=["Nanoha"], add=["Natsuki", "P"],
                 changed="Rewritten (Q1): the chapter is Natsuki's now. The accounting between the girls is gone, with \"since summer.\"",
                 call="New to you: the whole chapter is mine, from your yes to Q1. Her grief with nobody to tell and one unsent message to Chie (37.1), the dojo alone (37.1a), Nanoha coming to her (37.1b), and \"Natsuki,\" plain (37.5). Anything you'd change?"),
    "37.5": dict(head="Nt", body="\"Natsuki,\" with no honorific, for the first time. They walk home the long way.", add=["Natsuki", "P"],
                 changed="Natsuki's head now [P]: she hears it. The last step of the girls' names."),
    "38.1": dict(body="What he observed in December, in order: it followed, it stared, it came, it broke a regulation shinai, and it backed away from a drawn blade. All accurate. A wolf that won't come at a ready blade is his conclusion, and it is why, in March, Kōhei will have to drop his guard. The legend got the following right and the rest wrong.",
                 add=["P"], changed="It came at him and backed off a drawn blade (yours), which is why Kōhei has to drop his guard [P]."),
    "38.2": dict(body="They tell Genji why they are asking. He has customs more than answers: the saying on the steps, thanking the road, the porch lights, the lamp at dusk for whoever's late. But he believes them, at once and without proof. He is too old to go, and says so.",
                 changed="He is told, and he believes (yours). No lamp is handed over: the lamp stays a custom (yours, Nov 29)."),
    "38.4": dict(body="The police have searched real roads and paths, the hunters have gone out twice, and two more people are dead. Only Nanoha can find the other kind of road, only three of them can hold a sword, and he has had a real one in his room since August. So it is them. And this time he asks.",
                 changed="The adults tried their way and found nothing (yours). \"The adults know nothing\" is gone."),
    "39.1": dict(body="A girlfriend's first Valentine's: handmade, slightly lopsided, handed across the gap. Nothing is at his shoulder. He climbs across, and the kiss Christmas stopped is given: their first. That night the dream of her hands doesn't come, and it never comes again.",
                 add=["P"], changed="Their first kiss is here (yours). The dream ends here, moved from 35.8 [P]."),
    "39.4": dict(sub=[("while the others walk it, and can't stand up afterward.", "while the others walk it. It takes the warmth out of her: her hands are like ice, she can't stand up afterward, and she can't get warm all evening.")],
                 changed="The sign is the cold (yours)."),
    "39.5": dict(sub=[("The fairy tells her plainly:", "Her friend tells her plainly:")], changed="Wording: her friend, never \"the fairy.\""),
    "40.1": dict(body="Nanoha goes in with them and holds the wolf's road to one stretch, which weakens it. Takatsuki meets its charge and holds it. Kōhei, with the long sword, kills it. Natsuki guards Nanoha. Kazuo drives them up and waits where the road lets out. Takatsuki asks the obvious thing: why not bring him in? Nanoha answers, once: he would pick her up and run, and you can't run from it.",
                 changed="No lamp (yours, Nov 29). Kazuo drives and waits, and Nanoha says why he stays out (yours)."),
    "40.3": dict(body="She stays out. She'll wait at the tree, where the road lets out, with Kazuo and his truck, the first-aid kit and the phone. The story for everyone else is his to tell. She points out that sitting still through something awful is the one thing she has trained for.",
                 changed="She waits with Kazuo, and the cover story is his [P]."),
    "41.1": dict(body="Nanoha tells her what she has: something from the tree that she can feel and has been afraid to draw on, because she doesn't know what it will do. Tomorrow she will draw on it. She can make sure they all come out, and it may not leave her alive. If so, she wants Natsuki to look after him. With that promised, she says, she can face tomorrow.",
                 changed="Carries the exposition of her gift (yours)."),
    "41.4": dict(sub=[("At dinner Mom, who knows nothing, tells Akane", "At dinner Mom, who knows nothing and whose sums he stopped checking weeks ago, tells Akane")],
                 changed="Added: he has stopped checking her sums, the last of her slowed steps [P]."),
    "42.2": dict(body="Dawn mist. Kazuo drives them up to the bend, a tire iron on the seat. Four walk in: the two boys in front, Nanoha with her light, Natsuki beside her. No helmets.",
                 changed="Kazuo drives them up [P]. No lamp: her light is her friend (yours, Nov 29)."),
    "42.3": dict(body="At the tree, where the road lets out, with the kit and the phone. Genji is there, keeping his lamp lit for whoever's late, and Kazuo comes down the hill white in the face and stands with them. She can see none of it. She stays where she said she would.",
                 changed="Genji's lamp at the road's end, and Kazuo joins them (yours, Nov 29)."),
    "42.6": dict(body="Mist takes him and the wolf away from her. Nanoha tells Natsuki to go, and says she'll hold it. Natsuki knows what that will cost her, and goes. Alone, holding the road, at first it is warm and easy, which is the danger; then the cold. She spends the last of what let her see: the last thing it shows her is her friend, saying goodbye properly this time, and unbothered, because she isn't going anywhere. A lock of her hair goes white, and stays. From here she is spending herself.",
                 changed="No lamp. Added (yours): warm and easy at first, then the cold; a lock of her hair goes white and stays."),
    "43.5": dict(body="Natsuki, who knows what Nanoha was spending, gets back to her first. She is on the ground, breathing, cold to the touch, a lock of her hair gone white, and she can't stand [P].",
                 changed="No lamp. The white lock and the cold (yours)."),
    "43.6": dict(body="They come out where the road lets out, under the tree, toward Genji's lamp. Akane is the only one of the five standing. She gets under Nanoha's arm, \"We're just stopping for a rest,\" while Kazuo gets the sword out of sight and the worst hurt into the truck. The story is his to tell, to the hospital and the police: a huge stray dog went for the kids on an early club run, and ran off.",
                 changed="Kazuo and the truck are there, and the story is his (yours). Genji's lamp is what they come out toward."),
    "44.1": dict(body="One hospital room with too many visitors, and Kazuo's stray-dog story, which the police can't disprove. His shoulder: no kendo until summer. Takatsuki's leg, which will never fully heal. Natsuki's face, stitched; her mother, a nurse who has moved her through six schools, stands in the doorway looking at a room full of her daughter's friends. Nanoha, with a lock of white in her hair, can't get warm: it is weeks before she is herself, and he is the one who nurses her. His mother signs the forms.",
                 changed="Nanoha's recovery takes weeks, with him nursing her [P]; the white lock; Natsuki's mother sees the room full (Q9)."),
    "44.1a": dict(title="You drove us anyway", body="Later, Kazuo, who was told all of it and believed none of it: \"I didn't believe you.\" / \"You drove us anyway.\" That is as much as either of them needs.",
                  add=["P"], changed="Kazuo was told beforehand now, so he has nothing to ask [P]."),
    "44.2": dict(sub=[("the light under the branch is just light.", "the light under the branch is just light. She puts her hand on the trunk at last, and it is only bark."),
                      ("He takes her sight for the whole price,", "He takes the white lock, the weeks and her lost sight for the whole price,")],
                 changed="Added: she touches the trunk and it is only bark [P], the end of her tell."),
    "44.3": dict(body="From her side, at rehab. Takatsuki returns her chocolate threefold, as custom requires, and then has to do his exercises in front of her; she times them with the stopwatch he gave her. It is the scene that sits with his leg, and she knows more than anyone about a body that won't do what it's told. She doesn't make a speech. She tells him she likes him the way she'd read him a time off the stopwatch, and he, for once, has no procedure. He walks her to her gate at his new pace, and she thanks the road for seeing them home.",
                 changed="The confession lands here, from her side, without a speech (yours); it is also the scene that sits with his leg.",
                 call="New to you: how it lands. She tells him the way she'd read him a time off the stopwatch, and he has no procedure for it. OK?"),
    "44.5": dict(body="Her father's posting is weeks away. She promised Nanoha she would look after him if Nanoha didn't come back; Nanoha lived, so that promise is void, and she asks anyway: for the first time she asks her parents to let her stay. They don't say yes: this is the town where their daughter was mauled. The scar is proof she was there, and she doesn't hide it.",
                 changed="The promise is named (yours). Her parents don't say yes at once (Q9)."),
    "44.8": dict(sub=[("She says yes.", "She says yes. Nobody knows whether it stays dead; they did what they could.")],
                 changed="Added (yours): nobody knows whether it stays dead."),
    "E.1": dict(sub=[("and the fairy comes out to her,", "and Nanoha's friend comes out to her, the first time anyone else has seen her,")],
                changed="Wording: her friend. It is the first time anyone but Nanoha sees her."),
}

# new scenes: after which ID, then (full line without the Rev tag's mark handled here, Changed text, Your call or None)
NEW = {
    "21.2": [("- **21.2a Interlude: Natsuki.** Why she told him: she broke the pact, and stepping out of the way is the only fair thing left. Why she was at the tree at dawn she can't say, and she tells herself it was the view. *(head:Nt · Natsuki · P · Rev)*",
              "New (Q10): her head before Kyoto. Her body knows things and she gives herself ordinary reasons.", None)],
    "25.5": [
        ("- **25.6 Asleep.** Lights out in the girls' room: the two of them side by side, Rika asleep by the wall. Both girls go to sleep, and we don't yet know whose night this is. Then the old life, in brush and ink, through a woman's own eyes, in order: a girl growing up beside a boy who is always training; him coming back from a war with nothing; a screen, with her father and the swordsman kneeling on the other side of it. It could be either girl. *(head:none · insert · ink · uncanny · D · P · Rev)*",
         "New (yours): the Kyoto night. Side by side, and her childhood and the arrangement first (your note).", None),
        ("- **25.7 The mirror.** The wedding morning. She is being dressed, and in the mirror the ink turns to color: the white hood not yet on, copper hair, Natsuki's face. Then the year that followed, in ink again and quickly: the veranda and the man training below it, a cut on a wrist being bound, \"You're late.\" *(head:none · Natsuki · insert · CG · ink · uncanny · D · Rev)*",
         "New (yours): the reveal, in color, and then the marriage year.", None),
        ("- **25.8 Interlude: Natsuki, awake.** She wakes overwhelmed, and knowing: she was his wife for about a year, and she loved him. She doesn't know how it ended; her memory stops on an ordinary evening in the first cold of that autumn. Lying there until it is nearly light, she decides she won't use it. Stepping aside in September was hiding. If he chooses her, it has to be her he chooses, so she will ask him as herself and say nothing else. *(head:Nt · Natsuki · CG · D · P · Rev)*",
         "New (yours). Mine [P]: where her memory stops, and why she steps back in after September.",
         "New to you: her memory stops on an ordinary evening in the first cold of that autumn, before the last winter. OK?"),
        ("- **25.9 Interlude: Nanoha.** Toward dawn. Nanoha heard her wake, shaken and upset, an arm's length away. She asks. Natsuki says it was a dream, and Nanoha doesn't press. She knows it is something major, and she is almost sure it is about him. Nothing is told, and there is no pact. *(head:Na · Nanoha · D · Rev)*",
         "New (yours).", None),
        ("- **25.10 The hood.** Down the hall, the same night, he dreams a wedding from outside. The bride wears the white hood, and he can't see her face or her hair. The reader has just seen both. *(head:K · CG · ink · uncanny · D · P · Rev)*",
         "Moved here from 26.4, onto the night of her dream.", None),
    ],
    "27.1": [("- **27.1a The night before.** His room and the two windows. He decides, and we see him decide. We aren't told who. *(head:K · D · Rev)*",
              "New (yours).", None)],
    "28.4": [("- **28.4a The reading room.** Natsuki starts on the town's history at the library, alone: the old records in printed transcription, which she can read. She is leaving in April, and for once she wants to know a place before she goes. *(head:Nt · Natsuki · D · P · Rev)*",
              "New (yours): her own pursuit after she loses. Mine [P]: her reason.", None)],
    "29.5": [("- **29.6 The old winter.** In the records Natsuki finds a winter long ago when people were lost on paths they knew. The school's letter about walking in groups is in her bag. *(head:Nt · Natsuki · dread · D · Rev)*",
              "New (yours).", None)],
    "30.7": [
        ("- **30.8 What she found.** In the records, the winter people were lost: a rōnin who died young under the great cherry, near the boulder, and the tree in bloom over him in the snow. She sets it beside the posters at the station and the first-year's cut, and knows she has to tell them. *(head:Nt · Natsuki · dread · D · Rev)*",
         "New (yours).", None),
        ("- **30.9 Asking for the room.** She goes to Nanoha only to ask for the meeting: \"I have to tell Kōhei something, and I want you there.\" Nanoha, who has been waiting since Kyoto, says yes. *(head:Na · Nanoha · P · Rev)*",
         "New [P].", None),
        ("- **30.10 It's you.** About December 7, at his kitchen table. She shows the two of them the record and means to give only the history. He is the one who says the rest: \"It's you.\" She doesn't lie. \"I've known since Kyoto. I didn't want it to be why.\" And he says the other true thing, to Nanoha: all year he had given the dream's tenderness to her. \"I thought it was you.\" It's the worst thing he could say, and it's true. *(head:K · CG · D · P · Rev)*",
         "New (yours): she tells the two of them together, before the hill road. \"I thought it was you\" moves here from 35.5. The kitchen table is mine [P].", None),
    ],
    "31.6": [("- **31.6a The headlight.** The beam shows it whole for the first time: pale, huge and old, with a healed split across its skull. It turns from the others, and it knows him. His hand goes to his throat. He draws the sword and faces it, and it backs away into the mist. The manga ends on the two of them in silhouette against the headlight, full screen. Nobody explains either mark. *(head:K · insert · CG · dread · uncanny · D · P · Rev)*",
              "New (yours). Mine [P]: the healed split, and the full-screen image that ends the manga.", None)],
    "37.1": [
        ("- **37.1a The empty dojo.** After practice she stays and does her swings alone until her arms shake. In that life she counted his habits from the veranda and never picked up a blade. In this one she is very good, and it doesn't help. *(head:Nt · Natsuki · CG · kendo · P · Rev)*",
         "New [P].", None),
        ("- **37.1b The one other person.** Nanoha is waiting at the dojo door with two canned coffees. She is living beside his grief and can't share it, and Natsuki is the only other person who lost that man. She doesn't ask who knew what, or when. She asks what he was like. Natsuki tells her, and it is the first time she has said any of it aloud. Each says one unkind true thing: \"You had him first.\" / \"You have him now.\" *(head:Nt · Natsuki · CG · P · Rev)*",
         "New [P].", None),
    ],
    "38.5": [("- **38.6 The shed.** He tells Kazuo all of it, the wolf, the old life and the hill road in December, with one edit: he says they took their bikes. He asks for what an adult can give: the truck, and to be waiting where the road lets out. Kazuo doesn't believe a word. He'll drive them up, watch them wave a light at the dark and take everyone home, with a tire iron for the dog. *(head:K · family · D · P · Rev)*",
              "New (yours): the last rung of his asking. He says they took their bikes, so the wedding gag stays (yours).", None)],
    "42.2": [("- **42.2a The bend.** From Kazuo's side. He gives them a count of ten and follows them round the curve mirror. Nobody: an ordinary road, empty to the top. He walks all of it. That is when he believes, and he can't find the way in, because only she can. He drives down to where the road lets out. *(head:Kz · dread · D · P · Rev)*",
              "New (yours in direction; the staging is [P]).", None)],
    "44.5": [("- **44.5a Asking twice.** She asks again, and this time says the real reason out loud: she wants to stay for the people. Her mother has seen the hospital room. Her father takes the posting alone, and her mother stays. *(head:Nt · Natsuki · family · D · P · Rev)*",
              "New (Q9).", None)],
}

CUT = {"26.4", "27.2", "27.4", "28.3", "35.5", "35.7", "35.8", "37.2", "37.3", "37.4"}

# chapter -> [(old, new)] on its heading, meta and Changes lines
CHAPTER = {
    "4": [("Town: thanking the path home", "Town: thanking the path home, and the porch lights")],
    "12": [("and allies against a third party, and Nanoha", "and allies against a third party who turns out not to be one, and Nanoha")],
    "18": [("Natsuki: binding his hands is something she has done before", "Natsuki: her hands know how to bind his, and she doesn't know why")],
    "21": [("and at home his mother cooks.", "and at home his mother comes out to the table.")],
    "22": [("and lets his mother take one job back.", "and his mother tries the first of the work Kazuo and Emi found.")],
    "25": [("Uncanny: Natsuki: she ties his sash like someone who has done it for years", "Uncanny: Natsuki: she ties his sash like someone who has done it for years, and that night she remembers who she was; Kōhei: a dream of a wedding, the bride's face hidden"),
           ("he gets the whole trip, and Nanoha starts watching Natsuki's hands.", "he gets the whole trip, and on the night of the kimono day Natsuki dreams who she was, and decides not to use it.")],
    "26": [("Uncanny: Nanoha: she can sense what Natsuki is holding back; Kōhei: a dream of a wedding, the bride's face hidden", "Uncanny: none"),
           ("He gets an hour with each girl and a dream of a wedding, and goes home knowing he has to choose.", "Natsuki asks him as herself, Nanoha tells him what September did to her, each girl tells the other, and he goes home knowing he has to choose.")],
    "27": [("Whose: Nanoha", "Whose: shared"),
           ("Nanoha stops waiting, and Kōhei chooses her.", "He decides the night before, tells Natsuki first, and asks Nanoha, and says why.")],
    "28": [("Cast: K, Na, Nt, A, Yuzu, Chie,", "Cast: K, Na, Nt, A, Chie,"),
           ("Kōhei: the dream of the eyes, nearer", "Kōhei: a knot she ties, and the dream of the eyes, nearer"),
           ("while packing boxes nobody here knows about, and Nanoha's light", "while packing boxes nobody here knows about, she starts on the town's old records, and Nanoha's light")],
    "29": [("Cast: K, T, A, Mom", "Cast: K, Nt, T, A, Mom"),
           ("Kōhei: a walk home he keeps counting, and nothing happens", "Kōhei: a walk home he keeps counting, and \"You're late\" from Natsuki; Natsuki: an old winter in the records"),
           ("and asks his best friend to see his sister home.", "and asks his best friend to see his sister home, while Natsuki finds an old winter in the town's records.")],
    "30": [("Kōhei: the dream of the eyes, closest", "Kōhei: her hands, and the dream of the eyes, closest; Natsuki: a rōnin dead under the tree, in the records"),
           ("and Nanoha starts to see that whatever is strange about Kōhei is strange about Natsuki too.", "Natsuki finds a man who died young under the tree, and she tells Kōhei and Nanoha who she was.")],
    "31": [("When: mid-December", "When: about December 10"),
           ("The wolf, met awake for the first time, and it only follows and stares;", "The wolf, met awake for the first time: it comes for Takatsuki, and it knows Kōhei;"),
           ("Something is on the hill road, nobody is hurt and nobody can explain it, and Nanoha can do the one thing nobody else can.", "The wolf comes for Takatsuki on the hill road and backs away from Kōhei and a drawn sword, and Nanoha can do the one thing nobody else can.")],
    "32": [("two weeks after a scare,", "two weeks after the hill road,")],
    "34": [("They wake knowing all of it, including what was on the road in December, mourn that life together and let it be over, at her insistence.", "They wake knowing how it ended, mourn that life together and let it be over, and he says his part.")],
    "35": [("### Ch 35 — Doubt", "### Ch 35 — Three Days"),
           ("Nanoha: her friend, whole and talking, and vague about December", "Nanoha: her friend, with a face and a voice, tells her what she knows"),
           ("He tells Nanoha everything, admits he doesn't know what it means, and then chooses her again knowing what he gives up. It is their first real kiss.", "He tells Nanoha what the bloom gave him, she offers him the way out and he doesn't take it, and her friend tells her what she knows.")],
    "36": [("Nanoha's friend tells all five what she knows, and Mom", "Nanoha brings the five what her friend told her, the adults start searching, and Mom")],
    "37": [("### Ch 37 — Since Summer", "### Ch 37 — The Long Way Home"),
           ("Whose: shared", "Whose: Natsuki"),
           ("Nanoha works out that Natsuki has known since summer and never used it, and the girls are friends again on harder ground.", "Natsuki grieves with nobody to tell until Nanoha comes to her, and the girls are friends again on harder ground.")],
    "38": [("Cast: K, Na, Nt, T, A, Genji, Fairy", "Cast: K, Na, Nt, T, A, Genji, Kazuo, Fairy"),
           ("Uncanny: Town: two more deaths; Nanoha: what her family used to do", "Uncanny: Town: two more deaths"),
           ("They learn what they can about the wolf and about the caretaker family's old job, and decide it has to be them.", "They learn what they can, the adults' search finds nothing, Genji believes them, and Kōhei asks Kazuo.")],
    "39": [("and Nanoha learns what her part will cost.", "the kiss Christmas stopped is given, and Nanoha learns what her part will cost.")],
    "40": [("built on a wolf nobody has actually fought.", "built on one night on the hill road, and Nanoha says why her father waits at the bottom.")],
    "42": [("Cast: K, Na, Nt, T, A, Fairy", "Cast: K, Na, Nt, T, A, Kazuo, Genji, Fairy"),
           ("The plan goes in whole and is gone in seconds, and Nanoha, alone with the lamp, says goodbye to her friend and keeps spending.", "Kazuo drives them up and loses them at the bend, the plan is gone in seconds, and Nanoha, holding the road alone, says goodbye to her friend and keeps spending.")],
    "43": [("Cast: K, Na, Nt, T, A, Fairy", "Cast: K, Na, Nt, T, A, Kazuo, Genji, Fairy")],
}

# whole-text replacements outside the scene lines: (old, new), each must occur once
TEXT = [
    ("# Ōzakura scene list, Pass 1 (third revision)", "# Ōzakura scene list, Pass 1 (fourth revision)"),
    ("**Lede:** The whole story at one line per scene, revised from your third review (Nov 28). No ID moved: six scenes were added with letters, and four cuts left gaps. Scenes that changed this round carry a \"changed\" mark. Nothing here is approved yet.",
     "**Lede:** The whole story at one line per scene, with the clean-up pass applied (Nov 29): everything settled after the reader test, as you reviewed it on the audit page. No ID moved: eighteen scenes were added, and ten cuts and moves left gaps. Scenes that changed this round carry a \"changed\" mark. Nothing here is approved yet."),
    ("**Status (Nov 28):** Pass 1, revised three times: from the author's review of every scene (Nov 25–26), his second round (Nov 27) and his third (Nov 28, 70 page notes and a talk-through). The record of all three is `production/scene-list/review-notes-nov25.md`. He then checked everything the thread had invented or read into his notes, and agreed with four small changes. One structural question is still open (Q14). **No production past Ch4 starts until the author approves this.**",
     "**Status (Nov 29):** Pass 1, revised four times: from the author's review of every scene (Nov 25–26), his second round (Nov 27), his third (Nov 28), and the clean-up pass (Nov 29). The clean-up pass applies what he settled after the reader test of the Natsuki question (she learns in Kyoto and the reader learns with her) and in the talk-through of what the readers stumbled on. The whole story was audited against those decisions, and he reviewed the audit change by change before anything was applied. The final state of every call is `production/scene-list/cleanup-brief.md`; the reasons are `production/scene-list/why-nov29.md`; the record of all four rounds is `production/scene-list/review-notes-nov25.md`. Next: the list's own outline readers, then his sign-off on Pass 1. **No production past Ch4 starts until the author approves this.**"),
    ("The third revision added 20.1a, 34.1a, 42.5a, 43.3a, 44.1a and 44.2a, and left gaps at 24.6, 27.3, 29.1, 35.4 and 41.3.",
     "The third revision added 20.1a, 34.1a, 42.5a, 43.3a, 44.1a and 44.2a, and left gaps at 24.6, 27.3, 29.1, 35.4 and 41.3. The fourth added 21.2a, 25.6–25.10, 27.1a, 28.4a, 29.6, 30.8–30.10, 31.6a, 37.1a, 37.1b, 38.6, 42.2a and 44.5a, and left gaps at 26.4, 27.2, 27.4, 28.3, 35.5, 35.7, 35.8 and 37.2–37.4."),
    ("(3) from the end of the kiss night (once she deletes her unsent message, 18.6) until the girls' talk (Ch37) Natsuki is shown from outside only, what she does and not what she thinks, so that talk isn't a cheat, and those scenes are marked nobody's head;",
     "(3) Natsuki's head stays open all the way through, and when we are in it the reader knows what she knows: before Kyoto that is nothing she can name, and from the Kyoto night (25.8) it is who she was (the old rule, outside only from the kiss night to Ch37, is gone);"),
    ("and Kazuo (the night of the fight, 17.8);", "and Kazuo (the night of the fight, 17.8; the bend, 42.2a);"),
    ("(the house while he is sick, 6.6; the two mothers, 20.1a; her waking, 34.1a).", "(the house while he is sick, 6.6; the two mothers, 20.1a; the Kyoto night before we know whose it is, 25.6–25.7)."),
    ("and color comes only inside the recall (the wedding and the death).", "and color comes only for the wedding (the mirror in Kyoto, 25.7, and the recall) and the death."),
    ("- **The fairy** is in the story at three levels: drawn and talking, but with her face held back, in Nanoha's childhood memories; a light that lives in Nanoha's room and window scenes from Ch8 until the bloom; whole and talking after it, and visible to all five from January.",
     "- **Nanoha's friend** is in the story at three levels: drawn and talking, but with her face held back, in Nanoha's childhood memories; a light that lives in Nanoha's room and window scenes from Ch8 until the bloom, and never answers; and from the bloom a face and a voice, for Nanoha alone. The others see a light at most. Nobody in the story calls her a fairy; the cast lines here still list her as Fairy."),
    ("- **\"Your call\"** under a scene is a question only the author can answer. Open items in canon are proposed here, never settled.",
     "- **\"Your call\"** under a scene is a question only the author can answer. Open items in canon are proposed here, never settled. In this revision it marks only what is new since the audit page: three scenes, and the form (44.6), which is open by his choice."),
    ("and the family starts to come back.\n", "and the family starts, slowly, to come back.\n"),
    ("The in-between. Banned from matches, Kōhei learns form from Takatsuki, hears from Kazuo what his father regretted, and learns to let his mother carry things, and for five weeks he has real feelings for both girls: Natsuki at her best at the regionals he didn't reach, Nanoha at the windows, both of them in Kyoto. At the cultural festival Nanoha stops waiting and he chooses her. Natsuki learns she is meant to leave in April and tells no one here. Then they date, visibly and happily, while bad news comes down from the hills and the dreams close in. In mid-December the hill road closes on Akane and Takatsuki, and Nanoha follows her light into the trees and gets them out: a scare nobody can explain, two weeks before the tree blooms in the snow.",
     "The in-between. Banned from matches, Kōhei learns form from Takatsuki, hears from Kazuo what his father regretted, and for five weeks he has real feelings for both girls: Natsuki at her best at the regionals he didn't reach, Nanoha at the windows, both of them in Kyoto. In Kyoto Natsuki dreams who she was, and the reader learns it with her. She decides not to use it, asks him as herself, and loses: at the cultural festival he chooses Nanoha, and says why. Natsuki learns she is meant to leave in April, tells no one here, and starts reading the town's old records. The two of them date, visibly and happily, while bad news comes down from the hills and his dreams of her close in. In early December Natsuki tells the two of them who she was. Three days later the wolf comes for Takatsuki on the hill road, and backs away from Kōhei and a drawn sword. Christmas stops their first kiss, and the tree blooms in the snow."),
    ("It opens with the old life, whole, dreamed by both of them the night of the bloom, and the dream explains what was on the hill road in December. The past is settled first: Kōhei and Natsuki grieve that life and say goodbye to it; he goes to Nanoha in real doubt and comes back to her by choice, with their first real kiss. Then the missing woman is found dead, Nanoha's friend tells all five what she knows, and the girls have it out. For about eight weeks the five know what is out there while the adults search real roads: two more deaths, the caretaker family's old job, what Nanoha can do and what it may cost her. The plan is gone in seconds. They live because nobody fights alone, and every one of them pays.",
     "It opens with the rest of the old life, dreamed by both of them the night of the bloom: the love from his side, the wolf, his death, the promise. The past is settled first: Kōhei and Natsuki grieve that life and say goodbye to it; he tells Nanoha what he remembers, she offers him the way out, and he stays. It is grief, not a second choice. Then the missing woman is found dead, and Natsuki, with nobody to tell, gets Nanoha. For about eight weeks the five know what is out there while the adults search real roads and find nothing: two more deaths, a first kiss on Valentine's, what Nanoha can do and what it may cost her. Kōhei asks Kazuo, who doesn't believe a word and drives them anyway. The plan is gone in seconds. They live because nobody fights alone, and every one of them pays."),
    ("a girl who can no longer see what she used to, a town that will never know.", "a lock of white hair on a girl who can no longer see what she used to, and a town that will never know, apart from one grandfather and one father."),
    ("*When: the night of the bloom, and long ago · Whose: shared · Closeness: strong · Cast: K, Nt · Uncanny: The past life, in full, dreamed by both of them*",
     "*When: the night of the bloom, and long ago · Whose: shared · Closeness: strong · Cast: K, Nt · Uncanny: The old life to its end, dreamed by both of them*"),
    ("**Changes:** The reader gets the whole old life and exactly how it ended, and December is explained; everything after is dread, not mystery.",
     "**Changes:** The reader gets the love from his side, the wolf, his death and the promise, and December is explained; everything after is dread, not mystery."),
    ("*When: much later · Whose: Natsuki · Closeness: none · Cast: Nt, Fairy · Uncanny: Natsuki: the fairy comes out to her*",
     "*When: much later · Whose: Natsuki · Closeness: none · Cast: Nt, Fairy · Uncanny: Natsuki: Nanoha's friend comes out to her*"),
]

QUESTIONS_OLD_START = "- **Q14.** Still open from Nov 27"

WHAT_CHANGED = """## What changed in this revision
- **No renumbering.** Added: Natsuki's head before Kyoto (21.2a); the Kyoto night (25.6–25.10); the night before the festival (27.1a); her research (28.4a, 29.6, 30.8); the telling (30.9, 30.10); the headlight (31.6a); her chapter (37.1a, 37.1b); the shed (38.6); Kazuo at the bend (42.2a); asking twice (44.5a). Cut or moved, leaving gaps: the hood dream, now 25.10 (26.4); the stage and the speech (27.2, 27.4); Yuzu in November (28.3); "I thought it was you," now in 30.10 (35.5); "Sure" and "What it costs," now on Valentine's (35.7, 35.8); the girls' accounting (37.2–37.4).
- **Natsuki learns who she was in Kyoto, and the reader learns it with her** (25.6–25.8). Her head never closes (18.6, 23.2, 27.5, 28.4, 32.4, 34.1a, Ch37). She decides not to use it, asks him as herself (26.1) and loses on the roof (27.5).
- **No pact between the girls.** Nanoha sees her wake and doesn't press (25.9); on the second night each tells the other what she did that day (26.3).
- **The festival has no speech.** He decides the night before, unnamed (27.1a), tells Natsuki first, and asks Nanoha and says why (27.6). Rika's stage story is gone (12.5).
- **Two reveals.** Natsuki reads the town's old records, finds a rōnin who died young under the tree, and tells Kōhei and Nanoha together in early December (30.8–30.10). The bloom then gives the love from his side, the wolf, his death and the promise (the recall, shorter on the wedding and the year).
- **The hill road is rebuilt** (Ch31): the wolf comes for Takatsuki and his shinai shatters; Kōhei faces it with the long sword and it backs away; Natsuki arrives after. Chapter 0's ending matches it (P.0). Takatsuki and Akane learn who the two were the next day (31.9).
- **The Christmas kiss stays stopped,** and he tells Nanoha why (32.3, 32.5). After the bloom it is grief, not a second choice (Ch34–35): he says his part at the boulder (34.4), she offers him the way out and he doesn't take it (35.6). **Their first kiss is on Valentine's** (39.1).
- **Ch37 is Natsuki's chapter** now ("The Long Way Home"): grief with nobody to tell, and Nanoha coming to her. Mine, and marked for you.
- **The adults are asked.** The adults' own search finds nothing (31.8, 36.3, 38.4); Genji is told and believes (38.2); Kōhei tells Kazuo all of it except the motorcycle (38.6); Kazuo drives them up, loses them at the bend (42.2a), and is waiting where the road lets out, beside Genji's lamp (42.3, 43.6). The stray-dog story is his to tell. Kazuo's skepticism is planted from Ch3 (3.6, 15.3, 16.2, 24.5, 33.3).
- **No lamp rule.** What finds the wolf's road and gets people out is Nanoha. The lamp is a custom only (4.3, 16.2, 38.2), and it pays off as Genji's light at the road's end. Why her father stays out is a choice, said once (40.1).
- **What it costs.** Nanoha's gift is latent and feared (the tell: she won't touch the tree, 3.4 to 44.2; the leaks, 10.4 and 19.3; first small use, 31.6; the cold, 39.4; the exposition, 41.1). In the fight: warm and easy, then the cold, and a lock of her hair goes white (42.6). Her recovery takes weeks (44.1). Her friend is hers alone, and tells her what she knows at New Year (33.4, 35.2, 36.2). Takatsuki's leg gets its scene, and the confession lands there, from Akane's side (44.3). Natsuki's parents don't say yes at once (44.5, 44.5a).
- **The proverb** is Ishida's, at the Kyoto shrine wedding (25.5); the dying vow is plain (R.7); "the promise" in 44.5 is named.
- **Setup and dread:** the boulder from Ch1 (1.8, 3.4, 21.1, 30.8); Classics and old inscriptions (4.1, 16.4, 16.5, 25.2); the Kyoto trip announced in September (19.2, 22.6); town customs (3.1, 4.3) and a near-miss each season (5.6, 16.2); Chapter 0's mirror in the daylight backgrounds (1.1); her light turned toward the hills (15.5, 28.6); three waking matches for him between Kyoto and the telling (28.7, 29.2, 30.2).
- **Slowed:** his mother's recovery, the same steps over five months (20.2, 21.6, 22.4, 22.5, 29.3, 41.4).
- **Yuzu** has one chapter and bows out herself (12.4).
- **Summer isn't cut,** and neither fever is changed yet: his, in Ch6, changes in Pass 2 (yours).
- **Titles:** Ch35 is "Three Days" and Ch37 "The Long Way Home" [P].
- **Still yours:** what he writes on the form (44.6); the preparing sequence (42.1); how long the recall runs. New to you in this revision: where her memory stops (25.8), Ch37 (37.1), and how Akane's confession lands (44.3)."""

MAP_SUBS = [
    ("**Akane and Takatsuki** end with no confession; he asks Kōhei's permission in Ch39 and she isn't told.",
     "**Akane and Takatsuki:** he asks Kōhei's permission in Ch39 and she isn't told; their confession lands in Ch44, from her side, in the scene that sits with his leg."),
    ("she is whole and talking from the night of the bloom (33.4), has a reunion scene in Ch35, and all five can see her from January.",
     "she has a face and a voice from the night of the bloom (33.4), for Nanoha alone, and tells her what she knows at their reunion (35.2). Nobody else ever sees more than a light, until the epilogue."),
    ("- **The first kiss** is an almost-kiss at Christmas (Ch32) and a real one when he chooses Nanoha again (Ch35).",
     "- **The first kiss** is stopped at Christmas (Ch32), and he tells her why; it is given on Valentine's (39.1). After the bloom there is no second choice: it is grief, and he stays."),
    ("- **Natsuki** learns in November that her father's next posting starts in April, and tells only Chie; the night before the fight Nanoha tells her to stay; in Ch44 she asks her parents and stays, and Nanoha puts her in a photograph. The epilogue is at the old grave, not the tree.",
     "- **Natsuki** learns who she was in a dream in Kyoto (Ch25), and the reader learns it with her; her head is open all the way through. She decides not to use it, asks him as herself, and loses at the festival. In November she learns her father's next posting starts in April, tells only Chie, and starts reading the town's old records. In early December she tells Kōhei and Nanoha who she was, together, before the hill road. The night before the fight Nanoha tells her to stay; in Ch44 she asks her parents twice and stays, and Nanoha puts her in a photograph. Ch37 is her chapter. The epilogue is at the old grave, not the tree."),
    ("- **The wolf's first appearance is mid-December (Ch31),** as a scare: it follows and stares, nobody is hurt, and the adults hear it was one of Akane's spells. Natsuki isn't there and is told the next day; Kōhei then tells the five his dread dreams. The escort starts in November. The hiker is in October.",
     "- **The wolf's first appearance is about December 10 (Ch31):** it comes for Takatsuki and his shinai shatters; Kōhei faces it with the long sword and it backs away. Natsuki is called on the way and arrives after. The adults hear it was a stray dog and one of Akane's spells, and start patrols. The next day the five share everything, who the two were included, and Kōhei tells his dread dreams. The escort starts in November. The hiker is in October."),
    ("- **January:** grief; he tells Nanoha; he chooses; then the body is found, the fairy tells all five what she knows, and the girls talk (Ch37, after Ch36).",
     "- **January:** grief; he tells Nanoha what the bloom gave him, and stays; her friend tells her what she knows; then the body is found, Nanoha brings that to the five, and Natsuki's chapter follows (Ch37)."),
    ("- **The adults know nothing,** before or after. The story the five tell is a stray dog; Kazuo asks once and lets it go. Kōhei never learns that Nanoha knew it could kill her: that stays between the girls.",
     "- **The adults are asked.** Their own search finds nothing; Genji is told and believes; Kōhei tells Kazuo all of it except the motorcycle, and Kazuo, who doesn't believe a word, drives them up and waits where the road lets out. The stray-dog story is his to tell. Kōhei never learns that Nanoha knew it could kill her: that stays between the girls."),
    ("- **The stage memory** (Ch27) has no scene; it is told at the summer sleepover (12.5).",
     "- **The festival** (Ch27) has no speech and no stage memory. He decides the night before, tells Natsuki first, and asks Nanoha."),
    ("- **Dreams** now fall in Ch1, 6, 8, 10, 15, 19, 22, 26, 28 and 30; he tells the five the dread ones after Ch31.",
     "- **Dreams** now fall in Ch1, 6, 8, 10, 15, 19, 22, 25, 28 and 30, and come more often after Kyoto; he tells the two girls about the dreams of her in early December, and the five about the dread ones after Ch31."),
    ("- **One uncanny owner per chapter** holds through Part 3 and may bend after it (the author, Nov 25).",
     "- **One uncanny owner per chapter** holds through Part 3 and may bend after it (the author, Nov 25). The town's customs don't count as an owner. The 50-50 rule and one clue per girl are dropped (Nov 29)."),
    ("Costs: Takatsuki's leg, Natsuki's face, Kōhei's shoulder, Nanoha's gift.",
     "Costs: Takatsuki's leg, Natsuki's face, Kōhei's shoulder, Nanoha's gift, a lock of her hair gone white and weeks of recovery. There is no lamp in the fight: the lamp is a custom, and Genji keeps his lit at the road's end."),
]


def main(path):
    text = open(path, encoding="utf-8").read()
    for old, new in TEXT:
        if text.count(old) != 1:
            sys.exit(f"text edit: expected one of {old[:60]!r}, found {text.count(old)}")
        text = text.replace(old, new)
    # the whole-story questions: Q14 is closed
    a = text.index(QUESTIONS_OLD_START)
    b = text.index("\n", a)
    text = text[:a] + "None open. Q14 (whether Natsuki's knowing is hidden from the reader) closed on Nov 28–29: she learns in Kyoto, and the reader learns it with her." + text[b:]
    # what changed
    a = text.index("## What changed in this revision")
    b = text.index("## Changes from the chapter map")
    text = text[:a] + WHAT_CHANGED + "\n\n" + text[b:]
    for old, new in MAP_SUBS:
        if text.count(old) != 1:
            sys.exit(f"map edit: expected one of {old[:60]!r}, found {text.count(old)}")
        text = text.replace(old, new)

    lines = text.split("\n")
    out, seen, chap, i = [], set(), None, 0
    chap_done = {k: 0 for k in CHAPTER}
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^### Ch (\d+) ", line)
        if line.startswith("### "):
            chap = m.group(1) if m else None
        if chap in CHAPTER and (line.startswith("### ") or line.startswith("*When:") or line.startswith("**Changes:**")):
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
            if e.get("call"):
                subs = [s for s in subs if "*Your call:*" not in s]
                subs.append("  - *Your call:* " + e["call"])
            add_tag(tags, "Rev")
            subs.insert(0, "  - *Changed:* " + e["changed"])
        out.append(f"- **{sid} {title}.** {body} *({' · '.join(tags)})*")
        out.extend(subs)
        if sid in NEW:
            seen.add("new:" + sid)
            for new_line, changed, call in NEW[sid]:
                if not SCENE.match(new_line):
                    sys.exit(f"new scene after {sid} is not in shape: {new_line[:50]}")
                out.append(new_line)
                out.append("  - *Changed:* " + changed)
                if call:
                    out.append("  - *Your call:* " + call)
    missing = [k for k in list(E) + list(CUT) if k not in seen] + [k for k in NEW if "new:" + k not in seen]
    if missing:
        sys.exit(f"not found: {missing}")
    short = [k for k, v in chap_done.items() if v != len(CHAPTER[k])]
    if short:
        sys.exit(f"chapter edits not all applied: {short}")
    open(path, "w", encoding="utf-8").write("\n".join(out))
    print(f"edited {len(E)}, added {sum(len(v) for v in NEW.values())}, cut {len(CUT)}")


if __name__ == "__main__":
    main(sys.argv[1])
