#!/usr/bin/env python3
"""Fastest exact MST solver (Kruskal + union-find).

Reads the graph from /input/<id>.in (the only file in /input) and writes
the MST total weight, or -1 when the graph is not connected, to
/output/<id>.out. Python 3 standard library only.

Speed notes (CPU time is the score, so every hot path is kept tight):
- Parse: one bytes.split() + map(int, ...) pass, both C-level loops.
- Edges stored as (weight, u, v) tuples so list.sort() compares the
  weight first with no key function.
- Union-find with path halving and union by size, find inlined in the
  Kruskal loop (no per-edge function call).
- Early exit as soon as n - 1 tree edges are taken; a graph with
  m < n - 1 edges is disconnected without running Kruskal at all.
- Exact Python ints throughout: weights go up to 2**62 - 1 and the
  answer can pass 2**63, so no float anywhere.
"""

import os


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    head, _, rest = data.partition(b"\n")
    n, m = map(int, head.split())

    if n == 1:
        answer = "0"
    elif m < n - 1:
        # Fewer edges than a spanning tree needs: disconnected.
        # Decided from the header alone, no need to parse the edges.
        answer = "-1"
    else:
        nums = list(map(int, rest.split()))
        # Build (weight, u, v) triples; zip over strided slices runs
        # the pairing in C. Loops (u == v) can never join a tree, so
        # drop them while building to shrink the sort.
        edges = [
            (w, u, v)
            for w, u, v in zip(nums[2::3], nums[0::3], nums[1::3])
            if u != v
        ]
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            # find(u), path halving, inlined
            pu = u
            while parent[pu] != pu:
                parent[pu] = parent[parent[pu]]
                pu = parent[pu]
            # find(v), path halving, inlined
            pv = v
            while parent[pv] != pv:
                parent[pv] = parent[parent[pv]]
                pv = parent[pv]
            if pu != pv:
                # union by size
                if size[pu] < size[pv]:
                    pu, pv = pv, pu
                parent[pv] = pu
                size[pu] += size[pv]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = str(total) if taken == need else "-1"

    os.makedirs("/output", exist_ok=True)
    out_name = os.path.splitext(name)[0] + ".out"
    with open("/output/" + out_name, "w") as f:
        f.write(answer)
        f.write("\n")


if __name__ == "__main__":
    main()
