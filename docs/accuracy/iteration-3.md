# Accuracy, iteration 3: testing on unseen reviews

**Date:** 17 December 2026
**Model:** gpt-4o-mini (unchanged)
**Question:** does the new prompt from [iteration 2](iteration-2.md) still win on reviews it was not written for?

## Summary

- No. On 20 new reviews, both prompts find about the same share of the correct tags, and the new prompt adds more wrong ones.
- The gain in iteration 2, from 86% to 96% recall, came from fitting the prompt to the 10 reviews I was testing on.
- 7 of the 9 tags the new prompt missed were also missed by the old one, so rewording the prompt is probably not what limits accuracy now.

## Results

20 reviews, labelled by hand before I saw any of the model's tags for them.

**With my original labels (41 correct tags):**

| | Old prompt, run 1 | Old prompt, run 2 | New prompt, run 1 | New prompt, run 2 |
|---|---|---|---|---|
| Correct | 32 | 33 | 31 | 32 |
| Extra | 10 | 8 | 14 | 13 |
| Missed | 9 | 8 | 10 | 9 |
| **Precision** | 76% | 80% | 69% | 71% |
| **Recall** | 78% | 80% | 76% | 78% |

**After fixing 4 labelling mistakes (45 correct tags):**

| | Old prompt, run 1 | Old prompt, run 2 | New prompt |
|---|---|---|---|
| Correct | 36 | 35 | 36 |
| Extra | 6 | 6 | 9 |
| Missed | 9 | 10 | 9 |
| **Precision** | 86% | 85% | 80% |
| **Recall** | 80% | 78% | 80% |

The old prompt has the higher precision with both sets of labels. The gap is only 3 to 5 tags, so I read this as "the new prompt is not better", not as proof that it is worse.

Full output: [runs/](runs/)

## Seen against unseen

| New prompt | Precision | Recall |
|---|---|---|
| The 10 reviews it was written for | 82-84% | 96% |
| 20 unseen reviews, original labels | 69-71% | 76-78% |
| 20 unseen reviews, corrected labels | 80% | 80% |

If I had stopped after iteration 2, I would have reported 96% recall.

## The labels I corrected

When both prompts disagreed with me in the same way, I reread the review. In 4 cases, the review supported the model:

| Review excerpt | Tag I had left out |
|---|---|
| "the meals are very reasonably priced" | price positive |
| "Now days their brand name is bigger then their quality of food" | food negative |
| "Both the mutton and chicken sheeh kebabs were tender and good" | food positive |
| "it could be a bit of struggle to get waiter's attention" | service negative |

I only rechecked places where the model disagreed with me, which tends to push the score up. That is why both sets of results are shown.

## What both prompts get wrong

| Pattern | Review excerpt | Mistake |
|---|---|---|
| Mixed opinions | "people preferring chicken will be disappointed. All Mutton dish are amazing" | Reports the praise, misses the complaint |
| Mixed opinions | "The service is swift , efficient but impersonal" | Misses the complaint |
| Facts as praise | "It's near Jama Masjid, Old Delhi" | location positive |
| Faint praise | "The service was fine" | service positive |

Some of the remaining disagreements are judgement calls, such as "extremely oily but I think that's the point". I labelled that as a complaint, and another person might not.

## What I learned

1. **Test on data the prompt has never seen.** A large improvement on the development reviews disappeared on new ones.
2. **Run everything more than once.** The same prompt moved by up to 4 points between runs.
3. **My labels were part of the error.** 4 of the 24 disagreements in the new prompt's first run were my mistakes.
4. **More rules did not mean better results.** The longer prompt performed no better than the short one.

## Limits of this test

- 20 reviews from one restaurant, labelled by one person.
- The new prompt was run only once with the corrected labels.
- I have now studied these 20 reviews, so they are no longer unseen. The final score needs a fresh set.

## Next

1. Compare a stronger model using the same reviews and labels, since both prompts fail in the same places.
2. Test removing the neutral sentiment, as a separate change.
3. Label a fresh set of reviews for the final score.

---

Review excerpts are from [A TripAdvisor Dataset for Dyadic Context Analysis](https://zenodo.org/records/6583422), licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
