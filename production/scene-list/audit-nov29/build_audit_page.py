#!/usr/bin/env python3
"""Build the audit review page: the scene list of record with the audit's proposed changes laid over it.

    python3 production/scene-list/audit-nov29/build_audit_page.py story/scene-list.md \
        production/scene-list/audit-nov29/items.txt production/scene-list/build/audit-nov29/index.html

It reads the scene list with build_page.py's parser, lays items.txt over it (changes, new scenes,
cuts, moves, questions), and writes one HTML file from ../page-template.html with the few edits
listed in PATCHES below. Nothing is written to the scene list.

Notes come back as on the other review pages: one document per item in the page's database,
notes/<id> with mark, note and at. On a change, the marks mean ok (stored as keep), change, and no
(stored as cut). IDs are scene IDs, chN, partN, C1..C9 and overall.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build_page as bp  # noqa: E402

KEY = "audit-nov29"
TITLE = "Ōzakura scene list: the Nov 29 audit"


def read_items(path):
    items, chapter_notes, parts, calls, left = [], {}, {}, [], []
    cur = None
    want_text = False
    for n, raw in enumerate(Path(path).read_text(encoding="utf-8").split("\n"), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            want_text = False if not line else want_text
            continue
        if want_text:
            cur["text"] = line
            want_text = False
            continue
        head, _, rest = line.partition(" ")
        if head in ("@", "x", "m"):
            sid, src = [x.strip() for x in rest.split("|")]
            cur = {"id": sid, "kind": {"@": "change", "x": "cut", "m": "moved"}[head], "src": src, "text": ""}
            items.append(cur)
            want_text = True
        elif head == "+":
            where, src, tags, title = [x.strip() for x in rest.split("|")]
            sid, _, anchor = where.partition(" after ")
            cur = {"id": sid.strip(), "kind": "new", "after": anchor.strip(), "src": src, "tags": tags, "title": title, "text": ""}
            items.append(cur)
            want_text = True
        elif head == "?":
            qid, q = [x.strip() for x in rest.split("|", 1)]
            cur["qid"], cur["call"] = qid, q
        elif head == ">":
            cur["lean"] = rest.strip()
        elif head == "=":
            cid, note = [x.strip() for x in rest.split("|", 1)]
            chapter_notes[cid] = note
        elif head == "part":
            num, text = [x.strip() for x in rest.split("|", 1)]
            parts["part" + num] = text
        elif head == "C":
            cid, title, text = [x.strip() for x in rest.split("|", 2)]
            calls.append({"id": cid, "title": title, "text": text, "rec": ""})
        elif head == "L":
            left.append(rest.strip())
        else:
            raise SystemExit(f"items line {n}: not in shape: {line[:60]}")
    for it in items:
        if not it["text"]:
            raise SystemExit(f"item {it['id']}: no text")
    return items, chapter_notes, parts, calls, left


def overlay(data, items, chapter_notes, part_notes):
    where = {}
    for p in data["parts"]:
        for c in p["chapters"]:
            for s in c["scenes"]:
                where[s["id"]] = c
                s["tags"] = [t for t in s["tags"] if t != "Rev"]
                s["changed"] = s["flag"] = s["call"] = ""
    problems = []
    for it in items:
        audit = {"kind": it["kind"], "src": it["src"], "text": it["text"]}
        if it["kind"] == "new":
            if it["id"] in where:
                problems.append(f"{it['id']}: new scene, but the ID exists")
                continue
            chap = where.get(it["after"])
            if chap is None:
                problems.append(f"{it['id']}: anchor {it['after']} not found")
                continue
            tags = [t.strip() for t in it["tags"].split("·") if t.strip()]
            head = next((t[5:] for t in tags if t.startswith("head:")), "")
            rest = [t for t in tags if not t.startswith("head:")]
            scene = {"id": it["id"], "title": it["title"], "line": it["text"], "tags": rest, "head": head,
                     "shown": bp.shown(tags), "call": "", "changed": "", "flag": "", "audit": audit}
            at = [s["id"] for s in chap["scenes"]].index(it["after"])
            chap["scenes"].insert(at + 1, scene)
            where[it["id"]] = chap
        else:
            chap = where.get(it["id"])
            if chap is None:
                problems.append(f"{it['id']}: not in the scene list")
                continue
            scene = next(s for s in chap["scenes"] if s["id"] == it["id"])
            if "audit" in scene:
                problems.append(f"{it['id']}: two items")
            scene["audit"] = audit
        if it.get("call"):
            scene["call"], scene["qid"], scene["lean"] = it["call"], it["qid"], it.get("lean", "")
    ids = {c["id"] for p in data["parts"] for c in p["chapters"]}
    for cid in chapter_notes:
        if cid not in ids:
            problems.append(f"chapter note for {cid}: no such chapter")
    for p in data["parts"]:
        p["paras"] = [part_notes[p["id"]]] if p["id"] in part_notes else []
        for c in p["chapters"]:
            c["audit"] = chapter_notes.get(c["id"], "")
            if not c["audit"] and not any("audit" in s for s in c["scenes"]):
                problems.append(f"{c['label']}: no items and no chapter note")
    return problems


CSS = """
.prop{grid-column:2;margin:0;padding:8px 10px;border-left:4px solid var(--accent);background:var(--paper);border-radius:0 8px 8px 0}
.prop b{color:var(--accent)}
.chip.dchip{border-color:var(--keep);color:var(--keep);font-weight:600}
.chip.kcut{background:var(--cut);border-color:var(--cut);color:#fff;font-weight:600}
.chip.kmove{border-color:var(--change);color:var(--change);font-weight:600}
.scene.iscut .txt{opacity:.6}
.call.lean{background:transparent;border:1px solid var(--accent-soft)}
.qintro{margin:0;max-width:68ch;color:var(--soft)}
@media (max-width:480px){ .prop{grid-column:1} }
"""

SCENE_ROW = r"""function sceneRow(s){
  var a = s.audit, row = el('div', 'scene'); row.id = 's-' + s.id.replace(/\./g, '-');
  if(a) row.className += ' changed';
  if(a && a.kind === 'cut') row.className += ' iscut';
  if(s.call) row.className += ' needsyou';
  row.appendChild(el('div', 'id', s.id));
  var p = el('p', 'txt'); p.appendChild(el('b', null, s.title + '. ')); p.appendChild(document.createTextNode(s.line)); row.appendChild(p);
  var box = el('div', 'chips');
  if(a){
    var kinds = {'new':['new scene','chip rev'], 'cut':['cut','chip kcut'], 'moved':['moved','chip kmove']};
    if(kinds[a.kind]) box.appendChild(el('span', kinds[a.kind][1], kinds[a.kind][0]));
    if(a.src.indexOf('D') >= 0) box.appendChild(el('span', 'chip dchip', 'your call'));
    if(a.src.indexOf('L') >= 0) box.appendChild(el('span', 'chip dchip', 'your lean'));
    if(a.src.indexOf('P') >= 0) box.appendChild(el('span', 'chip new', 'mine [P]'));
  }
  if(s.head){
    box.appendChild(el('span', 'chip pov' + (s.head === 'K' ? '' : ' other'), headText(s.head)));
    box.appendChild(el('span', 'chip shown', s.shown || 'sprites'));
  }
  if(box.childNodes.length) row.appendChild(box);
  if(a && a.kind !== 'new'){
    var g = el('p', 'prop');
    g.appendChild(el('b', null, a.kind === 'cut' ? 'Cut: ' : a.kind === 'moved' ? 'Moved: ' : 'Change: '));
    g.appendChild(document.createTextNode(a.text)); row.appendChild(g);
  }
  if(s.call){
    var c = el('p', 'call'); c.appendChild(el('b', null, 'Your call (' + s.qid + '): ')); c.appendChild(document.createTextNode(s.call)); row.appendChild(c);
    if(s.lean){ var l = el('p', 'call lean'); l.appendChild(el('b', null, 'What I’d do: ')); l.appendChild(document.createTextNode(s.lean)); row.appendChild(l); }
  }
  var r = el('div', 'react'); r.appendChild(markButtons(s.id)); r.appendChild(noteBox(s.id, s.call ? 'Your answer' : 'Note'));
  row.appendChild(r);
  return row;
}
"""

CHAPTER_BLOCK = r"""function chapterBlock(ch){
  var d = el('details', 'ch'); d.open = true; d.id = ch.id;
  var sum = el('summary');
  sum.appendChild(el('span', 'num', ch.label));
  sum.appendChild(el('span', 'ttl', ch.title));
  if(ch.when) sum.appendChild(el('span', 'when', ch.when));
  var t = el('span', 'tally', ''); sum.appendChild(t); d.appendChild(sum);
  var nch = ch.scenes.filter(function(s){ return s.audit; }).length;
  tallies.push(function(){
    var m = 0, n = 0;
    ch.scenes.forEach(function(s){ var v = entry(s.id); if(v.mark) m++; if(v.note) n++; });
    t.textContent = (nch ? nch + (nch === 1 ? ' change' : ' changes') : 'no changes') + (m ? ' · ' + m + ' marked' : '') + (n ? ' · ' + n + (n === 1 ? ' note' : ' notes') : '');
  });
  var body = el('div', 'chbody');
  if(ch.audit){ var c = el('p', 'changes'); c.appendChild(el('b', null, 'This pass: ')); c.appendChild(document.createTextNode(ch.audit)); body.appendChild(c); }
  ch.scenes.forEach(function(s){ body.appendChild(sceneRow(s)); });
  var w = el('div', 'wide'); var lab = el('label', null, 'About ' + ch.label + ' as a whole'); lab.htmlFor = 'note-' + ch.id;
  w.appendChild(lab); w.appendChild(noteBox(ch.id, 'Note on the whole chapter')); body.appendChild(w);
  d.appendChild(body);
  return d;
}

"""


def between(text, start, end):
    a = text.index(start)
    b = text.index(end, a)
    return a, b


def patch(template):
    t = template

    def sub(old, new, count=1):
        nonlocal t
        if t.count(old) != count:
            raise SystemExit(f"template patch: expected {count} of {old[:50]!r}, found {t.count(old)}")
        t = t.replace(old, new)

    sub("</style>", CSS + "</style>")
    # the set of audit rows, for the mark labels and the export
    sub("var FIVE = ['Kōhei','Nanoha','Natsuki','Takatsuki','Akane'];",
        "var FIVE = ['Kōhei','Nanoha','Natsuki','Takatsuki','Akane'];\n"
        "var AUDIT = {};\n"
        "DATA.parts.forEach(function(p){ p.chapters.forEach(function(c){ c.scenes.forEach(function(s){ if(s.audit) AUDIT[s.id] = true; }); }); });\n"
        "function markWord(id, m){ if(!AUDIT[id]) return m; return m === 'keep' ? 'ok' : m === 'cut' ? 'no' : m; }")
    sub("var kinds = [['keep','Keep'],['change','Change'],['cut','Cut']], btns = [];",
        "var kinds = AUDIT[id] ? [['keep','OK'],['change','Change'],['cut','No']] : [['keep','Keep'],['change','Change'],['cut','Cut']], btns = [];")
    # scene rows and chapter blocks
    a, b = between(t, "function sceneRow(s){", "function chapterBlock(ch){")
    t = t[:a] + SCENE_ROW + t[b:]
    a, b = between(t, "function chapterBlock(ch){", "function td(text, cls){")
    t = t[:a] + CHAPTER_BLOCK + t[b:]
    # the how-to box
    a, b = between(t, "  ['Tap Keep, Change or Cut on any scene.", "  main.appendChild(how);")
    t = t[:a] + "  (DATA.how || []).forEach(function(x){ how.appendChild(el('p', null, x)); });\n" + t[b:]
    sub("wc.appendChild(el('summary', null, 'What changed in this revision'));",
        "wc.appendChild(el('summary', null, 'Left for Pass 2, and the other docs'));")
    # the questions for him go to the top, in number order, and don't change the filter
    a, b = between(t, "  var calls = [];", "  var flags = [];")
    block = t[a:b]
    t = t[:a] + t[b:]
    block = block.replace("if(calls.length > 1){", "calls.sort(function(x, y){ return parseInt(x.qid.slice(1), 10) - parseInt(y.qid.slice(1), 10); });\n  if(calls.length > 1){")
    block = block.replace("var hc = el('h2', null, 'Every scene that needs your call'); hc.id = 'calls'; main.appendChild(hc); jumpTo('Your calls', 'calls');",
                          "var hc = el('h2', null, 'Needs you: ' + calls.length + ' questions'); hc.id = 'calls'; main.appendChild(hc);\n"
                          "    main.appendChild(el('p', 'qintro', DATA.qintro || ''));")
    block = block.replace("a.addEventListener('click', function(){ setFilter(0); var x", "a.addEventListener('click', function(){ var x")
    block = block.replace("r.appendChild(td(s.call));", "r.appendChild(td(s.qid + '. ' + s.call));")
    for needle in ("calls.sort(", "Needs you: ", "function(){ var x", "s.qid + '. ' + s.call"):
        if needle not in block:
            raise SystemExit(f"template patch: the calls block did not take {needle!r}")
    anchor = "  DATA.parts.forEach(function(p){\n    var sec = el('section', 'part'); sec.id = p.id;"
    sub(anchor, block + anchor)
    # the thread's own calls, with a note field each
    sub("var h = el('h2', null, 'Whole-story questions'); h.id = 'questions'; main.appendChild(h); jumpTo('Questions', 'questions');",
        "var h = el('h2', null, 'Calls I’d make myself'); h.id = 'questions'; main.appendChild(h); jumpTo('My calls', 'questions');\n"
        "    main.appendChild(el('p', 'qintro', 'Say so in the note if you disagree with any.'));")
    sub("p.appendChild(el('span', 'id', q.id + '. ')); p.appendChild(document.createTextNode(q.text));",
        "p.appendChild(el('span', 'id', q.id + '. ')); p.appendChild(el('b', null, q.title + '. ')); p.appendChild(document.createTextNode(q.text));")
    sub("box.appendChild(noteBox(q.id, 'Your answer'));", "box.appendChild(noteBox(q.id, 'Disagree? Say so here'));")
    sub("  tableSection(main);\n", "")
    sub("lab = el('label', null, 'Anything else, about the whole story');", "lab = el('label', null, 'Anything else, about the audit as a whole');")
    # export wording
    sub("(v.mark ? ' [' + v.mark + ']' : '')", "(v.mark ? ' [' + markWord(id, v.mark) + ']' : '')")
    sub("out.push('', 'Keep: ' + kept.join(', '));", "out.push('', 'OK or keep: ' + kept.join(', '));")
    # the Show button: changes first
    sub("var FILTERS = [['Show: everything', null], ['Show: needs you', 'needsyou'], ['Show: changed', 'changed'], ['Show: not Kōhei’s head', 'nonk'], ['Show: flagged', 'flagged']];",
        "var FILTERS = [['Showing: changes only', 'changed'], ['Showing: needs you', 'needsyou'], ['Showing: every scene', null]];")
    sub("if(!(available(1) || available(2) || available(3))) return;", "if(!available(0)) return;")
    sub("filterBtn.setAttribute('aria-pressed', i ? 'true' : 'false');", "filterBtn.setAttribute('aria-pressed', FILTERS[i][1] ? 'true' : 'false');")
    sub("loadLocal(); build(); initFilter(); paintAll(); setStatus(); initStore();",
        "loadLocal(); build(); initFilter(); setFilter(0); paintAll(); setStatus(); initStore();")
    return t


def main(argv):
    if len(argv) != 4:
        print(__doc__)
        return 2
    src, items_path, dst = Path(argv[1]), Path(argv[2]), Path(argv[3])
    data, problems = bp.parse(src.read_text(encoding="utf-8"))
    items, chapter_notes, part_notes, calls, left = read_items(items_path)
    problems += overlay(data, items, chapter_notes, part_notes)
    scenes = [s for p in data["parts"] for c in p["chapters"] for s in c["scenes"]]
    kinds = {}
    for s in scenes:
        if "audit" in s:
            kinds[s["audit"]["kind"]] = kinds.get(s["audit"]["kind"], 0) + 1
    qs = sorted((s["qid"] for s in scenes if s.get("call")), key=lambda q: int(q[1:]))
    if qs != [f"Q{i}" for i in range(1, len(qs) + 1)]:
        problems.append(f"questions are not Q1..Qn: {qs}")
    data.update({
        "title": TITLE, "short": "Ōzakura audit", "key": KEY, "heads": bp.HEADS, "head_order": bp.HEAD_ORDER,
        "lede": (f"Nothing here is applied. This is the scene list of record with every change the clean-up pass would make, "
                 f"in its scene: {kinds.get('new', 0)} new scenes, {kinds.get('cut', 0) + kinds.get('moved', 0)} cut or moved, "
                 f"{kinds.get('change', 0)} changed, and {len(qs)} questions for you."),
        "how": [
            "The page opens on the changes only. The Showing button in the top bar switches to the questions that need you, or to every scene.",
            "On a change, tap OK, Change or No. Tap a note field and use the mic on your keyboard to dictate. Everything saves as you go; Copy notes is the backup if saving fails.",
            "A green tag is a call you already made, placed in its scene. A pink tag is mine, provisional. A pink box is a question for you, with what I’d do under it.",
            "When you’re done, tell the thread. Nothing is applied until you say go.",
        ],
        "qintro": "The first three are real story questions. The rest are quick: where you say nothing I’d go with what I’d do, and mark the scene for you on the next page.",
        "questions": calls,
        "changes": left,
    })
    template = (HERE.parent / "page-template.html").read_text(encoding="utf-8")
    html = patch(template)
    blob = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    html = html.replace("__TITLE__", TITLE).replace("__DATA__", blob)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(html, encoding="utf-8")
    print(f"{len(scenes)} scenes on the page; items: {kinds}; questions: {len(qs)}; own calls: {len(calls)}; {len(html) // 1024} KB")
    for p in problems:
        print("PROBLEM:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
