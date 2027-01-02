"""G10, Chapter 1, fig:hhgp-commute. Why f + g and g + f are homotopic for n >= 2 (prop:hhgp-abelian).

Five stages in the square I^2. (a) f + g. (b) f and g shrink into smaller squares, with x_0 on the rest. (c) f slides
down and g slides up. (d) They move past each other, f to the right along the bottom and g to the left along the top.
(e) They move back to the middle and grow into g + f. The program checks that in each stage the two small squares are
disjoint and lie inside the unit square, and that in each move the squares swept by the motion stay disjoint.
"""

from mhb.figlib import FULL, figure

# the squares of f and of g in each stage, as (x0, y0, x1, y1)
STAGES = [
    ((0.0, 0.0, 0.5, 1.0), (0.5, 0.0, 1.0, 1.0)),
    ((0.1, 0.35, 0.4, 0.65), (0.6, 0.35, 0.9, 0.65)),
    ((0.1, 0.05, 0.4, 0.35), (0.6, 0.65, 0.9, 0.95)),
    ((0.6, 0.05, 0.9, 0.35), (0.1, 0.65, 0.4, 0.95)),
    ((0.5, 0.0, 1.0, 1.0), (0.0, 0.0, 0.5, 1.0)),
]


def inside(r):
    return 0 <= r[0] < r[2] <= 1 and 0 <= r[1] < r[3] <= 1


def apart(r, q):
    return r[2] <= q[0] or q[2] <= r[0] or r[3] <= q[1] or q[3] <= r[1]


def hull(r, q):
    return (min(r[0], q[0]), min(r[1], q[1]), max(r[2], q[2]), max(r[3], q[3]))


for a, b in STAGES:
    assert inside(a) and inside(b) and apart(a, b)
# the moves (b) to (c) and (c) to (d): the region that each square sweeps misses the other square's sweep
for k in (1, 2):
    (fa, ga), (fb, gb) = STAGES[k], STAGES[k + 1]
    assert apart(hull(fa, fb), hull(ga, gb))
# the move (d) to (e) grows the squares: shrink (e) back to the sizes of (b) in the middle
assert apart(hull(STAGES[3][0], (0.6, 0.35, 0.9, 0.65)), hull(STAGES[3][1], (0.1, 0.35, 0.4, 0.65)))

# the arrows of each stage: (from, to)
ARROWS = {
    1: [((0.25, 0.31), (0.25, 0.12)), ((0.75, 0.69), (0.75, 0.88))],
    2: [((0.43, 0.2), (0.57, 0.2)), ((0.57, 0.8), (0.43, 0.8))],
    3: [((0.75, 0.39), (0.75, 0.58)), ((0.25, 0.61), (0.25, 0.42))],
}
for k, arrows in ARROWS.items():
    for p, q in arrows:
        for r in STAGES[k]:   # no arrow enters a square of its stage
            for t in (0.0, 0.5, 1.0):
                x, y = p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])
                assert not (r[0] - 0.02 < x < r[2] + 0.02 and r[1] - 0.02 < y < r[3] + 0.02), (k, p, q)

ALT = ("Five squares in a row, marked a to e. In a the left half carries f and the right half carries g. In b, f and "
       "g are small squares in the middle of the two halves, with x zero on the rest, and arrows show f moving down "
       "and g moving up. In c, f is at the bottom left and g at the top right, and arrows show f moving right and g "
       "moving left. In d, f is at the bottom right and g at the top left, with arrows back toward the middle. In e "
       "the left half carries g and the right half carries f.")


def rect(r):
    return [(r[0], r[1]), (r[2], r[1]), (r[2], r[3]), (r[0], r[3])]


@figure("g10-hhgp-commute", size=(FULL * 0.95, 1.35), panels=5, alt=ALT)
def plot(*cs):
    for k, c in enumerate(cs):
        fr, gr = STAGES[k]
        c.region(rect(fr), color="series1", k=0.85, edge="series1")
        c.region(rect(gr), color="series2", k=0.85, edge="series2")
        c.path(rect((0, 0, 1, 1)), color="ink", width=0.9, closed=True)
        if k in (0, 4):
            c.segment((0.5, 0), (0.5, 1), color="ink", width=0.9)
        c.label(((fr[0] + fr[2]) / 2, (fr[1] + fr[3]) / 2), "f", pos="center", size="footnotesize")
        c.label(((gr[0] + gr[2]) / 2, (gr[1] + gr[3]) / 2), "g", pos="center", size="footnotesize")
        for p, q in ARROWS.get(k, []):
            c.arrow(p, q, color="ink", width=0.7)
        c.view(-0.08, 1.08, -0.08, 1.08)
