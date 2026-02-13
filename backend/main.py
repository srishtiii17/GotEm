import os
import shutil

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware

from ai.text import check_text
from ai.image import check_image


# ----------------------------------
# App Setup
# ----------------------------------

app = FastAPI(
    title="GotEm API",
    version="1.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ----------------------------------
# Upload Folder
# ----------------------------------

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# ----------------------------------
# Home
# ----------------------------------

@app.get("/")
def home():
    return {"status": "GotEm running"}


# ----------------------------------
# TEXT
# ----------------------------------

@app.post("/verify/text")
async def verify_text(
    text: str = Form(...)
):

    result = check_text(text)

    return {
        "cached": False,
        "type": "text",
        "result": result
    }


# ----------------------------------
# IMAGE
# ----------------------------------

@app.post("/verify/image")
async def verify_image(
    file: UploadFile = File(...)
):

    path = os.path.join(UPLOAD_DIR, file.filename)

    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    result = check_image(path)

    return {
        "cached": False,
        "type": "image",
        "result": result
    }


# ----------------------------------
# VIDEO
# ----------------------------------

@app.post("/verify/video")
async def verify_video(
    file: UploadFile = File(...)
):

    path = os.path.join(UPLOAD_DIR, file.filename)

    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    return {
        "cached": False,
        "type": "video",
        "message": "Video processing coming soon"
    }
