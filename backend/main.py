from uuid import uuid4
import pandas as pd
from fastapi import FastAPI, HTTPException, UploadFile, BackgroundTasks
from tag_review import tag_review
from actions import suggest_actions
import hashlib
from io import BytesIO
import os
from fastapi.middleware.cors import CORSMiddleware
from db import find_upload, finish_upload, load_upload, save_tags, save_upload, uploads_today

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_URL", "http://localhost:5173")],
    allow_methods=["*"],
    allow_headers=["*"],
)

required_columns = ["review_id", "review", "rating", "date"]
MAX_REVIEWS = 50
TAG_VERSION = f"luna-v2-{MAX_REVIEWS}" 

uploads: dict[str, dict] = {}

@app.post("/api/uploads", status_code=201)
def create_upload(file: UploadFile, background_tasks: BackgroundTasks) -> dict:
    content = file.file.read()
    file_hash = hashlib.sha256(content + TAG_VERSION.encode()).hexdigest()
    existing_id = find_upload(file_hash)
    if existing_id:
        return {"upload_id": existing_id}

    if uploads_today() >= 5:
        raise HTTPException(status_code=429, detail="The demo has reached its daily limit. Try again tomorrow.")

    try:
        df = pd.read_csv(BytesIO(content))
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid CSV file")

    missing = [c for c in required_columns if c not in df.columns]
    if missing:
        raise HTTPException(status_code=400, detail=f"Missing columns: {', '.join(missing)}")

    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df = df.dropna(subset=required_columns)
    df = df.head(MAX_REVIEWS)
    if df.empty:
        raise HTTPException(status_code=400, detail="No usable reviews in the file")

    upload_id = str(uuid4())
    uploads[upload_id] = {
        "status": "processing",
        "total": len(df),
        "done": 0,
        "error": None,
        "reviews": [
            {
                "review_id": str(row.review_id),
                "text": str(row.review),
                "rating": int(row.rating),
                "date": str(row.date),
                "tags": []
            }
            for row in df.itertuples()
        ],
    }

    save_upload(upload_id, uploads[upload_id]["reviews"], file_hash)
    background_tasks.add_task(tag_upload, upload_id)
    return { "upload_id" : upload_id}

@app.get("/api/uploads/{upload_id}")
def get_upload(upload_id):
    upload = load_upload(upload_id)  

    if upload is None:
        raise HTTPException(404, "Upload could not be found")

    return {
        "status": upload["status"],
        "done": upload["done"],
        "total": upload["total"],
        "error": upload["error"]
    }

@app.get("/api/uploads/{upload_id}/reviews")
def get_reviews(upload_id: str, theme: str = "", sentiment: str = "", page: int = 1):
    upload = load_upload(upload_id)
    if upload is None:
        raise HTTPException(404, "Upload not found")

    reviews = upload["reviews"]

    matched = []
    if theme or sentiment:
        for review in reviews:
            for tag in review.get("tags", []):
                theme_ok = theme == "" or theme == tag["theme"]
                sentiment_ok = sentiment == "" or sentiment == tag["sentiment"]
                if theme_ok and sentiment_ok:
                    matched.append(review)
                    break
        reviews = matched
    
    start = (page - 1) * 25

    return {
        "total": len(reviews),
        "items": reviews[start: start + 25]
    }

def tag_upload(upload_id):
    upload = load_upload(upload_id)
    if upload is None:
        raise HTTPException(400, "Upload not found")

    reviews = upload["reviews"]
    try:
        for x in reviews:
            tags = tag_review(x["text"])
            x["tags"] = [y.model_dump() for y in tags.tags]
            upload["done"] = upload["done"] + 1
            save_tags(upload_id, x["review_id"], x["tags"])

        try:
            upload["actions"] = suggest_actions(upload["reviews"])
        except Exception as e:
            print("Error suggesting actions", e)
        
        upload["status"] = "done"
        finish_upload(upload_id, "done", upload.get("actions", []))

    except Exception as e:
        print("Error in tagging reviews", e)
        upload["status"] = "error"
        upload["error"] = e
        finish_upload(upload_id, "failed", [], "Error tagging reviews")
 
@app.get("/api/uploads/{upload_id}/summary")
def get_summary(upload_id: str):
    upload = load_upload(upload_id)
    if upload is None:
        raise HTTPException(400, "Upload not found")

    reviews = upload["reviews"]
    count = {}
    for review in reviews:
        found = {(tag["theme"], tag["sentiment"]) for tag in review["tags"]}

        for theme, sentiment in found:
            if sentiment == "neutral":
                continue
            if theme not in count:
                count[theme] = {"theme" : theme, "negative": 0, "positive": 0}
            count[theme][sentiment] += 1
        
    themes = sorted(count.values(), key=lambda t: t["negative"], reverse=True)
    return { "themes": themes} 

@app.get("/api/uploads/{upload_id}/actions")
def get_actions(upload_id: str) -> dict:
    upload = load_upload(upload_id)
    if upload is None:
        raise HTTPException(404, "Upload not found")
    
    actions = upload["actions"]
    if not actions and upload["status"] == "done":
        try:
            actions = suggest_actions(upload["reviews"])
            finish_upload(upload_id, "done", actions)
        except Exception as e:
            print("Error suggesting actions", e)

    return {"actions": upload.get("actions", [])}