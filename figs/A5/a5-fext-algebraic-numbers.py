"""A5, Chapter 1, fig:fext-algebraic-numbers. The complex roots of the integer polynomials
a3 x^3 + a2 x^2 + a1 x + a0 with |a_i| <= 3 and degree at least 1, coloured by their degree over Q.

A cubic or quadratic with integer coefficients and no rational root is irreducible over Q, so the degree of a root is
the degree of the polynomial left after the rational roots are divided out. The program finds the rational roots
exactly by the rational root test, takes the other roots from numpy, and merges equal points.

The picture draws fewer pieces than there are roots. On the real axis, the roots of one degree that are closer than
GAP (about one dot across) form a run of dots that touch, and each run is drawn as a bar of the dot's width with a dot
at each end. Off the axis, a root closer than GAP to a drawn root of the same degree sits under that dot and is left
out; the upper half plane is thinned and its mirror image is drawn below. The program checks that every root is on a
run or within GAP of a drawn dot of its degree.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

from mhb.figlib import FULL, figure

H = 3


def rational_roots(c):
    """The rational roots of the integer polynomial c (highest coefficient first), with multiplicity."""
    out, c = [], [Fraction(x) for x in c]
    while len(c) > 1:
        if c[-1] == 0:
            out.append(Fraction(0))
            c = c[:-1]
            continue
        a0, an = int(c[-1]), int(c[0])
        cand = {Fraction(s * p, q) for p in range(1, abs(a0) + 1) if a0 % p == 0
                for q in range(1, abs(an) + 1) if an % q == 0 for s in (1, -1)}
        r = next((r for r in sorted(cand) if sum(x * r ** (len(c) - 1 - i) for i, x in enumerate(c)) == 0), None)
        if r is None:
            break
        q = [c[0]]                    # divide by x - r
        for x in c[1:-1]:
            q.append(x + q[-1] * r)
        out.append(r)
        c = q
    return out, c


PTS = {}                               # rounded point -> degree
for coeffs in itertools.product(range(-H, H + 1), repeat=4):
    c = list(coeffs)
    while c and c[0] == 0:
        c.pop(0)
    if len(c) < 2:
        continue
    rats, rest = rational_roots(c)
    for r in rats:
        PTS[(round(float(r), 6), 0.0)] = 1
    if len(rest) > 1:
        d = len(rest) - 1
        for z in np.roots([float(x) for x in rest]):
            key = (round(z.real, 6), round(z.imag, 6) + 0.0)
            assert abs(z.imag) > 1e-9 or d >= 2
            PTS[key] = d
COUNT = {d: sum(1 for v in PTS.values() if v == d) for d in (1, 2, 3)}
assert COUNT[1] > 0 and COUNT[2] > 0 and COUNT[3] > 0
assert all((x, -y if y else 0.0) in PTS for x, y in PTS)   # closed under conjugation
COL = {1: "series1", 2: "series2", 3: "series3"}
GAP = 0.033                            # about the width of one dot in the picture


def thinned(pts, gap=GAP):
    """The roots to draw from pts: a root closer than gap to a kept root of the same degree is left out."""
    kept, cells = [], {}
    for (x, y), d in sorted(pts.items()):
        g = (round(x / gap), round(y / gap))
        near = [q for i in (-1, 0, 1) for j in (-1, 0, 1) for q in cells.get((g[0] + i, g[1] + j), ())]
        if all(dd != d or math.hypot(qx - x, qy - y) >= gap for qx, qy, dd in near):
            cells.setdefault(g, []).append((x, y, d))
            kept.append((x, y, d))
    return kept


def runs(xs, gap=GAP):
    """The sorted reals xs cut into runs, each step inside a run shorter than gap."""
    out = []
    for x in sorted(xs):
        if out and x - out[-1][-1] < gap:
            out[-1].append(x)
        else:
            out.append([x])
    return out


UPPER = thinned({p: d for p, d in PTS.items() if p[1] > 0})
RUNS = {d: runs([x for (x, y), dd in PTS.items() if y == 0 and dd == d]) for d in (1, 2, 3)}
assert all(sum(map(len, RUNS[d])) == sum(1 for (x, y), dd in PTS.items() if y == 0 and dd == d) for d in RUNS)
assert all(d > 1 for (x, y), d in PTS.items() if y != 0)
for d in (2, 3):                       # the rational roots are real
    shown = np.array([(x, y) for x, y, dd in UPPER if dd == d])
    every = np.array([(x, abs(y)) for (x, y), dd in PTS.items() if dd == d and y != 0])
    assert np.sqrt(((every[:, None, :] - shown[None, :, :]) ** 2).sum(-1)).min(1).max() < GAP


ALT = ("Dots in the complex plane, symmetric about the real axis, most of them within distance 2 of 0. Dots of the "
       "first colour lie on the real axis: the rational roots. Dots of the second colour are the roots of degree 2, and "
       "dots of the third colour, the most numerous, are the roots of degree 3.")


@figure("a5-fext-algebraic-numbers", size=(FULL, 3.0), alt=ALT)
def algebraic(c):
    c.axes(-4.0, 4.0, -2.2, 2.2, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(-3, -1, 1, 3),
           yticks=(-2, 2))
    for d in (3, 2, 1):
        r = 1.2 if d == 1 else 0.7
        for run in RUNS[d]:
            if len(run) > 1:
                c.path([(run[0], 0.0), (run[-1], 0.0)], color=COL[d], width=2 * r)
            for x in {run[0], run[-1]}:
                c.point((x, 0.0), color=COL[d], r=r)
        for x, y, dd in UPPER:
            if dd == d:
                c.point((x, y), color=COL[d], r=r)
                c.point((x, -y), color=COL[d], r=r)
    c.text((3.3, 2.0), "degree 1", pos="left", color="series1", size="footnotesize")
    c.text((3.3, 1.7), "degree 2", pos="left", color="series2", size="footnotesize")
    c.text((3.3, 1.4), "degree 3", pos="left", color="series3", size="footnotesize")
