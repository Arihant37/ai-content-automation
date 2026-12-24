# AI Content Automation

A small pipeline that turns a topic into a fact-checked video script.

```mermaid
flowchart LR
  A[Topic] --> B[Fetch source text]
  B --> C[LLM writes script]
  C --> D[LLM fact-check vs source]
  D -- unsupported claims --> C
  D -- approved --> E[script.json]
```

## Why it is built this way
- **Grounding:** the writer only sees real article text.
- **Review loop:** a second prompt checks the draft; it is rewritten up to 4 times and never passed unapproved.
- **Swappable model:** any CLI that reads a prompt and prints JSON works (`LLM_CMD`).

## Run
```
python pipeline.py --test
export LLM_CMD="your-llm-cli --print"
python pipeline.py "Chandrayaan-3"
```

## Scope
This repository is the script-writing core. The full private system it comes from also generates
images and voice-over, builds the video and uploads it to YouTube.

## Limits
The check is only as good as the source and the model, so read the script before publishing it.

## What I learned
- Models get renamed and tools crash; discover and fall back instead of hard-coding.
- A wrong source causes more failures than a weak writer.
- An automated reviewer can pass a refusal message; add plain code guards as well.

## Image and video generation
In the full system an MCP server connects the agent to Google Flow for images and Veo video. That code is not part of this repository.

## Explainer video
[docs/explainer.mp4](docs/explainer.mp4) (42 s, whiteboard style, generated with code)

Hindi voice: [docs/explainer_hi.mp4](docs/explainer_hi.mp4) (51 s)
