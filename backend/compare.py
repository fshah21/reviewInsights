import pandas as pd

from tag_review import tag_review

THEMES = ["food", "service", "ambience", "price", "hygiene", "location", "other"]
LETTERS = {"p": "positive", "n": "negative"}

labels = pd.read_csv("labels.csv", dtype=str, keep_default_na=False, encoding="utf-8-sig").iloc[10:30]
text_column = "review"

correct = extra = missed = 0

for _, row in labels.iterrows():
    yours = set()
    for theme in THEMES:
        for letter, sentiment in LETTERS.items():
            if letter in row[theme].lower():
                yours.add((theme, sentiment))

    result = tag_review(row[text_column])
    ai = {(t.theme, t.sentiment) for t in result.tags if t.sentiment != "neutral"}

    correct += len(yours & ai)
    extra += len(ai - yours)
    missed += len(yours - ai)

    if yours != ai:
        print("\n" + row["review_id"], row[text_column][:80])
        print("  AI missed:", sorted(yours - ai))
        print("  AI extra: ", sorted(ai - yours))

print("\nCorrect:", correct, " Extra:", extra, " Missed:", missed)
print(f"Precision: {correct / (correct + extra):.0%}")
print(f"Recall:    {correct / (correct + missed):.0%}")