# Outside writers for the bridge round (Nov 30 evening)

The author asked for other companies' models in the A/B, with "high enough models that we're getting good results."
They were called through his fal account's OpenRouter route. Each got the same brief and the same four context files the
Claude writers had. Those were pasted in one prompt, `prompt-bridge.txt`, built from `../prompt-br-opus.md`: the Japanese voice
text on spoken lines is replaced by `-` and line-ID tags are removed, since the draft is English only. One call each, no
retries for quality, and no edits: both drafts in the round compiled as they came.

| File | Model | Settings | In the round? |
|---|---|---|---|
| `br-gemini-argon-high.raw.txt` → `../drafts/br-gemini.ozs` | Gemini 4 Argon (`google/gemini-4-argon-20261013`), Google's flagship | reasoning effort high (chat-completions endpoint); about 11,000 output tokens; $0.15 | **Yes** |
| `br-grok.raw.txt` → `../drafts/br-grok.ozs` | Grok 4.7 (`x-ai/grok-4.7`), xAI's newest | reasoning on (the model requires it); about 47,000 output tokens; $0.32 | **Yes** |
| `br-gemini.raw.txt` | `~google/gemini-pro-latest` (the alias; served model not reported) | reasoning off by mistake; $0.05 | No: run handicapped |
| `br-gemini-argon.raw.txt` | Gemini 4 Argon | `reasoning: true` on the simple endpoint, which didn't make it think (about 900 output tokens); $0.05 | No: same reason |

The two drafts left out were set aside for their settings, before anyone read them for quality, so nothing was picked
by taste. OpenAI was left out at the author's word: GPT "was worse, a lot worse. It was unbelievably dry."

Total spend on these calls: about $0.57.
