# IDEA.md — mst-blitz-solver

## The bounty

"Minimum Spanning Tree Blitz: Fastest Solver Wins" — write the fastest
exact MST solver in Python 3 (stdlib only). Every entry that passes all
8 hidden tests is timed on CPU time (net of a do-nothing control); the
least CPU time wins. Hidden tests hold at most 50,000 vertices and
100,000 edges, weights up to 2^62 − 1, answer possibly past 2^63, and
each test's wall cap is only 1.05–1.28 s including interpreter start.
So the whole game is: be correct on every edge case, and spend as
little CPU as possible doing it.

## Why Kruskal

Three classic exact algorithms were on the table:

- **Kruskal + union-find**: sort edges once (C-level Timsort), then one
  near-linear scan. Total work is dominated by the sort, which Python
  does in C. For 100k edges this is ~0.1 s of the budget.
- **Prim + heap**: avoids the sort but pushes every edge through a
  Python-level heap loop — far more Python bytecode per edge, slower
  in CPython for these sizes.
- **Boruvka**: fewer passes in theory, but each round is Python-level
  work over all edges; constant factors lose to Kruskal's C sort.

Kruskal wins in CPython because the expensive step (sorting) runs in C
while the Python-level loop is a tight find/union scan that usually
exits early once n − 1 edges are taken.

## Where the time goes, and what I did about it

1. **Parsing** — the input is up to ~2 MB of ASCII. One
   `bytes.split()` + `map(int, ...)` does it in C. The header is
   parsed first so `m < n - 1` (disconnected) and `n == 1` answer
   without touching the edge text at all.
2. **Sorting** — edges are `(weight, u, v)` tuples; `list.sort()` with
   no key function compares weights first. No `key=` lambda, no
   `sorted()` copy.
3. **Union-find** — path halving + union by size, with `find` inlined
   in the loop (a function call per edge would cost ~200k calls).
   Iterative, so no recursion limit on the 49,800-vertex chain test.
4. **Early exit** — stop at `n − 1` taken edges; on the star/chain
   hidden tests most heavy edges are never even examined.
5. **Exactness** — pure Python ints; no floats (weights up to 2^62
   lose precision in float64), no 64-bit truncation, no skipping of
   weight-0 edges, no dropping of repeated edges or loops mishandled
   (loops are filtered at build time since they can never join a tree).

## Edge cases the rules call out (all handled)

- `n == 1` → `0`; `m == 0` with `n > 1` → `-1`.
- Disconnected graph, including a vertex on no edge → `-1` (counting
  taken edges, not just `m < n − 1`).
- Loops, repeated edges (same/different weights), equal weights,
  weight 0, weight 2^62 − 1, answer past 2^63.
- Reads `/input/<id>.in`, writes `/output/<id>.out` — stdin/stdout
  are not used, per the rules.

## Validation

- Kit's 7 public examples: all byte-identical to reference outputs.
- Self-made random graphs (20k/100k, 50k/100k) cross-checked against
  an independently written Kruskal: identical answers, ~0.27–0.31 s
  at max size — well inside the 1.05–1.28 s hidden caps.
