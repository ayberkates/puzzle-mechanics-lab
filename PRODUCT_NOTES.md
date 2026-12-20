# Product notes: decision quality and difficulty calibration

## Observed results

The same 500 seeds were evaluated per strategy at each of three move budgets. At 15 moves, goal-first completed 7.0% of episodes, max-clear 4.6%, and random 0%. At 20 moves, the corresponding rates were 16.6%, 11.6%, and 0.2%. At 10 moves, max-clear narrowly exceeded goal-first (1.6% vs 1.0%); this does not establish a reliable policy reversal. Goal-first removes more targets per move on average, but limited future planning and randomness can change the outcome. A 45-red-block goal appears too demanding for most of these simulated strategies.

## Product decision

Before testing a recommendation feature, calibrate the level. Run a grid of target counts (e.g. 25, 35, 45), move budgets (10, 15, 20) and special-tile probabilities (3%, 6%, 9%). Choose a difficulty band only after studying real completion curves, player segments and the level's intended position in progression. The simulator can narrow candidates; it cannot establish a production setting.

## Proposed live experiment (not performed)

Hypothesis: optional goal-aware hints after repeated failed attempts improve level completion without harming engagement or perceived autonomy.

- Randomize eligible players at player level, with persistent assignment: control = existing experience; treatment = optional hint after a pre-defined failure threshold.
- Primary metric: completion within the next three attempts, measured per eligible randomized player, analyzed intention-to-treat.
- Secondary: attempts to completion, hint acceptance, and target blocks cleared per move.
- Guardrails: D1/D7 retention, session abandonment, booster usage, and revenue per eligible player; monitor player complaints.
- Pre-register minimum detectable effect, baseline rate, sample size, analysis window and guardrail thresholds; avoid repeatedly peeking at significance. Check sample-ratio mismatch and telemetry integrity.
- Roll out only if the primary metric improves by a practically meaningful amount and guardrails remain acceptable.

## Limitations and next engineering work

Synthetic boards, sampled power-ups rather than earned ones, no obstacles or real economy, no human behavior, no actual retention measurement, and no verification of commercial game mechanics. Policy rankings may change with alternative assumptions. Add multi-step search, generated special tiles, obstacle objectives, calibration against legitimate telemetry, and sensitivity checks before treating this as a real design tool.
