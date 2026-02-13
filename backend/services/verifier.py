import hashlib
import shutil
import os

from ai.text import check_text
from ai.image import check_image
from ai.video import check_video

from storage.cache import get_record, save_record


UPLOAD_DIR = "uploads"


# ---------- TEXT ----------

def verify_text(text):

    h = hashlib.sha256(text.encode()).hexdigest()

    cached = get_record(h)

    if cached:
        return {
            "cached": True,
            "type": "text",
            "result": cached
        }

    result = check_text(text)

    save_record(h, result)

    return {
        "cached": False,
        "type": "text",
        "result": result
    }


# ---------- IMAGE ----------

def verify_image(file):

    path = save_file(file)

    h = file_hash(path)

    cached = get_record(h)

    if cached:
        return cached

    result = check_image(path)

    save_record(h, result)

    cleanup(path)

    return {
        "cached": False,
        "type": "image",
        "result": result
    }


# ---------- VIDEO ----------

def verify_video(file):

    path = save_file(file)

    h = file_hash(path)

    cached = get_record(h)

    if cached:
        return cached

    result = check_video(path)

    save_record(h, result)

    cleanup(path)

    return {
        "cached": False,
        "type": "video",
        "result": result
    }


# ---------- HELPERS ----------

def save_file(file):

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    path = os.path.join(UPLOAD_DIR, file.filename)

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return path


def file_hash(path):

    sha = hashlib.sha256()

    with open(path, "rb") as f:
        while chunk := f.read(8192):
            sha.update(chunk)

    return sha.hexdigest()


def cleanup(path):

    if os.path.exists(path):
        os.remove(path)
