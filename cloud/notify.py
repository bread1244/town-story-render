"""Send a Discord webhook message. usage: python cloud/notify.py "<message>"  (env DISCORD_WEBHOOK)"""
import json
import os
import sys
import urllib.request

url = os.environ.get("DISCORD_WEBHOOK", "").strip()
if not url:
    print("no DISCORD_WEBHOOK set; skipping", file=sys.stderr)
    sys.exit(0)
body = json.dumps({"content": sys.argv[1] if len(sys.argv) > 1 else "done"}).encode()
req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=30) as r:
    print("discord", r.status)
