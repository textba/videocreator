# 🤖 AI Content Creator - Unified Application

**One app to rule them all!** Combines ChatGPT interface and video creation into a single, seamless experience.

## ✨ Features

### 💬 ChatGPT Interface
- Ask questions and get intelligent responses
- Markdown rendering with syntax highlighting
- Copy buttons for code blocks
- Upload responses to WordPress as drafts
- Convert responses to videos

### 🎬 Video Creator
- Text-to-speech video generation
- Multiple format support (Portrait, Landscape, Square)
- Optional intro image
- Auto-upload to YouTube & Google Drive
- Direct integration with ChatGPT responses

### 🔗 WordPress Integration
- One-click publishing to WordPress
- Auto-generated post titles
- Preserves code formatting
- Creates drafts for review

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Copy `.env.example` to `.env` and fill in your credentials:

```env
OPENAI_API_KEY=sk-...
WORDPRESS_URL=https://yoursite.com
WORDPRESS_USERNAME=api
WORDPRESS_APP_PASSWORD=xxxx xxxx xxxx xxxx
```

### 3. Start Video Creator API (Required)

The video creator must be running on port 5000:

```bash
cd ../video-reader-restart-v4/api
python app.py
```

### 4. Start Unified App

```bash
python app.py
```

Or double-click `start.bat`

### 5. Open Browser

Visit: **http://127.0.0.1:5001**

## 📖 Usage

### ChatGPT Tab

1. **Type your question** in the text area
2. **Click "Submit"** and wait for response
3. **Three options appear:**
   - **📤 Upload to WordPress** - Creates a draft post
   - **🎬 Create Video** - Converts response to video with TTS
   - Both! Use both buttons for maximum content reach

### Video Creator Tab

1. **Enter video details:**
   - Title (for YouTube)
   - Description
   - Text content
   - Optional intro image
2. **Select formats:**
   - Portrait (9:16 - YouTube Shorts, TikTok)
   - Landscape (16:9 - YouTube, Facebook)
   - Square (1:1 - Instagram)
3. **Click "🎬 Create Video"**
4. **Videos created and uploaded automatically!**

## 🎯 Workflow Examples

### Workflow 1: Blog Post + Video
1. Ask ChatGPT: "Explain Python decorators"
2. Click "📤 Upload to WordPress" → Blog post created
3. Click "🎬 Create Video" → Video created
4. Result: SEO-friendly blog post + shareable video!

### Workflow 2: Custom Video
1. Switch to "Video Creator" tab
2. Write your script in the text area
3. Add an intro image (optional)
4. Select formats
5. Click create → Videos ready!

### Workflow 3: Tutorial Series
1. Ask ChatGPT multiple questions
2. Upload each as a WordPress post
3. Create videos from best responses
4. Build a tutorial library!

## 🎨 Features in Detail

### Smart Title Generation
- Automatically creates titles from questions
- Removes question words (how, what, why)
- Capitalizes properly
- Truncates to 100 characters

### Code Highlighting
- Automatic language detection
- Monokai color scheme
- Copy buttons on all code blocks
- Supports 100+ programming languages

### Multi-Format Videos
- **Portrait (9:16):** 1080x1920 - Perfect for TikTok, YouTube Shorts
- **Landscape (16:9):** 1280x720 - YouTube, Facebook, general use
- **Square (1:1):** 720x720 - Instagram posts

### Auto-Upload
- YouTube upload (requires OAuth setup)
- Google Drive upload
- TikTok upload (API access required)

## ⚙️ Configuration

### WordPress Setup
1. Create application password in WordPress
2. User must have "Administrator" or "Editor" role
3. REST API must be enabled (default in modern WordPress)

### YouTube Setup (Optional)
See `YOUTUBE-SETUP.md` for detailed instructions:
1. Create Google Cloud project
2. Enable YouTube Data API v3
3. Download `client_secret.json`
4. Place in video creator directory
5. First upload will authenticate

### Video Settings
Edit video creator `.env` for:
- Upload destinations
- Privacy settings
- Category
- Title prefix

## 🔧 Troubleshooting

### "Connection refused on port 5000"
Video creator API must be running. Start it first:
```bash
cd ../video-reader-restart-v4/api
python app.py
```

### "OpenAI API key invalid"
Check `.env` file has correct key:
```env
OPENAI_API_KEY=sk-proj-...
```

### "WordPress upload failed"
- Verify application password (not regular password)
- Check user has admin/editor role
- Test WordPress URL is correct

### "Video creation timeout"
- Long text takes time to process
- Keep text under 3000 characters
- Split into multiple shorter videos

## 📁 Project Structure

```
unified-app/
├── app.py                 # Flask backend
├── templates/
│   └── unified.html      # Unified interface
├── .env                  # Your credentials
├── .env.example          # Template
├── requirements.txt      # Dependencies
├── start.bat            # Windows launcher
└── README.md            # This file
```

## 🎬 Tech Stack

- **Backend:** Flask, Python 3.9+
- **AI:** OpenAI GPT-4o
- **CMS:** WordPress REST API
- **Video:** MoviePy, gTTS/ElevenLabs
- **Frontend:** Vanilla JavaScript (no frameworks!)

## 🚦 Port Usage

- **5001:** Unified App (this application)
- **5000:** Video Creator API (must be running)

## 📝 Notes

- Videos are generated locally first
- Upload happens after generation
- WordPress posts created as drafts
- Code highlighting works in browser, WordPress needs CSS
- Multi-line code copy works perfectly!

## 🎯 Future Ideas

- [ ] Save conversation history
- [ ] Batch video creation
- [ ] TikTok direct upload
- [ ] Thumbnail generation
- [ ] Voice cloning option
- [ ] Video editing timeline
- [ ] Analytics dashboard

## 💡 Tips

1. **Keep text concise** - Shorter videos get more engagement
2. **Use intro images** - Visual appeal increases views
3. **Test locally first** - Preview before uploading
4. **Create series** - Multiple related videos build audience
5. **WordPress + Video = SEO gold** - Double your reach!

## 📄 License

Use it, modify it, share it! No restrictions.

---

**Built with ❤️ for content creators who want AI superpowers!**
