"""English-only copy of a built .ozs for writers' context: drops the Japanese column and line IDs (Dec 1)."""
import re, sys
out = []
for line in open(sys.argv[1], encoding="utf-8"):
    line = line.rstrip("\n")
    line = re.sub(r"\s+#c\d_\d{4}\s*$", "", line)          # line ID
    line = re.sub(r"\s+#[a-z0-9_]+_\d{4}\s*$", "", line)
    if "||" in line:
        line = line.split("||")[0].rstrip() + " || -"
    out.append(line)
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(out) + "\n")
