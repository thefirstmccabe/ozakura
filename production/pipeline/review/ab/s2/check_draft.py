"""Compile one draft with the A/B compiler copy and print its log and counts (Dec 1)."""
import sys, os, json
sys.path.insert(0, "/home/claude/ab1")
import build
build.COMPILER_AB = build.compiler()
for d in sys.argv[1:]:
    j, log = build.compile_draft(f"/home/claude/ab1/drafts/{d}.ozs")
    n = sum(1 for c in j["script"] if c.get("t") in ("say", "nar"))
    who = sorted({c["who"] for c in j["script"] if c.get("t") == "say"})
    print(d, n, "lines;", who, "|", log[:300].replace("\n", " / "))
