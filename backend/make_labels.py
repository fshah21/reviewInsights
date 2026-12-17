import pandas as pd

THEMES = ["food", "hygiene", "service", "ambience", "price", "location", "other"]

df = pd.read_csv("reviews.csv").iloc[100:]
low = df[df["rating"] <= 3].sample(15, random_state=1)
high = df[df["rating"] >= 4].sample(15, random_state=1)
sheet = pd.concat([low, high]).sample(frac=1, random_state=1)
sheet = sheet[["review_id", "review"]]

for theme in THEMES:
    sheet[theme] = ""

sheet.to_csv("labels.csv", index=False)