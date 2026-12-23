"""G17, Chapter 4, fig:hypg-boundary.

Left: the Cayley tree of the free group on a and b for the words with at most 5 letters, with a ray from 1. Right: the
part of the boundary for each word with 1, 2, 3 or 4 letters, as an interval; an interval lies in the one above it if
the longer word begins with the shorter one. The angle of a vertex on the left is the middle of its interval on the
right, read around the circle, so both drawings show the same points.
"""

import cmath
import math

from mhb.figlib import FULL, figure

GAP1, GAP = 0.06, 0.14   # the share of the gaps in the first row, and in each interval after it


def follow(v):
    # the letters 0, 1, 2, 3 are a, b, a^-1, b^-1; the next letters in the order of the angle
    return [0, 1, 2, 3] if not v else [(v[-1] - 1) % 4, v[-1], (v[-1] + 1) % 4]


def interval(v):
    lo, hi = 0.0, 1.0
    for i in range(len(v)):
        f = follow(v[:i])
        n = len(f)
        share = GAP1 if i == 0 else GAP
        part = (hi - lo) * (1 - share) / n
        # half gaps at the two ends of the first row, since the row is a circle
        space = (hi - lo) * share / (n if i == 0 else n - 1)
        start = lo + (space / 2 if i == 0 else 0) + f.index(v[i]) * (part + space)
        lo, hi = start, start + part
    return lo, hi


def angle(t):
    return 2 * math.pi * t - math.pi / 4


def place(v):
    r = [0, 0.36, 0.62, 0.79, 0.89, 0.945][len(v)] if len(v) < 6 else 1.0
    lo, hi = interval(v)
    return r * cmath.exp(1j * angle((lo + hi) / 2))


LEVELS = [[()]]
for _ in range(5):
    LEVELS.append([v + (k,) for v in LEVELS[-1] for k in follow(v)])
assert [len(x) for x in LEVELS] == [1, 4, 12, 36, 108, 324]
RAY = (0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0)
assert all(k != (j + 2) % 4 for j, k in zip(RAY, RAY[1:]))
for n in range(1, 5):
    # different words with n letters have disjoint intervals, and each lies in the interval of its beginning
    ends = sorted(interval(v) for v in LEVELS[n])
    assert all(p[1] < q[0] for p, q in zip(ends, ends[1:]))
    assert all(interval(v[:-1])[0] - 1e-12 <= interval(v)[0] and interval(v)[1] <= interval(v[:-1])[1] + 1e-12
               for v in LEVELS[n])
ALT = ("Left: a tree in a circle. Four edges leave the middle vertex 1 and end at a, b and their inverses, three more "
       "edges leave each of these, and so on up to the circle, which is drawn as many short arcs. A coloured way leads "
       "from 1 to a point of the circle. Right: four rows of intervals. The first has 4 intervals, and in each next "
       "row three shorter intervals lie under each interval. One interval in each row is coloured, each under the one "
       "before.")


def xy(pts):
    return [(z.real, z.imag) for z in pts]


@figure("g17-hypg-boundary", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def boundary(a, b):
    a.view(-1.16, 1.16, -1.16, 1.16)
    for n in range(1, 6):
        for v in LEVELS[n]:
            a.path(xy([place(v[:-1]), place(v)]), color="muted", width=[0, 1.0, 0.8, 0.6, 0.45, 0.3][n])
    for v in LEVELS[4]:
        lo, hi = interval(v)
        a.path(xy([cmath.exp(1j * angle(lo + (hi - lo) * i / 6)) for i in range(7)]), color="ink", width=1.3)
    lo, hi = interval(RAY)
    tip = cmath.exp(1j * angle((lo + hi) / 2))
    a.path(xy([place(RAY[:n]) for n in range(6)] + [tip]), color="accent", width=1.8)
    a.point((0, 0), "1", pos="above left", r=1.8)
    names = ("a", "b", "a^{-1}", "b^{-1}")
    for k, pos in enumerate(("below left", "below right", "below right", "above left")):
        p = place((k,))
        a.point((p.real, p.imag), names[k], pos=pos, r=1.5, size="footnotesize")
    a.point((tip.real, tip.imag), color="accent", r=2.0)
    b.view(-0.08, 1.02, -0.62, 0.48)
    for n in range(1, 5):
        y = 0.3 - 0.22 * (n - 1)
        b.label((-0.02, y), str(n), pos="left")
        for v in LEVELS[n]:
            lo, hi = interval(v)
            b.path([(lo, y), (hi, y)], color="accent" if v == RAY[:n] else "ink", width=3.2)
            if n == 1:
                b.label(((lo + hi) / 2, y), names[v[0]], pos="above", size="footnotesize", gap=4)
    a.caption = "the tree and a ray"
    b.caption = "words with $1$ to $4$ letters"
