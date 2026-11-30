"""Map a judge's or confusion reader's line references to the build's real line IDs by quote (Nov 29).

Run 1's first judges on b1 and b2 read views without IDs (judge_view.py's marker didn't survive the older
reader_view.py) and cited file line numbers or made-up c1_NNNN numbers. This finds each quoted line in the build's
judge view and writes the real IDs into "ids", keeping what the check wrote in "ids_as_written".

Usage: python3 normalize_ids.py VIEW_DIR REPORT.json [...]   (rewrites each report in place; reports what it changed)
"""
import json, os, re, sys, unicodedata


def norm(s):
    s = unicodedata.normalize("NFKC", s).lower().replace("’", "'").replace("“", '"').replace("”", '"').replace("…", "...")
    return re.sub(r"[^a-z0-9']+", " ", s).strip()


def load_view(d):
    lines = []
    for f in sorted(os.listdir(d)):
        for l in open(os.path.join(d, f), encoding="utf-8"):
            m = re.match(r"^((?:p|c\d+)_\d{4}[a-z]?) \| (.*)$", l.rstrip("\n"))
            if m:
                lines.append((m.group(1), norm(m.group(2))))
    return lines


def find(lines, quote):
    parts = [norm(q) for q in re.split(r"\s*(?:/|\.\.\.|…|\n)\s*", quote) if len(norm(q)) >= 12] or [norm(quote)]
    ids = []
    for p in parts:
        for lid, text in lines:
            if p and p in text and lid not in ids:
                ids.append(lid); break
    return ids


def main():
    view = load_view(sys.argv[1])
    for path in sys.argv[2:]:
        data = json.load(open(path, encoding="utf-8"))
        rows = data if isinstance(data, list) else [r for k in ("findings", "jokes", "keep") for r in data.get(k, [])]
        changed = unmatched = 0
        for r in rows:
            q = r.get("quote", "")
            ids = find(view, q) if q else []
            old = r.get("ids", [r["id"]] if "id" in r else [])
            if ids and ids != old:
                r["ids_as_written"] = old; r["ids"] = ids; changed += 1
                if "id" in r:
                    r["id"] = ids[0]
            elif not ids:
                unmatched += 1
        json.dump(data, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(f"{path}: {len(rows)} rows, {changed} remapped, {unmatched} without a quote match (left as written)")


if __name__ == "__main__":
    main()
