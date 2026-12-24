# AI Content Automation

![Pipeline: topic, source, write, check, create, publish](docs/banner.png)

A system that turns a story topic into a narrated video. It runs a real Hindi story channel:

### 📺 [Watch the OMMM channel on YouTube](https://www.youtube.com/channel/UCKdUnX3hSh_26saxxSoMFCQ)
About 900 videos and Shorts as of December 2026.

## How it works
| Step | What happens | In this repo? |
|---|---|:-:|
| 1. Topic | Pick the next story | ✅ |
| 2. Source | Collect real article text from Wikipedia | ✅ |
| 3. Write | An AI writes the script using only that text | ✅ |
| 4. Check | A second AI pass lists unsupported claims; the script is rewritten | ✅ |
| 5. Create | Images (Google Flow) and voice-over are generated | — |
| 6. Publish | The video is rendered and uploaded to YouTube | — |

This repository holds the script-writing core (steps 1–4), written as a small demo of the full private system.

## 🎬 Explainer videos
- [English (42 s)](docs/explainer.mp4)
- [हिन्दी / Hindi (51 s)](docs/explainer_hi.mp4)

## ▶️ Run it
```bash
python pipeline.py --test                 # offline self-check, no AI needed

export LLM_CMD="your-llm-cli --print"     # any CLI: prompt on stdin, JSON on stdout
python pipeline.py "Chandrayaan-3"        # writes script.json
```
Needs Python 3 only, no extra packages.

## What I learned
- **Tools change without warning.** Models get renamed and programs crash, so discover them and keep fallbacks.
- **A bad source makes a bad script.** Most failures came from the wrong article, not the writer.
- **AI checking AI is not enough.** A refusal message once passed review, so plain code guards are needed too.

## Limits
The fact check only compares the script with its source, so it can miss errors in the source itself. AI tools helped write this code.
