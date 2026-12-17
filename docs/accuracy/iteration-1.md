# Accuracy, iteration 1: baseline

**Date:** 17 December 2026
**Model:** gpt-4o-mini
**Goal:** find out where the first prompt goes wrong before changing it.

## Summary

- 4 of 10 reviews had every tag right.
- Food and price had no mistakes. All 8 mistakes were in ambience, location and service.
- The model mostly fails in two ways: it reads mild complaints as neutral, and it treats plain facts as praise.

## How I tested

1. I sampled reviews of one restaurant, half with 1 to 3 stars and half with 4 or 5, so that complaints were well represented.
2. I labelled 10 by hand. For each theme, I marked praise, complaint, both or not mentioned.
3. I ran the model on the same 10 and compared its tags with mine.

## Prompt

```
Tag this restaurant review.
Create one tag per theme and sentiment the customer actually mentions.
If more than one same combination of theme + sentiment appears, group them in one and
join the evidence phrases together.
There should never be more than one theme + sentiment combination in the answer.
Evidence must be an actual phrase from the review.
```

The themes were food, service, ambience, price, hygiene, location and other. The prompt named them only through the output schema and did not define them.

## Results

I recorded every tag for 6 of the 10 reviews, which gives these counts:

|                           | Count |
| ------------------------- | ----- |
| Correct tags              | 17    |
| Wrong tags the model gave | 4     |
| Tags the model missed     | 3     |

| Metric    | Score         | Meaning                               |
| --------- | ------------- | ------------------------------------- |
| Precision | 17 / 21 (81%) | How often a tag it gives is right     |
| Recall    | 17 / 20 (85%) | How many of the correct tags it finds |

Neutral tags are not counted. A tag with the wrong sentiment counts as both wrong and missed.

## What it got wrong

| Review excerpt                                         | Correct           | Model said        | Mistake         |
| ------------------------------------------------------ | ----------------- | ----------------- | --------------- |
| "at best it is like a cafeteria with air conditioning" | ambience negative | ambience neutral  | Wrong sentiment |
| "some of the seatings are really cramped"              | ambience negative | ambience neutral  | Wrong sentiment |
| "there are a range of rooms to sit in"                 | no ambience tag   | ambience positive | Extra tag       |
| "this hard to find Delhi landmark"                     | location negative | no location tag   | Missed          |
| "There are much better restaurant around there"        | no location tag   | location negative | Extra tag       |
| "took us over an hour to get to"                       | location negative | location positive | Wrong sentiment |
| "had to wait for a table but not to long"              | no service tag    | service positive  | Extra tag       |
| "the food was definitely worth it"                     | no service tag    | service positive  | Extra tag       |

| Theme                       | Mistakes |
| --------------------------- | -------- |
| Ambience                    | 3        |
| Location                    | 3        |
| Service                     | 2        |
| Food, price, hygiene, other | 0        |

## Why

- **Themes were never defined.** The model used `location` for a comment about other restaurants, and for the restaurant's address.
- **Facts were treated as opinions.** The evidence for `location positive` was "the main branch is opposite the Jama Masjid Mosque", which is not praise.
- **A happy review pulled every theme up.** In a 5-star review, it gave `service positive` using a quote about the food.
- **Calm complaints were missed.** "Really cramped" was tagged as neutral.
- **Some quotes were not word for word.** The prompt asked the model to join evidence phrases, so it sometimes merged separate parts of a review into one long quote. That makes the evidence harder to check.

## Labelling rules I settled on

Labelling was harder than I expected, and I changed some of my own labels along the way. These rules came out of the unclear cases:

- Food includes portion size.
- A wait is negative only if the customer minds it.
- "Hard to find" is always location negative, even in a happy review.
- Opinions about other restaurants do not count.
- "Don't expect anything fancy" is negative only if the customer sounds let down.

## Limits of this test

- 10 reviews is far too few for a reliable score. This round was for finding patterns.
- I settled some labels after seeing the model's answer, which may make the scores look better than they are.
- These reviews will be used to improve the prompt, so they cannot be used for the final score.

## Next

1. Define every theme in the prompt, and say that a fact is not an opinion.
2. Run the new prompt on the same reviews and compare.
3. Measure the final version on a larger set of unseen reviews, labelled before looking at the model's tags.

---

Review excerpts are from [A TripAdvisor Dataset for Dyadic Context Analysis](https://zenodo.org/records/6583422), licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
