# Google Drive Auto-Upload Setup

Videos are now automatically uploaded to Google Drive as soon as they're generated!

## Configuration

Edit `.env` to configure Drive uploads:

```env
DRIVE_UPLOAD_ENABLED=true
DRIVE_CLIENT_SECRETS_FILE=client_secret.json
DRIVE_TOKEN_FILE=drive_token.pickle
DRIVE_FOLDER_ID=
```

## First-Time Authentication

1. **Generate your first video** through the web interface
2. **A browser window will open** asking you to authenticate with Google
3. **Select your Google account** and grant access to Google Drive
4. **Done!** The token will be saved and future uploads will be automatic

## Optional: Upload to Specific Folder

To upload all videos to a specific Drive folder:

1. Create or navigate to a folder in Google Drive
2. Copy the folder ID from the URL (e.g., `https://drive.google.com/drive/folders/FOLDER_ID_HERE`)
3. Add it to `.env`: `DRIVE_FOLDER_ID=FOLDER_ID_HERE`

## Features

- ✅ **Automatic upload** after each video renders
- ✅ **Public sharing** enabled (anyone with link can view)
- ✅ **Works alongside YouTube/TikTok uploads**
- ✅ **Drive URL returned in API response** (`driveUrl` field)

## Authentication Files

- `client_secret.json` - OAuth credentials (same as YouTube)
- `drive_token.pickle` - Saved authentication token (auto-generated)

The same `client_secret.json` is used for both YouTube and Drive uploads since they're both Google services.
