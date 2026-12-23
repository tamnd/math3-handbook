"""N20, Chapter 1, fig:hcov-colors. The greedy families for 60 random centers in the unit square.

The random numbers come from the generator x -> 48271 x mod 2^31 - 1 with the start value 1, as in examples/N20/covering.
The program checks that the discs of one family are disjoint, that all centers are covered, and the sizes 6, 7, 3, 2.
"""

import math

from mhb.figlib import FULL, figure, tint

START = 1


def rand():
    global START
    START = START * 48271 % (2 ** 31 - 1)
    return START / (2 ** 31 - 1)


DISCS = [(rand(), rand(), 0.05 + 0.15 * rand()) for _ in range(60)]
FAMILIES = []
for D in sorted(DISCS, key=lambda d: -d[2]):
    if any(math.dist(D[:2], E[:2]) <= E[2] for F in FAMILIES for E in F):
        continue
    for F in FAMILIES:
        if all(math.dist(D[:2], E[:2]) > D[2] + E[2] for E in F):
            F.append(D)
            break
    else:
        FAMILIES.append([D])
assert [len(F) for F in FAMILIES] == [6, 7, 3, 2]
assert all(math.dist(A[:2], B[:2]) > A[2] + B[2] for F in FAMILIES for k, A in enumerate(F) for B in F[:k])
assert all(any(math.dist(D[:2], E[:2]) <= E[2] for F in FAMILIES for E in F) for D in DISCS)

ALT = ("A square with 60 dots and 18 discs in four colors. Discs of the same color do not meet, discs of different "
       "colors overlap in many places, and each dot lies in at least one disc.")


@figure("n20-hcov-colors", size=(FULL * 0.95, 3.4), aspect="equal", alt=ALT)
def draw(c):
    dashes = ["solid", "dashed", "dotted", "dash dot"]
    for k, family in enumerate(FAMILIES):
        for x, y, r in family:
            c.circle((x, y), r, color=None, fill=tint(f"series{k + 1}", 0.6), opacity=0.5, layer=0)
            c.circle((x, y), r, color=f"series{k + 1}", width=1.0, dash=dashes[k])
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.6, closed=True)
    for x, y, _ in DISCS:
        c.point((x, y), color="ink", r=1.3)
