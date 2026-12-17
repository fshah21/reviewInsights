# Accuracy, iteration 2: define the themes

**Date:** 17 December 2026
**Model:** gpt-4o-mini (unchanged)
**Change:** a new prompt. The reviews, labels and output schema stayed the same.

## Summary

- Recall rose from 86% to 96%. The model now misses 1 tag, down from 4.
- Precision fell slightly, from 86% to 82-84%. It gives 5 or 6 extra tags, up from 4.
- The model has gone from missing complaints to tagging a little too much. I prefer that: an owner can dismiss a wrong tag, but cannot act on a complaint they never see.
- These are the same 10 reviews the prompt was written to fix, so this is not yet proof that it works on new reviews.

> **Update:** the improvement did not hold on new reviews. See [iteration 3](iteration-3.md).

## Results

I ran each prompt twice, because the model does not give identical answers every time.

| | Old prompt, run 1 | Old prompt, run 2 | New prompt, run 1 | New prompt, run 2 |
|---|---|---|---|---|
| Correct | 24 | 24 | 27 | 27 |
| Extra | 4 | 4 | 5 | 6 |
| Missed | 4 | 4 | 1 | 1 |
| **Precision** | 86% | 86% | 84% | 82% |
| **Recall** | 86% | 86% | 96% | 96% |
| Reviews fully right | 4 of 10 | 4 of 10 | 6 of 10 | 5 of 10 |

There are 28 correct tags in total, so one tag is worth about 3 to 4 points. The recall gain is 3 tags. The precision drop is 1 or 2 tags, which is close to the normal variation between runs.

## What I changed

The old prompt listed no definitions. The new one defines every theme and adds rules based on the mistakes in [iteration 1](iteration-1.md).

```
Tag this restaurant review.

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
- If the text is spam or not a review, return no tags.
```

## What it fixed

| Review excerpt | Before | Now |
|---|---|---|
| "at best it is like a cafeteria with air conditioning" | ambience complaint missed | Found |
| "some of the seatings are really cramped" | ambience complaint missed | Found |
| "this hard to find Delhi landmark" | location complaint missed | Found |
| "took us over an hour to get to" | location tagged as positive | Tagged as negative |

## What is still wrong

| Review excerpt | Mistake | Runs |
|---|---|---|
| "had to wait for a table but not to long" | extra service positive | Both |
| Same review | extra ambience positive | Both |
| "there are a range of rooms to sit in" | extra ambience positive | Both |
| "suffered no negative consequences, a testament to the kitchen" | hygiene praise missed | Both |
| "There are much better restaurant around there" | extra location negative | Both |
| "some of the seatings are really cramped" | extra location negative | Both |
| "took us over an hour to get to" | extra service negative | Run 2 only |

The first and fifth each had a rule written for them, and the model still got them wrong. Adding a rule to a prompt does not guarantee that it is followed.

The hygiene miss is new. The old prompt found it in both runs.

## Limits of this test

- The prompt was written to fix these 10 reviews, so it should be expected to score well on them.
- 10 reviews with 28 tags is a small sample.
- I settled some of the labels after seeing the model's answers in iteration 1.

## Next

1. Leave the prompt alone. More changes would only fit it to these 10 reviews.
2. Label 20 new reviews without looking at the model's tags, and score both prompts on them.
3. Test removing the neutral sentiment, as a separate change.

---

Review excerpts are from [A TripAdvisor Dataset for Dyadic Context Analysis](https://zenodo.org/records/6583422), licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
