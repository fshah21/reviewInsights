# Review Insights

Upload restaurant reviews, and AI tags each one by theme and sentiment, so an owner can see what customers praise and complain about.

![Suggested fixes with supporting quotes, above a chart of complaints and praise by theme](docs/images/overview.png)

## Accuracy

| Setup                                | Precision | Recall |
| ------------------------------------ | --------- | ------ |
| Baseline: gpt-4o-mini, short prompt  | 85-86%    | 78-80% |
| Current: gpt-6-luna, detailed prompt | 91-93%    | 93%    |

Measured on 20 hand-labelled reviews that I also used to choose the setup. A final test on fresh reviews is still to come. How I got here, including what didn't work: [docs/accuracy](docs/accuracy/).

## Built with

FastAPI, React, OpenAI structured outputs
