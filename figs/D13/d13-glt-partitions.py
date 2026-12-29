"""D13, Chapter 9, fig:glt-partitions. The flats of rank 1 and 2 of the cycle matroid of K4, each with the partition
of the vertices into the components of its edges. Checked: the flats are found from the rank function
r(A) = 4 - (number of components); there are 6 of rank 1 and 7 of rank 2; the map to partitions is one to one, and
the partition of a flat F has 4 - r(F) blocks."""

from itertools import combinations

from mhb.figlib import figure

V = [1, 2, 3, 4]
E = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]


def blocks(A):
    comp = {v: {v} for v in V}
    for u, v in A:
        if comp[u] is not comp[v]:
            merged = comp[u] | comp[v]
            for w in merged:
                comp[w] = merged
    out = []
    for v in V:
        if comp[v] not in out:
            out.append(comp[v])
    return out


def rank(A):
    return 4 - len(blocks(A))


FLATS = [frozenset(A) for k in range(7) for A in combinations(E, k)
         if all(rank(set(A) | {x}) > rank(A) for x in E if x not in A)]
BY = {k: [F for F in FLATS if rank(F) == k] for k in range(4)}
assert [len(BY[k]) for k in range(4)] == [1, 6, 7, 1]


def name(F):
    return "|".join("".join(str(v) for v in sorted(b)) for b in sorted(blocks(F), key=lambda b: (-len(b), min(b))))


assert len({name(F) for F in FLATS}) == 15
ROW1 = [frozenset({e}) for e in E]
ROW2 = [frozenset({(1, 2), (1, 3), (2, 3)}), frozenset({(1, 2), (1, 4), (2, 4)}), frozenset({(1, 3), (1, 4), (3, 4)}),
        frozenset({(2, 3), (2, 4), (3, 4)}), frozenset({(1, 2), (3, 4)}), frozenset({(1, 3), (2, 4)}),
        frozenset({(1, 4), (2, 3)})]
assert set(ROW1) == set(BY[1]) and set(ROW2) == set(BY[2])
assert [name(F) for F in ROW2] == ["123|4", "124|3", "134|2", "234|1", "12|34", "13|24", "14|23"]

S = 0.36
DX, Y2 = 0.74, 1.0
CORNER = {1: (0, 0), 2: (S, 0), 3: (S, S), 4: (0, S)}

ALT = ("Thirteen small copies of K4 in two rows. Each copy is a square with its two diagonals, with vertex 1 at the "
       "lower left, 2 at the lower right, 3 at the upper right and 4 at the upper left. The edges of one flat are "
       "thick, the other edges thin and grey, and the partition of the vertices into the components of the thick "
       "edges is written below. Bottom row, rank 1: one thick edge each, with the partitions 12|3|4, 13|2|4, "
       "14|2|3, 23|1|4, 24|1|3 and 34|1|2. Top row, rank 2: the four triangles with 123|4, 124|3, 134|2 and 234|1, "
       "then the three pairs of opposite edges with 12|34, 13|24 and 14|23.")


@figure("d13-glt-partitions", size=(5.3, 1.9), aspect="equal", alt=ALT)
def partitions(c):
    for k, row, y in [(1, ROW1, 0.0), (2, ROW2, Y2)]:
        x0 = -(len(row) - 1) * DX / 2 - S / 2
        for i, F in enumerate(row):
            ox = x0 + i * DX
            for u, v in E:
                p = (ox + CORNER[u][0], y + CORNER[u][1])
                q = (ox + CORNER[v][0], y + CORNER[v][1])
                if (u, v) in F:
                    c.segment(p, q, color="accent", width=1.5)
                else:
                    c.segment(p, q, color="light", width=0.5)
            for v in V:
                c.point((ox + CORNER[v][0], y + CORNER[v][1]), r=0.9)
            c.label((ox + S / 2, y - 0.06), name(F), pos="below", size="footnotesize")
        c.text((-(len(ROW2) - 1) * DX / 2 - S / 2 - 0.12, y + S / 2), f"rank {k}", pos="left", size="footnotesize")
