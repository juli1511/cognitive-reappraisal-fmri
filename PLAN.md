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



## Amendment, 2026-12-13 (before any outcome analysis)

Work done so far: file inspection, a timing test of motion correction, an alignment check, and an atlas coverage check, all on participant sub-01. No condition contrast has been computed.

### What changed and why

- **No preprocessed data exist for ds000108.** The dataset contains only raw functional images (`bold`), one T1w image per participant, and event tables. Preprocessing is therefore done by us, with ANTs: motion correction (rigid), functional-to-T1w alignment (rigid), and T1w-to-MNI normalization (SyN).
- **Order of steps.** The first-level model is fitted in each participant's original functional space. Only the resulting contrast map is resampled to MNI at the end. This avoids resampling every volume and keeps computation feasible.
- **Left and right cannot be guaranteed.** The functional files have no orientation information (qform and sform codes are 0), as the dataset notes warn. Both main tests average over both hemispheres, so they are not affected. No claim about left versus right will be made, including in the whole-brain map.
- **Region definitions.** Harvard-Oxford probabilistic atlas (bundled with the `atlasreader` package), voxels with at least 25% probability.
  - Amygdala: `Left_Amygdala` and `Right_Amygdala`.
  - Inferior frontal gyrus: `pars_triangularis` and `pars_opercularis`, both hemispheres. The atlas splits the ventrolateral region into these two parts.
- **New exclusion rule.** A participant is excluded if less than 80% of either region lies inside their functional field of view.
- **Sample.** Because processing is slow on free Colab, the main analysis starts with the first 15 participants by number among those with all 6 usable sessions (sub-01 to sub-15). It may be extended in numeric order if time allows. Participants are never chosen based on results.
- **Signal quality.** Temporal signal quality in the amygdala will be reported. Any exclusion rule based on it must be added here before results are looked at.

### Not changed

Hypothesis, main comparison (Reapp_Neg_Stim minus Look_Neg_Stim), thresholds (0.025 for each of the two tests), equivalence margin (d = 0.5), session exclusion (head motion above 0.5 mm), and the exploratory status of the whole-brain map.
