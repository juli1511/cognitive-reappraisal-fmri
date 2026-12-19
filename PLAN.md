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


## Amendment 2, 2026-12-13 (before any group-level or contrast analysis)

Diagnostics were run on sub-01 and sub-02 only. Disclosure: by this point the region means of the two contrasts for sub-01 and sub-02 had been printed and seen (two single participants; none of the decisions below uses them). From now on the script writes these values to file and does not print them.

### Findings

- The coverage rule in Amendment 1 (80% of a region inside the functional field of view) cannot discriminate. The field of view is a bounding box that contains both regions entirely for every participant (100%).
- The inferior frontal gyrus has valid model data in 83.1% (sub-01) and 61.7% (sub-02) of its voxels. The amygdala has 99% to 100%. The region lies fully inside template tissue. Missing voxels sit at the lateral edge: median distance to the nearest valid voxel is 2 mm (sub-01) and 3 mm (sub-02), maximum 7 mm, about one or two functional voxels (3.4375 mm). This is consistent with an edge effect on a thin cortical region, not a missing block of brain.
- Rigid functional-to-T1w alignment is kept. A similarity transform found a scale of 0.96 and raised coverage only from 52% to 65%, so it was not adopted.

### Decisions

- Coverage is the percentage of a region's voxels with valid model data in at least one usable session. It is reported for every participant and region.
- A participant is excluded if coverage is below 50% in either region. This threshold was chosen after seeing the coverage of sub-01 and sub-02, and before seeing any contrast result.
- Region means are computed over voxels with valid data, and the number of voxels is reported per participant.
- Sensitivity analysis: repeat the two main tests keeping only participants with coverage of at least 70% in both regions.
- Head motion measure: mean framewise displacement (FD, in mm) returned by `ants.motion_correction` over all volumes of a session. A session is excluded if this mean exceeds 0.5 mm. The definition of ANTs' FD will be checked and reported.

- 
## Amendment 3, 2026-12-16 (before any group-level analysis)

All 15 participants (sub-01 to sub-15) were processed and passed the exclusion rules. No group statistic has been computed yet.

### Quality check (Look_Neg_Stim minus Look_Neutral_Stim)

One-sample t-test across participants on each participant's region mean, in two regions: visual cortex (Harvard-Oxford lateral occipital cortex, both divisions, plus occipital pole, both sides, at least 25% probability) and the amygdala. Expected: more activity in visual cortex, possibly in the amygdala. Reported whatever the outcome. If no visual effect appears, timing, regions and model are checked and any change is documented here before the main contrast is computed. No change is made based on the main contrast.

### Main tests (Reapp_Neg_Stim minus Look_Neg_Stim), alpha = 0.025 each

- Inferior frontal gyrus: one-sample two-sided t-test on participant means. Reported: mean, standardized effect (dz), 97.5% confidence interval.
- Amygdala: the same two-sided t-test, plus an equivalence test (two one-sided tests, TOST) with bounds of dz = -0.5 and +0.5, computed with the noncentral t distribution, alpha = 0.025 for each one-sided test. Possible conclusions: increases, decreases, equivalent, or inconclusive.

### Sensitivity analysis

Repeat both main tests keeping only participants with at least 70% coverage in both regions (all except sub-02).


## Amendment 4, 2026-12-17 (before re-running the analysis)

### What happened

After processing 15 participants, the quality check (Look_Neg_Stim minus Look_Neutral_Stim) showed no visual cortex effect. A technical diagnostic on sub-01 run-01 (all images versus baseline, which compares none of the study's conditions) found a strong effect in native space, but 0 voxels in visual cortex after normalization to MNI and thousands in the frontal pole. The functional files carry no orientation information (qform and sform codes are 0), so the anterior-posterior axis was most likely inverted. A rigid alignment cannot correct this.

### Decision

Of the 8 possible axis flips of the functional image, the choice was made by mutual information between the aligned functional mean image and the participant's T1w. Flipping the y axis (anterior-posterior) and flipping y and x were the best fits (-0.3232 and -0.3242, a tie). The flip of y alone is adopted for all participants. This choice was confirmed, not made, by the voxel counts of the technical contrast (about 2,800 voxels in visual cortex and 22 in the frontal pole after the y flip). Left and right remain indistinguishable, so no left-right claim is made.

### Changes

- The y axis of every functional image is flipped before motion correction. Results are written to a new folder and the earlier results are discarded.
- A technical contrast (all images versus baseline) is added and saved for every participant. It is reported as a check, never used to choose between participants. If any participant shows more voxels above z = 3.1 in the frontal pole than in visual cortex, that participant is flagged, and both main tests are also reported without them.
- The quality-check result from the first run (no visual effect) was obtained with an incorrect orientation. It is discarded and will be reported as a failed first attempt.

### Disclosure

Before this amendment, the following were seen: region means of the control and main contrasts for sub-01 and sub-02 (earlier printed), the control contrast (Look_Neg_Stim minus Look_Neutral_Stim) of sub-01 run-01 in the diagnostics (z range and voxel counts), and the control group means of the first run (visual, amygdala). The main contrast (Reapp_Neg_Stim minus Look_Neg_Stim) has not been analyzed for any group-level statistic. No decision above used it.

### Unchanged

Hypothesis, thresholds, equivalence margin, exclusion rules (session motion 0.5 mm, participant coverage below 50% in either region, fewer than 4 usable sessions), region definitions, and the main and sensitivity tests of Amendment 3.


## Amendment 5, 2026-12-19 (before orientation test)

### Correction to Amendment 4

The y-flip adopted in Amendment 4 rested on one run of one participant and on a tie in alignment fit. A full run of the pipeline with that flip on sub-01 and sub-02 (12 runs) did not place the all-images-versus-baseline effect in visual cortex (0 to 64 voxels per run, versus 441 to 3,973 in the frontal pole). A test of all 48 axis orders and flips on sub-01 run-02 found the three best fits tied (mutual information -0.3218, -0.3205, -0.3196): flips of x and y, flip of y, and swap of x and y with no flip. The choice in Amendment 4 is therefore not confirmed.

### Orientation test and decision rule (fixed before running)

The three tied candidates and a no-flip control are run through the full pipeline (motion correction, alignment, model) on sub-01 run-02, sub-02 run-01 and sub-04 run-02. For each, the all-images-versus-baseline contrast is thresholded at z = 3.1 and voxels are counted in visual cortex and in the frontal pole after normalization to MNI. This contrast compares none of the study conditions with each other and uses no result of the main contrast.

- A candidate passes a run if it has more voxels in visual cortex than in the frontal pole.
- The adopted orientation is the candidate that passes the most runs. Ties are broken by the largest total of (visual cortex voxels minus frontal pole voxels) across the three runs.
- If no candidate passes at least 2 of 3 runs, the orientation is declared unresolved and the analysis is not continued with ds000108 as planned.


## Amendment 6, 2026-12-19 (before re-running the analysis)

### Outcome of the orientation test (rule of Amendment 5 applied as written)

Four configurations were run through the full pipeline on sub-01 run-02, sub-02 run-01 and sub-04 run-02, using the all-images-versus-baseline contrast (voxels above z = 3.1 after normalization to MNI, visual cortex versus frontal pole).

- No change to the array (control): passes 3 of 3 runs (1958 vs 6, 796 vs 3, 2638 vs 6 voxels), total difference +5377.
- Swap of x and y with no flip: passes 3 of 3 runs, total difference +401.
- Flip of y: passes 0 of 3 (total -7262). Flip of x and y: passes 0 of 3 (total -5302).

By the rule (most runs passed, ties broken by total difference), the control configuration is adopted.

### Decision

Each functional image is read as stored, with no flip and no axis reordering, and rebuilt with a plain header that has only the voxel sizes (no origin, no rotation). The y flip of Amendment 4 is withdrawn: it was a wrong decision based on one run and a tie. The reason the file's original header failed with ANTs has not been established. Left and right remain indistinguishable, so no left-right claim is made.

### Changes

- All 15 participants are re-run into a new results folder. All earlier results and all earlier motion values are discarded, including session exclusions based on them.
- Framewise displacement values were stable (0.055 to 0.067 mm) in the adopted configuration and jumped in 4 of 9 runs of the other configurations. This is reported as an observation only.
- The technical contrast (all images versus baseline) remains a check for every participant, with the flagging rule of Amendment 4.

### Disclosure

In addition to what was disclosed in Amendment 4: the group means of the control contrast from the first run (visual cortex -0.003, amygdala 0.059), which came from a wrong orientation, and the voxel counts of the technical contrast per run for sub-01 and sub-02. The main contrast (Reapp_Neg_Stim minus Look_Neg_Stim) has not been analyzed at group level.

### Unchanged

Hypothesis, thresholds, equivalence margin, exclusion rules (session motion 0.5 mm, participant coverage below 50% in either region, fewer than 4 usable sessions), region definitions, and the tests of Amendment 3.
