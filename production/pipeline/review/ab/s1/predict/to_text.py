"""Turn a compiled A/B version (site/v/<id>.json) into the plain reading text the predictors get."""
import json, re, sys

BG = {"bg_bridge_dusk": "bridge, dusk", "bg_houses_night_lit": "the two houses at night; an upstairs window across the gap lights up",
      "bg_restaurant_night": "family restaurant, night", "bg_houses_night": "houses at night",
      "bg_fujisawa_kitchen": "the Fujisawa kitchen, daytime",
      "bg_shrine_tree_day": "the great cherry tree on the hill, with a big flat boulder below it"}


def text(j):
    full = j.get("speakers_full", {})
    short = j.get("speakers", {})
    out, shown = [], set()
    for c in j["script"]:
        t = c.get("t")
        if t == "bg":
            out.append(f"[Background: {BG.get(c['name'], c['name'])}]")
        elif t == "cg":
            out.append("[Illustration ends]" if c.get("name") in (None, "-") else f"[Full-screen illustration: {c['name']}]")
        elif t == "show" and c.get("pos"):
            out.append(f"[{c['who'].capitalize()} appears on screen]")
        elif t == "mode" and c.get("mode") == "interlude":
            out.append(f"[{c.get('label') or 'Interlude'}]")
        elif t == "nar":
            out.append(strip(c["text"]))
        elif t == "say":
            who = c["who"]
            name = (full.get(who) if c.get("full") else short.get(who)) or short.get(who) or who.capitalize()
            out.append(f"{name}: {strip(c['text'])}")
    return "\n".join(out) + "\n"


def strip(s):
    return re.sub(r"\{([^|}]+)\|([^|}]+)(\|[^}]*)?\}", r"\1 (\2)", s)


if __name__ == "__main__":
    sys.stdout.write(text(json.load(open(sys.argv[1]))))
