"""A3, Chapter 1, fig:grp-snowflake. The twelve symmetries of a snowflake: six rotations and six reflections.

The snowflake has six arms at the angles 90 + 60k degrees, each with two pairs of side branches. Its axes of reflection
are the three lines along the arms (blue) and the three lines halfway between them (orange). The rotations turn by
multiples of 60 degrees. The program checks that each of the six reflections and the rotation by 60 degrees map the
set of drawn segments onto itself.
"""

import math

from mhb.figlib import figure

ARMS = [90 + 60 * k for k in range(6)]


def pol(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


SEGS = []
for a in ARMS:
    SEGS.append((pol(0, a), pol(1.0, a)))
    for r, ln in ((0.45, 0.28), (0.72, 0.2)):
        p = pol(r, a)
        for d in (-45, 45):
            q = (p[0] + ln * math.cos(math.radians(a + d)), p[1] + ln * math.sin(math.radians(a + d)))
            SEGS.append((p, q))


def key(seg):
    pts = sorted((round(x, 6) + 0.0, round(y, 6) + 0.0) for x, y in seg)
    return tuple(pts)


def mapped(f):
    return {key((f(p), f(q))) for p, q in SEGS}


BASE = {key(s) for s in SEGS}


def refl(t):
    c, s = math.cos(2 * math.radians(t)), math.sin(2 * math.radians(t))
    return lambda p: (c * p[0] + s * p[1], s * p[0] - c * p[1])


def rot(t):
    c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
    return lambda p: (c * p[0] - s * p[1], s * p[0] + c * p[1])


AXES = [(t, "series1") for t in (90, 150, 210)] + [(t, "series2") for t in (0, 60, 120)]
assert all(mapped(refl(t)) == BASE for t, _ in AXES)
assert mapped(rot(60)) == BASE and mapped(rot(30)) != BASE

ALT = ("A six-armed snowflake with side branches on each arm. Six dashed lines cross at its centre: three run along "
       "the arms and three run halfway between the arms. A curved arrow outside the snowflake turns from one arm "
       "to the next and is marked 60 degrees.")


@figure("a3-grp-snowflake", size=(2.6, 2.6), alt=ALT)
def snowflake(c):
    for t, col in AXES:
        c.segment(pol(-1.3, t), pol(1.3, t), color=col, width=0.6, dash="dashed")
    for p, q in SEGS:
        c.segment(p, q, color="ink", width=1.1)
    c.arc((0, 0), 1.18, 92, 148, color="ink", width=0.7, arrow="->")
    c.label(pol(1.4, 108), r"60^\circ", pos="center", size="footnotesize")
