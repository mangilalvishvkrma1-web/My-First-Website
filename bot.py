import os
import glob
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

# Video file
VIDEO_FILE = os.getenv("VIDEO_FILE", "").strip()

# Agar VIDEO_FILE set nahi hai, repository me .mp4 file dhoondo
if not VIDEO_FILE:
    videos = glob.glob("*.mp4") + glob.glob("*.MP4")
    if videos:
        VIDEO_FILE = videos[0]

if not VIDEO_FILE:
    raise FileNotFoundError(
        "Video file nahi mili. Repository me .mp4 video upload karo "
        "ya VIDEO_FILE environment variable set karo."
    )

if not os.path.isfile(VIDEO_FILE):
    raise FileNotFoundError(f"Video file nahi mili: {VIDEO_FILE}")

TITLE = os.getenv("VIDEO_TITLE", "My New Video")
DESCRIPTION = os.getenv(
    "VIDEO_DESCRIPTION",
    "Uploaded automatically by my bot."
)

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload"
]

# YouTube credentials
credentials = Credentials(
    None,
    refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["GOOGLE_CLIENT_ID"],
    client_secret=os.environ["GOOGLE_CLIENT_SECRET"],
    scopes=SCOPES
)

youtube = build(
    "youtube",
    "v3",
    credentials=credentials
)

# Upload request
request = youtube.videos().insert(
    part="snippet,status",
    body={
        "snippet": {
            "title": TITLE,
            "description": DESCRIPTION,
            "categoryId": "22"
        },
        "status": {
            "privacyStatus": "private"
        }
    },
    media_body=MediaFileUpload(
        VIDEO_FILE,
        mimetype="video/mp4",
        resumable=True
    )
)

response = request.execute()

print("Video uploaded successfully!")
print("Video ID:", response["id"])
print("Video URL: https://www.youtube.com/watch?v=" + response["id"])
