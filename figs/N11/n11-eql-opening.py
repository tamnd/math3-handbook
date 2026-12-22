"""N11, Chapter 11, fig:eql-three-films. The film between rings of radius 1 and 2, cut by a plane, for three heights.

The profile is r = c cosh((z - z_0)/c) with r = 2 at the height 0. The program finds c from the height of the small
ring. Above arcosh 2 the profile first goes through its neck.
"""

import math

from mhb.figlib import FULL, figure


def root(f, a, b):
    """The zero of f in [a, b], where f changes its sign."""
    s = f(a) > 0
    for _ in range(80):
        m = (a + b) / 2
        if (f(m) > 0) == s:
            a = m
        else:
            b = m
    return a


def profile(h):
    """Points (r, z) of the profile from the outer ring to the inner ring of the height h."""
    top = math.acosh(2)
    if h <= top:
        c = root(lambda c: c * (math.acosh(2 / c) - math.acosh(1 / c)) - h, 1e-6, 1) if h < top else 1.0
    else:
        c = root(lambda c: c * (math.acosh(2 / c) + math.acosh(1 / c)) - h, 0.9, 1)
    neck = c * math.acosh(2 / c)
    pts = [(c * math.cosh((h * i / 80 - neck) / c), h * i / 80) for i in range(81)]
    assert abs(pts[0][0] - 2) < 1e-9 and abs(pts[-1][0] - 1) < 1e-6, (h, pts[-1])
    return c, pts


HEIGHTS = (0.8, math.acosh(2), 1.6)
FILMS = [profile(h) for h in HEIGHTS]
assert abs(FILMS[1][0] - 1) < 1e-9 and 0.95 < FILMS[2][0] < 0.96

ALT = ("Three profiles of a film that is symmetric about a dashed vertical axis. Two points at the bottom are the "
       "large ring, two points above are the small ring. (a) The two curves rise gently inward. (b) They rise "
       "higher and are vertical at the upper points. (c) They come closer together than the upper points, and then "
       "bend back out.")


@figure("n11-eql-opening", size=(FULL * 0.95, 2.0), panels=3, aspect="equal", alt=ALT)
def draw(one, two, three):
    for c, h, (_, pts) in zip((one, two, three), HEIGHTS, FILMS):
        c.view(-2.2, 2.2, -0.35, 1.95)
        c.segment((0, -0.2), (0, 1.85), color="muted", width=0.6, dash="dashed")
        for s in (-1, 1):
            c.segment((0, 0), (s * 2, 0), color="muted", width=0.5)
            c.segment((0, h), (s, h), color="muted", width=0.5)
            c.path([(s * r, z) for r, z in pts], color="accent", width=1.5)
            c.point((s * 2, 0), color="ink", r=2)
            c.point((s, h), color="ink", r=2)
        c.label((1.05, h), "h", pos="right", size="footnotesize")
        c.label((1, 0), "2", pos="below", size="footnotesize")
        c.label((0.5, h), "1", pos="above", size="footnotesize")
