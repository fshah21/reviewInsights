import json
import sys

from db import load_upload
from main import get_summary

upload_id = sys.argv[1]
upload = load_upload(upload_id)

# Leave out the spam review with phone numbers
reviews = [r for r in upload["reviews"] if "customer care" not in r["text"].lower()]

example = {
    "reviews": reviews,
    "themes": get_summary(upload_id)["themes"],
    "actions": upload["actions"],
}

with open("../frontend/src/example.json", "w") as f:
    json.dump(example, f, ensure_ascii=False, indent=2)

print("Saved", len(reviews), "reviews")