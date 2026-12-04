"""Pick the next clip to render (queue order minus already-posted). Prints the name, writes GITHUB_OUTPUT."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLOUD = os.path.join(ROOT, "cloud")


def load(path, default):
    try:
        with open(path, encoding="utf-8-sig") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


queue = load(os.path.join(CLOUD, "queue.json"), {"order": []})
posted = load(os.path.join(CLOUD, "posted.json"), {"posted": []})
done = {p["name"] for p in posted.get("posted", [])}

requested = (os.environ.get("REQUESTED_CLIP") or "").strip()
if requested:
    name = requested
else:
    name = next((c for c in queue.get("order", []) if c not in done), "")

if name and not os.path.isdir(os.path.join(CLOUD, "clips", name)):
    sys.exit("clip folder not found: cloud/clips/%s" % name)

print(name)
out = os.environ.get("GITHUB_OUTPUT")
if out:
    with open(out, "a", encoding="utf-8") as f:
        f.write("clip=%s\n" % name)
