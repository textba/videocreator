import json
import os
import subprocess
import urllib.request

text = (
"PowerShell window replay: commands used to vibe code the latest app version. "
"python generate_part_videos.py. "
"python -u generate_part_videos.py. "
"Get-ChildItem -Path dot -Filter Part star dot mp4 pipe Select-Object Name Length LastWriteTime pipe Format-Table -AutoSize. "
"Get-ChildItem -Path dot -Filter star dot mp4 pipe Select-Object Name Length LastWriteTime pipe Sort-Object LastWriteTime -Descending pipe Select-Object -First 15 pipe Format-Table -AutoSize. "
"python -c moviepy frame-check commands. "
"python api slash app dot py. "
"python -c quick test render commands. "
"Get-ChildItem -Path dot -Filter Part star dot mp4 pipe Remove-Item -Force. "
"Remove-Item -Force Part1 dot mp4 and temp moviepy audio files. "
"python -u run_part1_once.py. "
"End of command timeline."
)

payload = {
    "text": text,
    "voiceId": "nPczCjzI2devNBz1zQrb",
    "formats": ["landscape_720p"],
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

src = data["videos"][0]["url"].lstrip("/")
dst = "VibeCode-PowerShell-Commands.mp4"
if os.path.exists(dst):
    os.remove(dst)
os.replace(src, dst)

url = "http://127.0.0.1:5000/" + dst
subprocess.Popen(["cmd", "/c", "start", "chrome", url])
print(url)
