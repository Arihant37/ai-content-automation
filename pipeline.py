"""AI content automation: topic -> source -> write -> fact-check -> save script.

Usage: python pipeline.py "Chandrayaan-3"          (needs LLM_CMD)
       python pipeline.py --test                    (offline self-check)

LLM_CMD is any command that reads a prompt on stdin and prints JSON on stdout.
"""
import json, os, shlex, subprocess, sys, urllib.parse, urllib.request

API = "https://en.wikipedia.org/w/api.php?format=json&"


def _get(query):
    req = urllib.request.Request(API + query, headers={"User-Agent": "content-automation-demo/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def source_text(topic, limit=12000):
    """Ground the writer in real article text, skipping unrelated search hits."""
    hits = _get("action=query&list=search&srlimit=5&srsearch=" + urllib.parse.quote(topic))["query"]["search"]
    key, out = topic.split()[0].lower(), ""
    for hit in hits:
        page = _get("action=query&prop=extracts&explaintext=1&titles=" + urllib.parse.quote(hit["title"]))
        text = next(iter(page["query"]["pages"].values())).get("extract", "")
        if key in text.lower():
            out += text[:5000] + "\n"
    return out[:limit]


def llm(prompt):
    r = subprocess.run(shlex.split(os.environ["LLM_CMD"]), input=prompt, capture_output=True,
                       text=True, encoding="utf-8", timeout=600, check=True)
    t = r.stdout
    return json.loads(t[t.index("{"):t.rindex("}") + 1])


def make_script(topic, source, ask=llm, rounds=4):
    """Write, then have a reviewer compare with the source; never return an unapproved script."""
    if len(source) < 800:
        raise RuntimeError("no usable source for: " + topic)
    fixes = []
    for _ in range(rounds):
        script = ask(f"Write a 6-scene story about {topic} using ONLY this source. "
                     f'Return JSON {{"title": str, "scenes": [str]}}. Avoid these errors: {fixes}\nSOURCE:\n{source}')
        review = ask('List claims in SCRIPT that SOURCE does not support. Return JSON {"fixes": [str]}.\n'
                     f"SCRIPT:\n{json.dumps(script, ensure_ascii=False)}\nSOURCE:\n{source}")
        if not review["fixes"]:
            return script
        fixes += review["fixes"]
    raise RuntimeError("script never passed review: " + topic)


def self_check():
    replies = iter([{"title": "a", "scenes": ["x"]}, {"fixes": ["wrong date"]},
                    {"title": "b", "scenes": ["y"]}, {"fixes": []}])
    assert make_script("t", "s" * 900, ask=lambda _: next(replies))["title"] == "b"
    try:
        make_script("t", "s" * 900, ask=lambda _: {"fixes": ["bad"], "title": "", "scenes": []})
        raise AssertionError("unapproved script was returned")
    except RuntimeError:
        pass
    print("ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        self_check()
    else:
        topic = sys.argv[1]
        with open("script.json", "w", encoding="utf-8") as f:
            json.dump(make_script(topic, source_text(topic)), f, ensure_ascii=False, indent=2)
        print("saved script.json")
