"""T2, Chapter 2, fig:nrmd-area. The integers of Q(sqrt 5) and Q(sqrt 2) at the points (s1(a), s2(a)).

The program checks that the squares of the areas of the parallelograms of the bases 1, omega and 1, sqrt 2 are 5 and 8,
and that every drawn point is an integer: its sum and its product of coordinates are integers.
"""

import math

from mhb.figlib import FULL, figure

XM = 3.6


def field(d):
    r = math.sqrt(d)
    return ((1 + r) / 2, (1 - r) / 2) if d % 4 == 1 else (r, -r)


def lattice(w):
    out = []
    for a in range(-12, 13):
        for b in range(-12, 13):
            p = (a + b * w[0], a + b * w[1])
            assert all(abs(t - round(t)) < 1e-9 for t in (p[0] + p[1], p[0] * p[1]))
            if max(map(abs, p)) <= XM:
                out.append(p)
    return out


for d, disc in ((5, 5), (2, 8)):
    w = field(d)
    assert math.isclose((w[1] - w[0]) ** 2, disc)

ALT = ("Two panels of dots with the axes sigma_1 and sigma_2. Left, Q(sqrt 5): the shaded parallelogram has the sides "
       "from 0 to (1, 1) and from 0 to (1.62, -0.62). Right, Q(sqrt 2): the sides go to (1, 1) and to (1.41, -1.41), "
       "and the parallelogram is larger.")


@figure("t2-nrmd-area", size=(FULL, 2.75), panels=2, alt=ALT)
def plot(*cs):
    for c, d, name, area in zip(cs, (5, 2), (r"\omega", r"\sqrt 2"), (r"\sqrt 5", r"\sqrt 8")):
        w = field(d)
        c.region([(0, 0), (1, 1), (1 + w[0], 1 + w[1]), w], color="accent")
        c.axes(-XM, XM, -XM, XM, xlabel=r"\sigma_1", ylabel=r"\sigma_2", xticks=[-2], yticks=[-2, 2], over=0.3)
        for p in lattice(w):
            c.point(p, color="accent", r=1.6)
        c.path([(0, 0), (1, 1), (1 + w[0], 1 + w[1]), w], closed=True, color="accent", width=0.9)
        c.label((1, 1), "1", pos="above", size="footnotesize")
        c.label(w, name, pos="below", size="footnotesize")
        c.label((1.2, 0.4), area, pos="center", size="footnotesize")
        c.caption = rf"$\mathbb{{Q}}(\sqrt{{{d}}})$"
