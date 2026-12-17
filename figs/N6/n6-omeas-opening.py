"""N6, Chapter 3, fig:omeas-opening. Covers of a set by intervals, and their total lengths.

The set E is the interval [0.2, 0.5] together with the points p_n = 0.9 - 0.3 * 2^(-n), n = 0, 1, 2, ..., and
their limit 0.9. The bottom row draws E. The three rows above it are covers of E by open intervals, each finer than
the one below it:

- one interval (0.15, 0.95), total length 0.8;
- two intervals (0.18, 0.52) and (0.57, 0.93), total length 0.7;
- (0.19, 0.51), an interval of length 0.04 * 2^(-n) around p_n for n = 0, ..., 5, and (0.895, 0.905) around the
  points from p_6 on; total length 0.32 + 0.07875 + 0.01 = 0.40875.

The program checks that each cover covers E (the interval, the points p_0 to p_60 and 0.9) and computes the totals.
The infimum over all covers is 0.3, the length of the interval part, as Section 3.1 shows.
"""

from mhb.figlib import FULL, figure

POINTS = [0.9 - 0.3 * 2 ** -n for n in range(61)] + [0.9]
COVERS = [
    [(0.15, 0.95)],
    [(0.18, 0.52), (0.57, 0.93)],
    [(0.19, 0.51)] + [(0.9 - 0.3 * 2 ** -n - 0.02 * 2 ** -n, 0.9 - 0.3 * 2 ** -n + 0.02 * 2 ** -n)
                      for n in range(6)] + [(0.895, 0.905)],
]


def covers(cover, x):
    return any(a < x < b for a, b in cover)


for c in COVERS:
    assert all(covers(c, 0.2 + 0.3 * j / 1000) for j in range(1001))
    assert all(covers(c, p) for p in POINTS)
TOTALS = [sum(b - a for a, b in c) for c in COVERS]
assert [round(t, 5) for t in TOTALS] == [0.8, 0.7, 0.40875], TOTALS
# the small intervals of the third cover do not overlap
third = sorted(COVERS[2])
assert all(third[i][1] <= third[i + 1][0] for i in range(len(third) - 1))

ALT = ("A number line from 0 to 1 with a set drawn on it: a thick piece from 0.2 to 0.5 and dots that crowd toward "
       "0.9. Above it three rows of bars cover the set: one long bar of total length 0.8, two bars of total length "
       "0.7, and a bar over the thick piece with seven short bars over the dots, of total length 0.41.")


@figure("n6-omeas-opening", size=(FULL, 1.9), aspect="auto", alt=ALT)
def opening(p):
    p.number_line(0, 1, step=0.1, y=0, every=5, over=0.05)
    p.segment((0.2, 0), (0.5, 0), color="accent", width=2.6)
    for x in POINTS[:8] + [0.9]:
        p.point((x, 0), color="accent", r=1.3)
    p.label((0.35, 0), "E", pos="above", gap=4)
    for i, (c, t) in enumerate(zip(COVERS, TOTALS)):
        y = 1.0 + 0.55 * (2 - i)
        for a, b in c:
            p.region([(a, y - 0.12), (b, y - 0.12), (b, y + 0.12), (a, y + 0.12)], color="muted", k=0.7,
                     edge="ink", width=0.4)
        p.text((1.04, y), f"total {t:.2f}", pos="right")
    p.view(-0.02, 1.25, -0.45, 2.35)
