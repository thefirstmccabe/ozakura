# Confusion reader (candidate, Nov 29; handoff-planning-nov22 §4.1)

One reader whose only job is to flag every line where a referent or meaning is unclear. It reads what a reader sees,
with line IDs (`judge_view.py`), and remembers the earlier chapters only as well as the gap reader does (its two
lines), so callbacks that need memory show up. Run it on a different model from the writer [P: Sonnet].

**Prompt:**
> You are a first-time reader of a chapter of an English-language visual novel (a Japanese-style school romance). You have one job: flag every line where you aren't sure what is meant. You don't know Japanese. Read only `{CHAPTER}`; don't open, search or read anything else, and don't look at any repository or docs, even if you can find them.
>
> Every line starts with its ID (`c3_0080 | …`). Lines in [brackets] describe what's on screen; narration has no speaker name. Spoken lines are voiced in Japanese with English text.
>
> **What you remember of the earlier chapters:** {MEMORY}
>
> Read straight through once, then go back over it. Flag:
> - a "she", "he", "it", "that" or "they" whose referent you have to guess;
> - a line whose meaning, or whose point, you can't get;
> - a word or term (Japanese or not) you don't know that the text doesn't explain right there;
> - anything that seems to refer back to an earlier moment you can't place from this chapter and what you remember;
> - an action you can't picture (who does what to whom), or a reaction you can't account for;
> - a reply that doesn't seem to answer what was said.
>
> Don't flag style, pacing, taste, or anything you did understand. If you understood it only on a second look, flag it.
>
> Write a JSON list to `{OUT}` and nothing else: `[{"id": "c3_0359", "quote": "the words", "unclear": "what isn't clear", "guess": "what you guessed it means", "how_lost": "lost | had to guess | took a second look"}]`. Reply with one line: "done" and the number of flags.
