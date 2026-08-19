import os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

VIDEO_FILE = os.getenv("VIDEO_FILE", "video.mp4")
TITLE = os.getenv("VIDEO_TITLE", "My New Video")
DESCRIPTION = os.getenv("VIDEO_DESCRIPTION", "Uploaded automatically by my bot.")

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

credentials = Credentials(
    None,
    refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["GOOGLE_CLIENT_ID"],
    client_secret=os.environ["GOOGLE_CLIENT_SECRET"],
    scopes=SCOPES,
)

youtube = build("youtube", "v3", credentials=credentials)

request = youtube.videos().insert(
    part="snippet,status",
    body={
        "snippet": {
            "title": TITLE,
            "description": DESCRIPTION,
            "categoryId": "22",
        },
        "status": {
            "privacyStatus": "private"
        },
    },
    media_body=MediaFileUpload(
        VIDEO_FILE,
        mimetype="video/*",
        resumable=True
    ),
)

response = request.execute()
print("Video uploaded:", response["id"])
