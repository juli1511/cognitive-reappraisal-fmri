# Analysis plan (fixed before analyzing)

Date: 2026-12-12
Project: Reacting and Questioning, cognitive reappraisal with fMRI (ds000108)

## Hypothesis

When a person reinterprets a negative image, prefrontal cortex activity will increase (executive control). The amygdala will stay the same, because one emotion is replaced by another. The person will feel less bad (this part cannot be tested without the ratings).

## Verified data

- 34 participants, 200 sessions with both images and an events table.
- Participants 24, 28, 29, and 34 have 5 sessions; the other 30 have 6.
- 799 image events (`_Stim`) per condition across those 200 sessions.

## Conditions (actual names in the files)

| Name in the file | Meaning |
| --- | --- |
| Look_Neutral_Stim | Looking at a neutral image |
| Look_Neg_Stim | Looking at a negative image |
| Reapp_Neg_Stim | Reinterpreting a negative image |

The suffixes mark the stage of a trial: `_Cue` (instruction, 2 s), `_Stim` (image, 8 s), `_Ant` (4 s wait), and `_Rating` (rating screen).

## Decisions

| Decision | Proposal |
| --- | --- |
| Main comparison | Reapp_Neg_Stim minus Look_Neg_Stim |
| Prefrontal region | Inferior frontal gyrus, both sides (ventrolateral) |
| Second region | Amygdala, both sides |
| Region definition | Harvard-Oxford atlas, chosen without looking at results |
| Exclude a session | Mean head motion above 0.5 mm |
| Exclude a participant | Fewer than 4 usable sessions |
| Two main tests | Threshold of 0.025 for each |
| "The amygdala stays the same" | Equivalence test with a margin of d = 0.5 |

## Quality check beforehand

Before looking at the main comparison: Look_Neg_Stim versus Look_Neutral_Stim at the group level. More activity is expected in visual regions and possibly in the amygdala.

## Exploratory

The whole-brain map (FDR, q < 0.05) and anything that appears outside the two regions are reported as exploratory.
