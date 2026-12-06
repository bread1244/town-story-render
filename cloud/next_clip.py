"""Pick the next clip to render (queue order minus already-posted). Prints the name, writes GITHUB_OUTPUT."""
import datetime
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLOUD = os.path.join(ROOT, "cloud")
WIB = datetime.timezone(datetime.timedelta(hours=7))   # Asia/Jakarta, no DST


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
    today = datetime.datetime.now(WIB).date()
    already = []
    for p in posted.get("posted", []):
        try:
            at = datetime.datetime.fromisoformat(str(p.get("at", "")).replace("Z", "+00:00"))
            if at.tzinfo is None:
                at = at.replace(tzinfo=datetime.timezone.utc)
            if at.astimezone(WIB).date() == today:
                already.append(p)
        except ValueError:
            pass
    name = "" if already else next((c for c in queue.get("order", []) if c not in done), "")
    if already:
        print("already posted today (%s): %s" % (today, already[-1].get("name")), file=sys.stderr)


if name and not os.path.isdir(os.path.join(CLOUD, "clips", name)):
    sys.exit("clip folder not found: cloud/clips/%s" % name)

print(name)
out = os.environ.get("GITHUB_OUTPUT")
if out:
    with open(out, "a", encoding="utf-8") as f:
        f.write("clip=%s\n" % name)
