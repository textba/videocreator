import re
import json
import os
import subprocess
import urllib.request
from pathlib import Path

root = Path(__file__).resolve().parent
src = (root / "generate_long_video.py").read_text(encoding="utf-8")
m = re.search(r'text\s*=\s*"""(.*?)"""\.strip\(\)', src, re.S)
if not m:
    raise RuntimeError("Could not find text block")

text = m.group(1).strip()
words = text.split()
part = " ".join(words[:390])  # 3 min chunk
print("PART1_WORDS", len(part.split()))

payload = {
    "text": part,
    "voiceId": "nPczCjzI2devNBz1zQrb",
    "formats": ["portrait_tiktok"],
    "uploadToYoutube": False,
    "uploadToTiktok": False,
    "youtubeTitle": "",
    "youtubeDescription": "",
}

req = urllib.request.Request(
    "http://127.0.0.1:5000/api/generate-video",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
)

with urllib.request.urlopen(req, timeout=7200) as r:
    data = json.loads(r.read().decode("utf-8"))

src_name = data["videos"][0]["url"].lstrip("/")
dst = root / "Part1.mp4"
if dst.exists():
    dst.unlink()
os.replace(root / src_name, dst)

url = "http://127.0.0.1:5000/Part1.mp4"
subprocess.Popen(["cmd", "/c", "start", "chrome", url])
print(url)
