"""G17, Chapter 3, fig:grow-covering.

The covering of the ball B(16) in Z^2 for r = 2. The centres are first the points of B(16) in the lattice of (3, 2)
and (-2, 3), whose balls of radius 2 tile Z^2. Then a centre is added wherever one more disjoint ball fits. The
program checks that the balls B(x_i, 2) are disjoint, that the balls B(x_i, 4) cover B(16), and the bounds of the text.
"""

from mhb.figlib import FULL, figure, tint

R, SMALL = 16, 2


def ball(x, r):
    return {(x[0] + p, x[1] + q) for p in range(-r, r + 1) for q in range(-r, r + 1) if abs(p) + abs(q) <= r}


BIG = ball((0, 0), R)
CENTRES, USED = [], set()
for x in sorted(BIG, key=lambda x: ((2 * x[0] - 3 * x[1]) % 13 != 0, abs(x[0]) + abs(x[1]), x)):
    if not ball(x, SMALL) & USED:
        CENTRES.append(x)
        USED |= ball(x, SMALL)
assert len(USED) == 13 * len(CENTRES)                             # the small balls are disjoint
assert not any(not ball(x, SMALL) & USED for x in BIG)            # no other one fits
assert BIG <= set().union(*(ball(x, 2 * SMALL) for x in CENTRES))
size = [2 * n * n + 2 * n + 1 for n in range(2 * R + 1)]
assert len(CENTRES) <= size[2 * R] / size[SMALL]
MOST = max(sum(x in ball(c, 2 * SMALL) for c in CENTRES) for x in BIG)
assert 1 < MOST <= size[5 * SMALL] / size[SMALL]
ALT = ("Two copies of a large square that stands on a corner, filled with a grid of small dots. On the left many small "
       "squares that stand on a corner lie side by side without a common point, each with a marked centre. On the "
       "right the squares round the same centres are twice as large. They overlap and cover the large square.")


def diamond(x, r):
    return [(x[0] + r, x[1]), (x[0], x[1] + r), (x[0] - r, x[1]), (x[0], x[1] - r)]


@figure("g17-grow-covering", size=(FULL, 2.65), panels=2, share=True, alt=ALT)
def covering(a, b):
    for c, r in ((a, SMALL), (b, 2 * SMALL)):
        c.view(-20.6, 20.6, -20.6, 20.6)
        for x in CENTRES:
            c.path(diamond(x, r + 0.3), color="accent", width=0.6, closed=True, fill=tint("accent", 0.8), opacity=0.55)
        c.path(diamond((0, 0), R + 0.5), color="ink", width=1.1, closed=True)
        c.scatter(sorted(BIG), color="muted", r=0.45)
        c.scatter(CENTRES, color="ink", r=1.3)
    a.caption = "$B(x_i, 2)$"
    b.caption = "$B(x_i, 4)$"
