"""D9, Chapter 2, fig:infl-lattice. The 16 subsets of {1, 2, 3, 4} in rows by size, with the edges of the lattice.
The 8 sets that contain 1 are shaded: Inf_1[f] is the sum of hat f(S)^2 over them.

The program checks that the shaded sets are half of the sets, and that each set S lies in exactly |S| of the four
families "S contains i", so that the four sums add up to the sum of |S| hat f(S)^2.
"""

from itertools import combinations

from mhb.figlib import figure, style, tint

N = 4
ROWS = [[frozenset(c) for c in combinations(range(1, N + 1), k)] for k in range(N + 1)]
SETS = [s for r in ROWS for s in r]
assert len(SETS) == 16 and sum(1 for s in SETS if 1 in s) == 8
assert all(sum(1 for i in range(1, N + 1) if i in s) == len(s) for s in SETS)
EDGES = [(a, b) for a in SETS for b in SETS if a < b and len(b) == len(a) + 1]
assert len(EDGES) == N * 2 ** (N - 1)

DX, DY, H = 0.8, 0.7, 0.26
WID = [0.34, 0.36, 0.52, 0.66, 0.8]          # the width of a box, by the size of the set
POS = {s: ((j - (len(r) - 1) / 2) * DX, k * DY) for k, r in enumerate(ROWS) for j, s in enumerate(r)}
assert all(DX - WID[k] > 0.1 for k in range(N + 1) if len(ROWS[k]) > 1)   # boxes of a row do not touch


def name(s):
    return r"\emptyset" if not s else r"\{" + ",".join(str(i) for i in sorted(s)) + r"\}"


ALT = ("Sixteen boxes in five rows of 1, 4, 6, 4 and 1 boxes, joined by thin lines from each set to the sets with "
       "one more element. Each box holds a subset of 1, 2, 3, 4, from the empty set at the bottom to the set of "
       "all four at the top. The eight boxes of the sets that contain 1 are shaded in color, the others are white.")


@figure("d9-infl-lattice", size=(4.25, 2.6), alt=ALT)
def lattice(c):
    for a, b in EDGES:
        (xa, ya), (xb, yb) = POS[a], POS[b]
        c.segment((xa, ya + H / 2), (xb, yb - H / 2), color="muted", width=style.CONSTR)
    for s in SETS:
        x, y = POS[s]
        w = WID[len(s)]
        c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.06, color="series1" if 1 in s else "muted",
                       fill=tint("series1", 0.75) if 1 in s else "white", width=style.CONSTR)
        c.label((x, y), name(s), pos="center", size="footnotesize")
