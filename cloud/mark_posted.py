"""Record a successful post. usage: python cloud/mark_posted.py <clip> <url>"""
import datetime
import json
import os
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(root, "cloud", "posted.json")
clip, url = sys.argv[1], sys.argv[2]
try:
    with open(path, encoding="utf-8-sig") as f:
        data = json.load(f)
except FileNotFoundError:
    data = {"posted": []}
data.setdefault("posted", []).append({
    "name": clip,
    "url": url,
    "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
})
with open(path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
print("marked", clip, "->", url)
