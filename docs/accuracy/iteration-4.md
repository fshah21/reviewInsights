# Accuracy, iteration 4: a new model

**Date:** 17 December 2026
**Change:** gpt-4o-mini to gpt-6-luna
**Reviews:** the same 20 as [iteration 3](iteration-3.md), with the same corrected labels (45 correct tags)

## Why I changed the model

- Both prompts failed in mostly the same places on gpt-4o-mini, so more rewording seemed unlikely to help.
- gpt-4o-mini is due to be [shut down on 14 January 2027](https://developers.openai.com/api/docs/deprecations), so the app needed a replacement anyway. This test set let me choose it by measuring.

## Summary

- The best setup is gpt-6-luna without reasoning, using the longer prompt from iteration 2: **91-93% precision and 93% recall**, up from 85-86% and 78-80%.
- The longer prompt did not help gpt-4o-mini, but it helped gpt-6-luna a lot.
- Turning reasoning on did not help.
- I have now looked at these 20 reviews many times, so this is not the final score.

## Results

| Model                 | Reasoning | Prompt   | Correct | Extra | Missed | Precision | Recall  |
| --------------------- | --------- | -------- | ------- | ----- | ------ | --------- | ------- |
| gpt-4o-mini, run 1    | n/a       | Short    | 36      | 6     | 9      | 86%       | 80%     |
| gpt-4o-mini, run 2    | n/a       | Short    | 35      | 6     | 10     | 85%       | 78%     |
| gpt-4o-mini           | n/a       | Long     | 36      | 9     | 9      | 80%       | 80%     |
| gpt-6-luna            | none      | Short    | 42      | 13    | 3      | 76%       | 93%     |
| gpt-6-luna            | low       | Short    | 40      | 16    | 5      | 71%       | 89%     |
| **gpt-6-luna, run 1** | **none**  | **Long** | **42**  | **4** | **3**  | **91%**   | **93%** |
| **gpt-6-luna, run 2** | **none**  | **Long** | **42**  | **3** | **3**  | **93%**   | **93%** |

Full output: [runs/](runs/)

## What happened

1. **The new model found more.** With the short prompt, missed tags fell from 9 to 3. It caught mixed opinions that gpt-4o-mini kept missing, such as "The service is swift , efficient but impersonal".
2. **It also tagged too much.** Extra tags rose from 6 to 13.
3. **The long prompt fixed that.** Its rules are mostly about what not to tag, such as "a plain fact is not an opinion". Extra tags fell from 13 to 3 or 4, and no correct tags were lost.

## What is still wrong

These happened in both of the final runs:

| Review                                                       | Mistake                                |
| ------------------------------------------------------------ | -------------------------------------- |
| "Karim draws the biggest crowd"                              | ambience praise missed                 |
| "Must eat once"                                              | food praise and hygiene warning missed |
| "The service is swift , efficient but impersonal"            | extra service positive                 |
| Same review, "small crowded lanes is part of the experience" | extra location negative                |
| "This place is dirty even at indian standards"               | extra tag under other                  |

Some of these are judgement calls where another person might agree with the model.

## What I learned

1. **A prompt has to be tested with the model that will use it.** In iteration 3, I concluded that the longer prompt was no better. That was true only for gpt-4o-mini.
2. **More reasoning is not always better.** For short, focused tagging, it added wrong tags.
3. **A test set pays off when something changes.** Replacing a retiring model took a few runs instead of guesswork.

## Limits of this test

- 20 reviews from one restaurant, labelled by one person.
- I chose this setup because it scored best on these reviews, so the score is probably a little optimistic.
- The gpt-4o-mini long prompt and the first two gpt-6-luna setups were each run only once here.

## Next

1. Keep this setup fixed: gpt-6-luna, no reasoning, long prompt.
2. Label a fresh set of reviews, without looking at any model's tags, and score it once. That is the number I will report.

---

Review excerpts are from [A TripAdvisor Dataset for Dyadic Context Analysis](https://zenodo.org/records/6583422), licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
