# Review Insights

Upload restaurant reviews, and AI tags each one by theme and sentiment, then suggests what the owner should fix first.

**[Live demo](https://review-insights-business.web.app)**: click "See an example" to view results without uploading a file. The first load can take about a minute while the free server wakes up.

![Suggested fixes with supporting quotes, above a chart of complaints and praise by theme](frontend/docs/images/overview.png)

## How it works

1. Upload a CSV with `review_id`, `review`, `rating` and `date` columns. The demo reads the first 50 reviews.
2. An LLM tags each review by theme and sentiment, with a short quote as evidence.
3. The app counts complaints and praise by theme, and the LLM suggests one fix for each of the top three complaint themes.
4. Code checks every suggestion and drops any that doesn't cite a real review with that complaint.

Uploading the same file again returns the saved results instead of paying for the AI calls twice.

## Accuracy

| Setup                                | Precision | Recall |
| ------------------------------------ | --------- | ------ |
| Baseline: gpt-4o-mini, short prompt  | 85-86%    | 78-80% |
| Current: gpt-6-luna, detailed prompt | 91-93%    | 93%    |

Measured on 20 hand-labelled reviews that I also used to choose the setup. A final test on fresh reviews is still to come. How I got here, including what didn't work: [docs/accuracy](docs/accuracy/).

## Built with

- **Backend:** Python, FastAPI, pandas, OpenAI structured outputs
- **Database:** PostgreSQL (Supabase)
- **Frontend:** React, TypeScript, Vite
- **Hosting:** Render and Firebase Hosting

## Data

Example reviews are from [A TripAdvisor Dataset for Dyadic Context Analysis](https://zenodo.org/records/6583422), licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
