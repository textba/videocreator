import json
import urllib.request

text = """
This is the full, detailed build story of how I created a text to video application on a Windows eleven machine using a terminal-first workflow in Hatch TUI. This narration is intentionally long form, technical, and practical so someone can repeat the exact process from scratch.

I began with a simple goal: take pasted text, convert it to speech, and generate a vertical video that displays highlighted text while the narration plays. The very first step was to get a local Flask server running at localhost port five thousand. On initial startup the app failed immediately because Python dependencies were missing. The first error was module not found for requests. Instead of guessing, I installed the core dependencies one by one in the project environment: requests, beautiful soup four, g T T S, numpy, pillow, flask, flask cors, and moviepy. After install, I launched again and verified availability with an HTTP status check.

Once the app came online, I made a safety backup before any deeper edits. I created timestamped backup archives and then cloned the code into a new versioned folder so experimentation would not risk the known working baseline. That pattern became standard: backup first, iterate in a new version, and keep the prior version recoverable.

Next, I reshaped the user interface around the real workflow. The original layout had URL scraping features and extra controls that were no longer needed for pure copy paste usage. I removed URL fetch controls, simplified the page, and focused the form on direct text input. I restored format checkboxes so each render could target specific aspect ratios instead of forcing all outputs every time. The format options became portrait for short form vertical video, landscape at seven twenty p for horizontal, and square at seven twenty by seven twenty for square platforms.

After that, I introduced voice selection using an ElevenLabs voice drop down. I restored options like Adam, Antoni, and Brian so voice could be selected per render. Later we set Brian as the default choice. Importantly, I kept fallbacks in place. If ElevenLabs was unavailable, the app could fall back to OpenAI text to speech, then finally to g T T S as a last resort. That fallback chain improved reliability during live usage.

At this stage, I addressed repository safety. Hardcoded keys were removed and replaced with environment variables loaded from a local dot env file. I created dot env example to document required variables without exposing secrets, and I added dot gitignore rules so dot env, OAuth files, and tokens were never committed. This made the project safe to publish to GitHub while keeping credentials local. I also verified before push that tracked files did not include secrets.

With a cleaner codebase, I pushed to GitHub in controlled commits. I committed only target project files, leaving unrelated workspace files out. Then I switched remotes when a new repository was created and pushed updates there as the active upstream.

Then I improved video readability. Early highlight logic tracked lines in a way that could drift from narration. I replaced it with sentence aware timing using character weighted progress through the script. That produced more natural highlight movement. We then highlighted three sentences at a time so viewers had context before and after the current sentence. To avoid overlap, I made line height dynamic relative to font size.

Font sizing became dynamic too. Instead of a fixed value, we used word count as input. We later implemented a linear scale where one word maps to a large font and very long scripts map to a smaller font, with clamping for stability. This made short clips bold and readable while long clips remained dense but legible. We also tuned overall size down to reduce crowding and preserve scrolling flow.

A major milestone was publishing integration. For YouTube, API key alone was not enough, so we configured OAuth client credentials in Google Cloud, enabled YouTube Data API version three, added test user access, downloaded client secrets JSON, and completed one time authorization to generate a token file. On the code side, I added a YouTube uploader module, environment based configuration, upload status logs, and response fields returning published links.

To keep control in the interface, I added a checkbox so upload to YouTube is optional per render instead of always on. I also added title and description fields so metadata can be customized for each upload. If left blank, defaults from environment are used. Privacy mode was settable through environment and later switched to public when needed.

I then scaffolded TikTok upload support. The UI received a TikTok checkbox, and backend code was added for token based upload initialization with status reporting. Because platform policies and app permissions vary, I treated this as a structured scaffold with explicit status feedback rather than pretending every account can publish instantly without proper credentials.

Another enhancement was optional intro image support. Users can upload an image that appears at the beginning of the video for four seconds before text scrolling begins. The backend decodes image data, fits it to selected output dimensions, creates an intro clip, and concatenates intro plus main narration clip. If no image is provided, render proceeds normally.

Throughout development, I repeatedly handled operational issues: long render processes ending unexpectedly, server sessions dropping, and environment restarts after dependency or code changes. The practical routine became simple and reliable. Check logs, restart Flask, confirm version endpoint, and rerun render.

Now let me summarize the architecture clearly.

Front end: a single HTML page with controls for title, description, source text, voice, output formats, optional intro image, and optional upload checkboxes.

Back end: Flask API endpoint generate video. It accepts JSON payload, validates fields, generates narration audio, creates a text rendered moviepy video, optionally prepends intro image, writes output files, and optionally uploads to destination platforms.

Speech pipeline: attempt ElevenLabs selected voice first. If unavailable, try OpenAI TTS. If unavailable, fallback to g T T S.

Render pipeline: compute font size from word count, render sentence aware highlighted frames, synchronize by weighted text progress, encode with h two six four and a a c audio.

Upload pipeline: optional YouTube OAuth publish with per video metadata and returned URL. Optional TikTok scaffold with token based request flow and status output.

Security pipeline: no hardcoded keys, environment files excluded from git, separate example configuration, and safe commit boundaries.

Versioning workflow: backup zip snapshots and versioned project folders before major changes.

If someone wants to reproduce this entire build from zero, here is the concise process.

Step one, clone code and create a Python environment.

Step two, install dependencies for flask, moviepy, imaging, and chosen TTS providers.

Step three, create dot env from dot env example and fill provider credentials.

Step four, run Flask app and confirm localhost health.

Step five, test a short local render without uploads.

Step six, configure Google Cloud OAuth for YouTube and complete one time auth to produce token.

Step seven, enable upload checkbox flows and verify returned destination link.

Step eight, tune font and highlight behavior against real scripts of different lengths.

Step nine, commit only safe files and push.

Step ten, continue iterative improvements with backup first discipline.

There are also lessons learned worth saying out loud.

First, reliability beats novelty. Multiple fallbacks keep production moving.

Second, safety by default matters. Secrets should never be hardcoded.

Third, user choice matters. Uploads should be opt in per render.

Fourth, readability is dynamic. Font and spacing should adapt to content length.

Fifth, debugging speed is a feature. Clear logs and fast restart loops cut downtime.

Sixth, versioned iteration is easier than risky in place edits.

Seventh, platform integrations always need real account authorization; mock assumptions fail quickly.

At the end of this journey, the app evolved from a basic text to speech video prototype into a practical creator workflow: paste long text, choose a voice, choose output formats, optionally prepend an intro image, optionally publish, and receive finished assets with clear status.

That is the complete long form record of the build on Windows eleven through Hatch TUI, from first startup errors to stable multi feature output with optional publishing and safer project operations.
""".strip()

payload = {
    "text": text,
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

print(data)
