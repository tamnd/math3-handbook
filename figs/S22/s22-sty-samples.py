"""S22, Chapter 1, fig:sty-samples.

A population of 60 in three strata of 10, 20 and 30 members, one row of 10 dots for each 10 members. (a) A simple
random sample of 12: all 12 are drawn from the 60 at once, and the strata get what chance gives them. (b) A
stratified sample of 12 with proportional allocation: 2, 4 and 6 members, each part drawn at random in its stratum.
"""
import random

from mhb.figlib import FULL, figure

SIZES = (10, 20, 30)
N, n = sum(SIZES), 12
ALLOC = tuple(n * k // N for k in SIZES)
assert ALLOC == (2, 4, 6) and sum(ALLOC) == n
STRATUM = [h for h, k in enumerate(SIZES) for _ in range(k)]


def place(i):
    """Row and column of member i: 10 to a row, strata from the top, with a gap between strata."""
    h = STRATUM[i]
    row = i // 10
    return (i % 10) * 0.5, -(row * 0.33 + h * 0.3)


rng = random.Random(7)
SRS = set(rng.sample(range(N), n))
STRAT = set()
start = 0
for k, a in zip(SIZES, ALLOC):
    STRAT |= set(rng.sample(range(start, start + k), a))
    start += k
assert len(SRS) == n and len(STRAT) == n
SRS_COUNTS = tuple(sum(1 for i in SRS if STRATUM[i] == h) for h in range(3))
assert SRS_COUNTS == (4, 3, 5) != ALLOC          # the picture shows a simple random sample that is not balanced
assert tuple(sum(1 for i in STRAT if STRATUM[i] == h) for h in range(3)) == ALLOC


@figure("s22-sty-samples", size=(FULL, 1.75), panels=2, alt="Two copies of a population of 60 dots in three strata of 1, 2 and 3 rows of 10. In the left copy 12 dots chosen by a simple random sample are filled; the strata get 4, 3 and 5 of them. In the right copy a stratified sample fills 2 dots of the first stratum, 4 of the second and 6 of the third.")
def samples(a, b):
    for c, chosen, cap in ((a, SRS, "simple random sample"), (b, STRAT, "stratified sample")):
        for i in range(N):
            p = place(i)
            if i in chosen:
                c.point(p, color="accent", r=2.2)
            else:
                c.point(p, color="muted", hollow=True, r=1.8)
        for h in range(3):
            first, last = sum(SIZES[:h]), sum(SIZES[:h + 1]) - 1
            y = (place(first)[1] + place(last)[1]) / 2
            c.label((-0.3, y), str(SIZES[h]), pos="left", size="footnotesize")
        c.caption = cap
