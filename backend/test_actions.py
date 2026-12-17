from actions import suggest_actions

reviews = [
    {"review_id": "r1", "tags": [{"theme": "location", "sentiment": "negative", "evidence": "hard to find"}]},
    {"review_id": "r2", "tags": [{"theme": "food", "sentiment": "negative", "evidence": "too oily"}]},
]

print(suggest_actions(reviews))