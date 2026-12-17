from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel
from typing import Literal
import pandas as pd

load_dotenv()
client = OpenAI()

class Tag(BaseModel):
    theme: Literal["food", "hygiene", "service", "ambience", "price", "location", "other"]
    sentiment: Literal["positive", "negative", "neutral"]
    evidence: str

class ReviewTags(BaseModel):
    tags: list[Tag]

PROMPT = """Tag this restaurant review.
Create one tag per theme and sentiment the customer actually mentions.
If more than one same combination of theme + sentiment appears, group them in one and 
join the evidence phrases together.
There should never be more than one theme + sentiment combination in the answer. 
Evidence must be an actual phrase from the review."""

def tag_review(review_text: str) -> ReviewTags:
    resp = client.chat.completions.parse(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": PROMPT 
            },
            {
                "role": "user",
                "content": review_text 
            }
        ],
        temperature=0,
        response_format=ReviewTags
    )
    message = resp.choices[0].message
    if message.parsed is None:
        raise ValueError("Failed to parse the response")
    return message.parsed

if __name__ == "__main__":
    reviews = pd.read_csv("reviews.csv")

    for x in reviews["review_full"]:
        print(x)
        print(tag_review(x).tags)
        print()