"""Exact 0/1 knapsack solver.

Reads one batch of cases from /input/<id>.in and writes one answer per case
to /output/<id>.out. For local testing, KNAP_INPUT_DIR and KNAP_OUTPUT_DIR
override the two directories.
"""

import os
from bisect import bisect_right


def _input_file():
    """Return the path and name of the single file in the input directory."""
    root = os.environ.get("KNAP_INPUT_DIR", "/input")
    for name in sorted(os.listdir(root)):
        path = os.path.join(root, name)
        if os.path.isfile(path):
            return path, name
    raise FileNotFoundError("no input file in " + root)


def _dp_capacity(items, cap):
    """Best value per capacity: dp[c] is the best value using at most c weight."""
    dp = [0] * (cap + 1)
    for w, v in items:
        dp[w:] = [a if a >= (c := b + v) else c for a, b in zip(dp[w:], dp)]
    return dp[cap]


def _dp_value(items, cap):
    """Lightest weight per value: dp[val] is the least weight reaching val."""
    total = sum(v for _, v in items)
    big = 10 ** 30
    dp = [big] * (total + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= (c := b + w) else c for a, b in zip(dp[v:], dp)]
    best = [val for val, wt in enumerate(dp) if wt <= cap]
    return best[-1]


def _subsets(part, cap):
    """All (weight, value) pairs of subsets of part that fit in the capacity."""
    pairs = [(0, 0)]
    for w, v in part:
        pairs += [(pw + w, pv + v) for pw, pv in pairs if pw + w <= cap]
    return pairs


def _prune_pairs(pairs):
    """Keep only pairs no other pair beats: weights rise, values strictly rise."""
    pairs.sort(key=lambda p: (p[0], -p[1]))
    out = []
    best = -1
    for w, v in pairs:
        if v > best:
            best = v
            out.append((w, v))
    return out


def _mitm(items, cap):
    """Meet in the middle: enumerate both halves, prune, combine by binary search."""
    mid = len(items) // 2
    left = _prune_pairs(_subsets(items[:mid], cap))
    right = _prune_pairs(_subsets(items[mid:], cap))
    weights = [w for w, _ in right]
    values = [v for _, v in right]
    best = 0
    for w, v in left:
        idx = bisect_right(weights, cap - w) - 1
        if idx >= 0:
            total = v + values[idx]
            if total > best:
                best = total
    return best


def _pairs_method(items, cap):
    """Exact fallback: grow the list of unbeaten (weight, value) pairs item by item."""
    pairs = [(0, 0)]
    for w, v in items:
        extra = [(pw + w, pv + v) for pw, pv in pairs if pw + w <= cap]
        pairs = _prune_pairs(pairs + extra)
    return pairs[-1][1] if pairs else 0


def _drop_dominated(items, cap):
    """Drop an item only when a kept item is lighter and at least as valuable
    and the two can never share the knapsack (their weights sum past cap):
    then any optimal set using the dropped item can swap in the kept one.
    Plain dominance without that last condition is unsafe, so it is not used.
    """
    if len(items) > 300:
        return items
    ordered = sorted(items, key=lambda p: (p[0], -p[1]))
    kept = []
    for w, v in ordered:
        drop = False
        for kw, kv in kept:
            if kw <= w and kv >= v and kw + w > cap:
                drop = True
                break
        if not drop:
            kept.append((w, v))
    return kept


def _solve_case(items, cap):
    """Solve one case, picking the cheapest exact method it qualifies for."""
    usable = [(w, v) for w, v in items if w <= cap and v > 0]
    if not usable:
        return 0
    total_w = sum(w for w, _ in usable)
    total_v = sum(v for _, v in usable)
    if total_w <= cap:
        return total_v
    usable = _drop_dominated(usable, cap)
    m = len(usable)
    total_v = sum(v for _, v in usable)
    cost_cap = m * cap
    cost_val = m * total_v
    if cost_cap <= 2000000 and cost_cap <= cost_val:
        return _dp_capacity(usable, cap)
    if cost_val <= 2000000:
        return _dp_value(usable, cap)
    if m <= 30:
        return _mitm(usable, cap)
    return _pairs_method(usable, cap)


def main():
    """Read the batch, solve every case in order, write the answers."""
    path, name = _input_file()
    with open(path, "rb") as handle:
        nums = list(map(int, handle.read().split()))
    pos = 0
    cases = nums[pos]
    pos += 1
    out_lines = []
    solve = _solve_case
    for _ in range(cases):
        n = nums[pos]
        cap = nums[pos + 1]
        pos += 2
        items = [(nums[pos + 2 * i], nums[pos + 2 * i + 1]) for i in range(n)]
        pos += 2 * n
        out_lines.append(str(solve(items, cap)))
    out_root = os.environ.get("KNAP_OUTPUT_DIR", "/output")
    os.makedirs(out_root, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_root, stem + ".out"), "w") as handle:
        handle.write("\n".join(out_lines) + "\n")


if __name__ == "__main__":
    main()
