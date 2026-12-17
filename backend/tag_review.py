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

PROMPT_V1 = """Tag this restaurant review.
Create one tag per theme and sentiment the customer actually mentions.
If more than one same combination of theme + sentiment appears, group them in one and 
join the evidence phrases together.
There should never be more than one theme + sentiment combination in the answer. 
Evidence must be an actual phrase from the review."""

PROMPT_V2= """Tag this restaurant review.

Themes:
- food: taste, quality, portions or variety of dishes
- service: the restaurant's own staff, waiting time, wrong or forgotten orders
- ambience: decor, seating, crowding, noise, how the place feels
- price: cost or value for money
- hygiene: cleanliness, food safety, staff gloves or masks
- location: how easy it is to find or get to, parking
- other: a specific point that fits none of the above

Rules:
- At most one tag per theme and sentiment.
- Only tag opinions about this restaurant, not other places or people.
- The evidence must itself contain the praise or complaint. A plain fact, such as an address, is not an opinion.
- Judge each theme on its own. A happy review does not make every theme positive.
- Unpleasant conditions, such as cramped or hard to find, are negative even if described calmly.
- A wait is negative only if the customer minds it. An acceptable wait is not praise.
- Do not tag general recommendations such as "must visit".
- evidence is one continuous phrase of at most 12 words, copied exactly.
- If the text is spam or not a review, return no tags."""

PROMPT = PROMPT_V2

def tag_review(review_text: str) -> ReviewTags:
    resp = client.chat.completions.parse(
        model="gpt-6-luna",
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
        response_format=ReviewTags,
        temperature=0,
        reasoning_effort="none"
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