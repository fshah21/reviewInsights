import json
from pydantic import BaseModel
from tag_review import client 

class Action(BaseModel):
    theme: str
    action: str
    review_ids: list[str]

class ActionsList(BaseModel):
    actions: list[Action]

PROMPT = """You advise a restaurant owner.
You get their top complaint themes, each with review IDs and short customer quotes.

Suggest one action per theme:
- Focus on the most common problem in the quotes. Leave out minor points.
- Make it specific, and something the owner can do this month.
- Every part of the action must be supported by the reviews you list.
- Use only the quotes. Do not invent problems, causes or numbers.
- Do not assume anything about how the restaurant works, such as bookings or delivery.
- Write one or two plain sentences. Start with what to do, not with "This month".
- theme must be copied exactly from the input.
- review_ids lists up to 3 reviews that support the action best."""

def collect_complaints(reviews: list[dict]):
    complaints = {}
    for review in reviews:
        for tag in review["tags"]:
            if tag["sentiment"] == "negative":
                theme = complaints.setdefault(tag["theme"], {})
                theme[review["review_id"]] = tag["evidence"]
        
    top = sorted(complaints.items(), key=lambda item:len(item[1]), reverse=True)
    return dict(top[:3])

def suggest_actions(reviews: list[dict]):
    complaints = collect_complaints(reviews)
    if not complaints:
        return []

    resp = client.chat.completions.parse(
        model="gpt-6-luna",
        reasoning_effort="none",
        messages=[
            {
                "role": "system",
                "content": PROMPT
            },
            {"role": "user", "content": json.dumps(complaints)},
        ],
        response_format=ActionsList
    )

    result = resp.choices[0].message.parsed
    if not result:
        return []

    checked = []
    for item in result.actions:
        quotes = complaints.get(item.theme, {})
        real_ids = [i for i in item.review_ids if i in quotes]
        if real_ids: 
            checked.append({
                "theme": item.theme,
                "action": item.action,
                "complaints": len(quotes),
                "quotes": [quotes[i] for i in real_ids[:3]]
            })
    return checked
    

    
