import sys
import pandas as pd

df = pd.read_csv('New_Delhi_reviews.csv').drop_duplicates('review_id')
print("rows loaded:", len(df))
print(df["date"].head())

df["rating_review"] = pd.to_numeric(df["rating_review"], errors="coerce")
df["date"] = pd.to_datetime(df["date"].str.strip(), format="%B %d, %Y", errors="coerce")
print("unreadable ratings:", df["rating_review"].isna().sum())
print("unreadable dates:", df["date"].isna().sum())

df = df.dropna(subset=['date', 'review_full'])
df['low'] = df['rating_review'] <= 3

summary = df.groupby('restaurant_name').agg(
    reviews=('review_id', 'count'),
    low=('low', 'sum'),
    avg_rating=('rating_review', 'mean')
)
summary['low_percentage'] = (100 * summary['low'] / summary['reviews']).round(1)
print(summary[summary['reviews'] >= 300].sort_values('low', ascending=False).head(20).to_string())  

picks = ["Karim_s"]
chosen = df[df["restaurant_name"].isin(picks)]

columns = ["review_id", "restaurant_name", "rating_review", "title_review", "review_full", "date"]
chosen[columns].to_csv('reviews.csv', index=False)