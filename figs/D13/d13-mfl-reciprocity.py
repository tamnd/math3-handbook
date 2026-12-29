"""D13, Chapter 6, fig:mfl-reciprocity. The order polynomial of 2 + 1 at m = -3, ..., 3.
Checked: Omega(2 + 1, m) = m^2 (m + 1)/2 is 1, 6, 18 at m = 1, 2, 3, which are the counts of order-preserving maps
to [m] (by brute force), and 0, -2, -9 at m = -1, -2, -3, which are -1 times the counts 0, 2, 9 of strictly
order-preserving maps to [1], [2], [3] (by brute force)."""

from itertools import product

from mhb.figlib import FULL, figure

LESS = [("a", "b")]
PTS = ["a", "b", "c"]


def count(m, strict):
    n = 0
    for vals in product(range(1, m + 1), repeat=3):
        f = dict(zip(PTS, vals))
        if all(f[x] < f[y] if strict else f[x] <= f[y] for x, y in LESS):
            n += 1
    return n


def omega(m):
    return m * m * (m + 1) // 2


assert [omega(m) for m in (1, 2, 3)] == [count(m, False) for m in (1, 2, 3)] == [1, 6, 18]
assert [omega(-m) for m in (1, 2, 3)] == [-count(m, True) for m in (1, 2, 3)] == [0, -2, -9]

SX, SY = 0.6, 1 / 12


def at(m, v):
    return (m * SX, v * SY)


POS = {1: "above left", 2: "above left", 3: "left", -1: "above left", -2: "below right", -3: "right"}
ALT = ("A cubic curve through the points (-3, -9), (-2, -2), (-1, 0), (1, 1), (2, 6) and (3, 18), with a horizontal axis at the value 0. "
       "The three points with negative m are in the accent colour.")


@figure("d13-mfl-reciprocity", size=(FULL * 0.75, 2.6), aspect="equal", alt=ALT)
def draw(c):
    c.segment(at(-3.6, 0), at(3.6, 0), width=0.4, color="muted")
    c.label(at(3.6, 0), "m", pos="right", size="scriptsize")
    steps = 64
    lo, hi = -3.2, 3.08
    xs = [lo + (hi - lo) * k / steps for k in range(steps + 1)]
    for x0, x1 in zip(xs, xs[1:]):
        c.segment(at(x0, x0 * x0 * (x0 + 1) / 2), at(x1, x1 * x1 * (x1 + 1) / 2), width=0.6, color="ink")
    for m in (1, 2, 3, -1, -2, -3):
        neg = m < 0
        c.point(at(m, omega(m)), label="(%d, %d)" % (m, omega(m)), pos=POS[m], r=1.6, color="accent" if neg else "ink",
                lcolor="ink", size="scriptsize", halo=True)
