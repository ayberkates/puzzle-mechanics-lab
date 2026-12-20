# Puzzle Mechanics Lab

An independent, Toon Blast-inspired simulation project for exploring puzzle level difficulty and decision quality through reproducible experiments. It does **not** implement proprietary game rules or use real player data.

**[Open the interactive dashboard](index.html)** (download and open locally, or enable GitHub Pages from the repository root).

## Product question

How do move budgets and player decision policies affect completion of a target-collection level? Can prioritizing the objective instead of maximizing immediate board clearance improve success?

## Reproduce

Python 3.10+; standard library only. From the repository root:

```sh
python -m unittest discover -s tests -v
python experiment.py --n 500
python dashboard.py
python demo.py --seed 42
```

Open `index.html` in a browser after generating the dashboard. The terminal demo lets you inspect each recommended move. Board symbols: R red, G green, U blue, Y yellow, P purple; H horizontal rocket, V vertical rocket, B bomb.

## Model

- 9×9 board, five colors, four-neighbor connected groups (minimum size 2).
- Row/column rockets, 3×3 bombs, adjacent double rockets, double bombs (5×5), and rocket–bomb combinations (three rows plus three columns); affected specials trigger chain reactions.
- Gravity and random refill; each new tile has 6% chance of being a special. Specials are sampled rather than earned, and combo anchors follow row-major order. These are intentional toy-model assumptions, not claims about Toon Blast.
- Goal: clear 45 red blocks within 10, 15, or 20 moves. No reshuffle on dead boards.
- Random policy samples uniformly over enumerated actions (not human taps); max-clear chooses largest immediate blast; goal-first maximizes immediate red blocks, breaking ties by blast size. Both are one-step heuristics, not globally optimal solvers.

## Experiment

500 seeds per budget and policy; 4,500 simulated episodes, with common seeds for initial boards and random streams. After policies diverge, their board states and random consumption can differ. Wilson 95% intervals describe simulation sampling uncertainty in win rate; paired normal-approximation intervals describe differences versus the random policy. They do not cover uncertainty about model validity. Near rare-event boundaries paired normal intervals can be unreliable. Reusing seeds across budgets means results across budgets are correlated.

| Move budget | Random | Max-clear | Goal-first |
|---|---:|---:|---:|
| 10 | 0.0% | 1.6% | 1.0% |
| 15 | 0.0% | 4.6% | 7.0% |
| 20 | 0.2% | 11.6% | 16.6% |

The 20-move goal-first policy achieved a 16.4 percentage-point higher completion rate than random in this synthetic setting. The low absolute win rates indicate the level is hard under these assumptions. Do not generalize this to real players or retention. See [product notes](PRODUCT_NOTES.md) for a proposed validation plan.

## Repository

- `simulator.py`: board, action enumeration, effects, scoring and policies
- `experiment.py`: reproducible experiment, CSV and JSON exports
- `demo.py`: terminal board walkthrough
- `dashboard.py`, `dashboard.template.html`, `index.html`: offline interactive results dashboard
- `tests/`: unit tests
- `results/`: episode data and summary

## Development disclosure

This prototype was developed with AI assistance. Assumptions, implementation and findings should be reviewed and understood before presenting the project as portfolio work.
