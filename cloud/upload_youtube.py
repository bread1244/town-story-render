"""Upload a rendered clip to YouTube using the stored OAuth refresh token.

env: YT_TOKEN (token.json contents), YT_CLIENT_SECRET (client_secret.json contents)
usage: python cloud/upload_youtube.py <clip> <video.mp4>
prints the watch URL on success.
"""
import json
import os
import sys

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
    "https://www.googleapis.com/auth/youtube.force-ssl",
]

clip, video = sys.argv[1], sys.argv[2]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
meta_path = os.path.join(root, "cloud", "clips", clip, "meta.json")
with open(meta_path, encoding="utf-8-sig") as f:
    meta = json.load(f)

info = json.loads(os.environ["YT_TOKEN"])
# token.json also carries client_id/client_secret from the desktop OAuth client;
# fall back to the secret file when it does not.
if not info.get("client_id") or not info.get("client_secret"):
    secret = json.loads(os.environ["YT_CLIENT_SECRET"])
    c = secret.get("installed") or secret.get("web")
    info["client_id"] = c["client_id"]
    info["client_secret"] = c["client_secret"]

creds = Credentials.from_authorized_user_info(info, SCOPES)
if not creds.valid:
    creds.refresh(Request())

yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
body = {
    "snippet": {
        "title": meta["title"],
        "description": meta.get("description", ""),
        "tags": meta.get("tags", []),
        "categoryId": meta.get("categoryId", "24"),
    },
    "status": {
        "privacyStatus": meta.get("privacyStatus", "public"),
        "madeForKids": bool(meta.get("madeForKids", False)),
        "selfDeclaredMadeForKids": bool(meta.get("madeForKids", False)),
    },
}
media = MediaFileUpload(video, chunksize=8 * 1024 * 1024, resumable=True, mimetype="video/mp4")
req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
resp = None
while resp is None:
    status, resp = req.next_chunk()
    if status:
        print("upload %d%%" % int(status.progress() * 100), file=sys.stderr)
url = "https://youtu.be/" + resp["id"]
print(url)
