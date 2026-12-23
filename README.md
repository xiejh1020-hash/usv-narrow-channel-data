# Supplementary data for clearance-guarded steering refinement

This package contains simulation outputs. It contains no field measurements or raw ROS logs. Run `python3 reproduce.py` from an extracted copy with NumPy and SciPy to reproduce the principal paired differences and percentile intervals. Each comparison reports the first method minus the second. The code uses 10,000 paired resamples with a fixed random seed.

## Reading the files

In the integrated comparisons, the archived code Off131 (budget batch) denotes Unrefined-131 in the article, which reallocates three refinement evaluations to random sampling. In the nominal batch, Unfiltered denotes Raw, which omits the causal pose filter.

- missions_2640.csv identifies a mission by cohort, batch, arm and seed. There are 132 cells of 20 missions, with 220 unique random seed values. Seed reuse supports comparisons within batches. Repeated exposures are dependent.
- Status is held, violation, column or timeout. Success equals one only after the full transit and terminal hold pass all checks. Path and pair are mission RMSE in mm. TV is dimensionless motor command variation. Bank and gap are mission minima in m. The script prints their differences in mm. Time is measured in s. Non-completions enter clearance analyses and completion counts. Tracking, pair error, TV and time comparisons use joint successes.
- integrated_summary.csv and joint_delay_summary.csv retain workload and timing totals. Jitter is peak absolute deviation of hold time from 200 ms. Times ending in ms are per planner solve. Late counts command installations over 200 ms after release. Solve_late excludes the artificial planner sleep. execution.csv records the sensing-to-screen interval in ms.
- The historical fallback studies code Guard+L as Local and MPPI+L as MPPIlocal. For the main comparison use the local_feedback trials and only the holdout batch of early_feedback. Earlier cohorts were repeated in the latter study. Select each seed once. Within integrated, the arms Guard, MPPI and SMPPI all enable local feedback. Integrated and joint_delay release tests all use Guard+L. The earlier main release tests involve the single-model controller.
- Numbers 1100, 1140, 1200, 1220 and 1260 denote the first seed of each mismatch cohort. The 60-pair subset comprises the last three. It overlaps the 80-pair historical comparison and is retrospective. The separate timing diagnostic on 1280–1299 is excluded from search comparisons.
- In paired_effects.csv and additional_effects.csv, A and B are the two arms, d denotes mean difference and lo and hi are the 95% limits. Unlike the screen output, raw bank and gap differences in these tables are in m. The per-batch solver quantiles come from individual planner logs and cannot be reconstructed from mission averages alone.
- The two trace files show nominal vessel motion and mismatch flow reconstruction. Blank or NaN estimates correspond to unprocessed or initial frames. The thrust columns in N represent lagged simulated outputs. Heading is in radians. Command samples are dimensionless.

OpenAI Codex (GPT-6) assisted with software coding and analysis script preparation. See the Acknowledgements section of the article for the full declaration of generative AI use.

