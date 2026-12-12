# Reacting and Questioning: Cognitive Reappraisal with fMRI

## Main question

What changes in the brain when a person reinterprets an unpleasant image instead of just looking at it?

Student replication-style project using public data from OpenNeuro (ds000108, 34 participants). The analysis plan is in `PLAN.md`, fixed before any analysis was run.

## How to reproduce the session count

1. Install the dependencies: `pip install -r requirements.txt`
2. Generate the list of files on AWS (no account needed):

   ```
   aws s3 ls --no-sign-request --recursive s3://openneuro.org/ds000108/ > listado_s3.txt
   ```

3. Download the event files (lightweight) into `data/ds000108`.
4. Run `python main.py`. It writes `sesiones_por_persona.csv`.

The `data/` folder is not uploaded to the repository because of its size.

## Status

- Step 1: environment ready.
- Step 2: sessions per participant counted (200 usable sessions).
- Step 3: plan fixed in `PLAN.md`.
