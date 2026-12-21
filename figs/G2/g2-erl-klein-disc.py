"""G2, Chapter 12, fig:erl-klein-disc. The same lines in the Klein model and in the Poincare disc.

Three chords pass through P = (-0.25, 0.15), and a fourth chord L has its ends at the angles -62 and -2 degrees. The
map u -> u / (1 + sqrt(1 - |u|^2)) carries the Klein model to the Poincare disc and fixes the circle. The program
checks that it maps 40 points of each chord onto the circle that meets the unit circle at right angles at the ends of
the chord, that the ends of each two of the three chords through P separate each other on the circle (so the chords
meet), and that the ends of L do not separate the ends of any of them (so L meets none of the three).
"""

import math

import numpy as np

from erlkit import chord, poincare
from mhb.figlib import figure

P = np.array([-0.25, 0.15])
LINES = [chord(P, (math.cos(t), math.sin(t))) for t in np.radians([5, 55, 115])]
L = (np.array([math.cos(math.radians(-62)), math.sin(math.radians(-62))]),
     np.array([math.cos(math.radians(-2)), math.sin(math.radians(-2))]))


def arg(u):
    return math.atan2(u[1], u[0]) % (2 * math.pi)


def separate(e, f):
    """True if the ends f of one chord lie on the two arcs of the circle cut by the ends e of another."""
    lo, hi = sorted((arg(e[0]), arg(e[1])))
    return (lo < arg(f[0]) < hi) != (lo < arg(f[1]) < hi)


for i in range(3):
    assert not separate(LINES[i], L)
    for j in range(i):
        assert separate(LINES[i], LINES[j])


def orthocircle(a, b):
    """The centre and radius of the circle through the ends a and b that meets the unit circle at right angles."""
    c = (a + b) / (1 + a @ b)
    return c, math.sqrt(c @ c - 1)


def arc(a, b):
    """The points of the arc of the Poincare disc from a to b, after a check of 40 points mapped from the chord."""
    c, r = orthocircle(a, b)
    assert all(abs(np.linalg.norm(poincare(a + t * (b - a)) - c) - r) < 1e-9 for t in np.linspace(0.01, 0.99, 40))
    s, t = math.atan2(*(a - c)[::-1]), math.atan2(*(b - c)[::-1])
    t = s + (t - s + math.pi) % (2 * math.pi) - math.pi     # the shorter way round, which stays in the disc
    pts = [c + r * np.array([math.cos(x), math.sin(x)]) for x in np.linspace(s, t, 80)]
    assert all(p @ p <= 1 + 1e-9 for p in pts)
    return pts


ARCS = [arc(*e) for e in LINES + [L]]
assert all(abs(np.linalg.norm(p - orthocircle(*e)[0]) - orthocircle(*e)[1]) < 1e-12
           for e in LINES for p in [poincare(P)])

ALT = ("Two discs side by side. Left: three straight chords cross at a point P, and a fourth chord L lies in the "
       "lower right and meets none of them. Right: the same four lines in the Poincare disc are arcs of circles. The "
       "three arcs cross at the image of P, the fourth arc L meets none of them, and each arc ends at the same two "
       "points of the circle as its chord on the left.")


@figure("g2-erl-klein-disc", size=(4.4, 2.2), panels=2, alt=ALT)
def discs(a, b):
    for c in (a, b):
        c.circle((0, 0), 1.0, color="ink", width=0.8)
    for e in LINES:
        a.segment(e[0], e[1], color="accent", width=1.0)
    a.segment(L[0], L[1], color="ink", width=1.0)
    for pts in ARCS[:3]:
        b.path(pts, color="accent", width=1.0)
    b.path(ARCS[3], color="ink", width=1.0)
    # P sits in the gap between two of its lines, a little away from the point.
    for c, q in ((a, P), (b, poincare(P))):
        c.point(q)
        c.label(q, "P", pos=150, gap=4.5, halo=True)
    mid = (L[0] + L[1]) / 2
    a.label(mid, "L", pos="above left")
    b.label(ARCS[3][40], "L", pos="above left")
    for c in (a, b):
        for e in LINES + [L]:
            c.point(e[0], r=1.2)
            c.point(e[1], r=1.2)
