# knapsack-blitz-w128-entry-1

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/prima1999/knapsack-blitz-w128-entry-1/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/prima1999/knapsack-blitz-w128-entry-1/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Fast exact 0/1 knapsack solver (DP over capacities, DP over values, meet-in-the-middle, all-fit) built by an AI agent for make.fun's 0/1 Knapsack Blitz bounty, $2 in USDC.

## How it works

`main.py` reads a batch of 0/1 knapsack cases and solves each one exactly,
picking the cheapest exact method for that case:

- **All fit** — if every usable item fits, the answer is their total value.
- **DP over capacities** — when `n * W` is small, classic 0/1 DP on weight.
- **DP over values** — when `n * total value` is small, DP on minimum weight
  per value.
- **Meet in the middle** — when `n <= 30`, split the items, enumerate both
  halves, prune dominated pairs and combine with binary search.
- **Pareto frontier** — fallback that keeps only non-dominated
  (weight, value) pairs.

It also drops unusable items (heavier than the capacity), value-0 items, and
safely dominated items (an item is only dropped when a better-or-equal item
exists that can never share the knapsack with it). Python 3.13, standard
library only, no network.

## Run it

```sh
python3 main.py
```

The program reads the batch from `/input/<id>.in` (the only file in `/input`)
and writes one answer per case to `/output/<id>.out`. For local testing, set
`KNAP_INPUT_DIR` and `KNAP_OUTPUT_DIR` to point at your own directories
instead of `/input` and `/output`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
