# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/gateof21th/kairn-shortest-path/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/gateof21th/kairn-shortest-path/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) competition on [make.fun](https://make.fun).

Bounty: https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

For each query `(s, t)` in one case, print the least total weight of a
directed path from `s` to `t`, or `-1` if `t` is unreachable. `s == t`
answers `0`. Weights are integers `0..10^12`; zero-weight edges and cycles,
self-loops, and parallel edges are all allowed. Answers are exact integers
(they can pass 2^53), so all arithmetic is Python `int`.

## Approach

`main.py` (Python 3.13, standard library only) reads the single case file in
`/input` and writes answers to the matching file in `/output`.

- **Fast parse**: one `data.split()` + `map(int, ...)` over the whole file,
  then adjacency built by zipping strided slices of the flat int list.
- **Queries grouped by source**, with repeated `(s, t)` pairs deduplicated
  (answer indices kept per distinct pair, `s == t` answered directly).
- **One Dijkstra per distinct source**, stopping as soon as every target
  asked from that source is settled — never searching past the last target.
- **Tiny weights (max edge ≤ 64)**: Dial's algorithm with buckets keyed by
  distance; a heap holds only the distinct distances currently present, so
  heap work is per distinct distance rather than per relaxation. This is
  where many-ties graphs (weights 0/1/2 plus small shortcuts) spend their
  time in a plain binary-heap Dijkstra. Exact for any non-negative integer
  weights; zero-weight edges land in the current bucket and drain in place.
- **Distance-array reset**: a fresh `[INF] * n` per source when there are few
  sources; with many sources over small reaches, only touched nodes are
  reset, so no `O(n)` work is paid per source.

## Complexity

Per distinct source, `O((reach) log V)` with the binary heap, or
`O(reach + distinct distances log)` with buckets, where reach is the nodes
reachable from the source plus their outgoing edges (bounded by 160,000 over
all sources). Memory `O(N + M + Q)`.

## Run

The grader mounts one case at `/input/<id>.in` and reads `/output/<id>.out`:

```sh
python3 main.py
```

Input: first line `N M Q`, then `M` lines `u v w` (directed edge), then `Q`
lines `s t` (queries). Output: `Q` lines, one answer per query in input
order.
