# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/WaterRainCat/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/WaterRainCat/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest exact Minimum Spanning Tree solver in pure Python 3 (standard
library only), built for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## How it works

`main.py` implements **Kruskal's algorithm** with a **union-find**
(path halving + union by size). The whole program is tuned for CPU time,
which is the score:

- **File I/O, not stdin/stdout** — reads the graph from `/input/<id>.in`
  (the only file in `/input`) and writes one line to `/output/<id>.out`,
  exactly as the bounty rules require.
- **Fast parsing** — the header is parsed first; one `bytes.split()` +
  `map(int, ...)` pass (both C-level loops) turns the rest into integers.
- **Cheap sort** — edges are `(weight, u, v)` tuples, so `list.sort()`
  compares the weight first with no key function.
- **Inlined find** — union-find's find is inlined in the Kruskal loop
  (no per-edge function call); path halving keeps trees almost flat.
- **Early exits** — `n == 1` answers `0` at once; `m < n - 1` means
  disconnected, decided from the header without parsing any edge; the
  loop stops as soon as `n - 1` tree edges are taken.
- **Exact integers throughout** — weights go up to 2^62 − 1 and the
  answer can pass 2^63, so there is no float anywhere. Loops are
  dropped while building the edge list; repeated edges and equal
  weights are handled naturally by Kruskal.

## Correctness

- Single vertex → `0`; disconnected graph (including a vertex on no
  edge) → `-1`; loops and repeated edges handled; answer written in
  full as one integer line.
- All 7 public examples from the kit pass byte-for-byte, including the
  17,600-vertex practice test.

## Local timings (this machine, Python 3.12, incl. interpreter start)

| case | time |
| --- | --- |
| public examples ex1–ex6 | ~0.03 s each |
| p1-practice (17,600 v / 50,600 e) | ~0.17 s (cap 1.5 s) |
| random 20,000 v / 100,000 e | ~0.29 s |
| random 50,000 v / 100,000 e (max size) | ~0.27–0.31 s (hidden cap 1.05–1.28 s) |
| disconnected 50,000 v / 59,000 e | ~0.15–0.18 s → `-1` |

## Run it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).
