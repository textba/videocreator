import json
import os
import re
import subprocess
import urllib.request
from pathlib import Path

API_URL = "http://127.0.0.1:5000/api/generate-video"
BASE_URL = "http://127.0.0.1:5000"
VOICE_ID_BRIAN = "nPczCjzI2devNBz1zQrb"
WORDS_PER_PART = 390  # ~3 minutes at ~130 wpm

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "generate_long_video.py"
STATIC_DIR = ROOT


def load_text() -> str:
    src = SOURCE.read_text(encoding="utf-8")
    m = re.search(r'text\s*=\s*"""(.*?)"""\.strip\(\)', src, re.S)
    if not m:
        raise RuntimeError("Could not find text block in generate_long_video.py")
    return m.group(1).strip()


def split_words(text: str, words_per_part: int):
    words = text.split()
    chunks = []
    for i in range(0, len(words), words_per_part):
        chunks.append(" ".join(words[i:i + words_per_part]))
    return chunks


def call_generate(chunk_text: str):
    payload = {
        "text": chunk_text,
        "voiceId": VOICE_ID_BRIAN,
        "formats": ["portrait_tiktok"],
        "uploadToYoutube": False,
        "uploadToTiktok": False,
        "youtubeTitle": "",
        "youtubeDescription": "",
    }

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )

    with urllib.request.urlopen(req, timeout=7200) as r:
        return json.loads(r.read().decode("utf-8"))


def rename_output(original_url: str, part_name: str) -> str:
    original_name = original_url.lstrip("/")
    src = STATIC_DIR / original_name
    dst = STATIC_DIR / f"{part_name}.mp4"

    if dst.exists():
        dst.unlink()
    src.rename(dst)
    return f"/{part_name}.mp4"


def open_in_chrome(url: str):
    subprocess.Popen(["cmd", "/c", "start", "chrome", url])


def main():
    text = load_text()
    parts = split_words(text, WORDS_PER_PART)

    print(f"Total parts: {len(parts)}")

    results = []
    for idx, chunk in enumerate(parts, start=1):
        part_name = f"Part{idx}"
        print(f"\nGenerating {part_name}...")
        print(f"\n===== {part_name} TEXT START =====\n{chunk}\n===== {part_name} TEXT END =====\n")
        resp = call_generate(chunk)

        videos = resp.get("videos") or []
        if not videos:
            raise RuntimeError(f"No videos returned for {part_name}: {resp}")

        original_url = videos[0].get("url")
        if not original_url:
            raise RuntimeError(f"Missing URL for {part_name}: {resp}")

        final_url = rename_output(original_url, part_name)
        full_url = f"{BASE_URL}{final_url}"
        open_in_chrome(full_url)

        print(f"{part_name}: {full_url}")
        results.append({"part": part_name, "url": full_url})

    print("\nDone")
    print(json.dumps({"parts": results}, indent=2))


if __name__ == "__main__":
    main()
