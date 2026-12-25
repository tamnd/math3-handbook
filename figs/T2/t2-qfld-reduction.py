"""T2, Chapter 8, fig:qfld-reduction. The reduction of the form [31, 45, 17] of discriminant -83.

The program runs the algorithm (shift b into (-a, a], exchange if c < a), checks the four forms, and checks that a
shift by k moves the root by k and that an exchange is t -> -1/t.
"""

import math

from mhb.figlib import FULL, figure

D = -83


def root(f):
    return complex(-f[1], math.sqrt(-D)) / (2 * f[0])


f = (31, 45, 17)
STEPS, MOVES = [f], []
while True:
    a, b, c = f
    assert b * b - 4 * a * c == D
    if not -a < b <= a:
        k = math.ceil((b - a) / (2 * a))                 # b - 2ak lies in (-a, a]
        g = (a, b - 2 * a * k, a * k * k - b * k + c)
        assert abs(root(g) - root(f) - k) < 1e-12
        MOVES.append(k)
    elif c < a:
        g = (c, -b, a)
        assert abs(root(g) + 1 / root(f)) < 1e-12
        MOVES.append(None)
    else:
        break
    STEPS.append(g)
    f = g
assert STEPS == [(31, 45, 17), (31, -17, 3), (3, 17, 31), (3, -1, 7)] and MOVES == [1, None, 3]

ALT = ("The upper half plane with the unit circle and the strip of width 1 around the vertical axis. The part of the "
       "strip above the circle is shaded. Four points are joined by arrows. A short arrow goes to the right near the "
       "real line, a long one goes up to the left to a point near -2.8 + 1.5i, and a horizontal one ends in the shaded "
       "region.")


@figure("t2-qfld-reduction", size=(FULL, 3.0), alt=ALT)
def plot(c):
    top = 2.05
    arch = [(math.cos(t * math.pi / 180), math.sin(t * math.pi / 180)) for t in range(60, 121, 2)]
    c.region([(0.5, top), *arch, (-0.5, top)], color="accent")
    c.segment((-3.3, 0), (1.25, 0), color="muted", width=0.5)
    for n in range(-3, 2):
        c.tick((n, 0), (1, 0))
        c.label((n, 0), str(n), pos="below", size="footnotesize")
    c.arc((0, 0), 1, 0, 180, color="muted", width=0.6)
    for x in (-0.5, 0.5):
        c.segment((x, 0.36), (x, top), color="muted", width=0.6, dash="dashed")
    pts = [(root(f).real, root(f).imag) for f in STEPS]
    names = (r"\tau \mapsto \tau + 1", r"\tau \mapsto -1/\tau", r"\tau \mapsto \tau + 3")
    for p, q, name in zip(pts, pts[1:], names):
        L = math.dist(p, q)
        u = ((q[0] - p[0]) / L, (q[1] - p[1]) / L)
        g = 0.045
        c.arrow((p[0] + g * u[0], p[1] + g * u[1]), (q[0] - g * u[0], q[1] - g * u[1]), color="accent", width=1.0)
    for (p, f, pos) in zip(pts, STEPS, ("above", "right", "above", "above")):
        c.point(p, color="ink", r=2.1)
        c.label(p, "[%d, %d, %d]" % f, pos=pos, size="footnotesize", gap=4)
    c.label((-1.35, 0.92), names[1], pos="above right", size="footnotesize", color="accent")
    c.label((-1.45, pts[2][1]), names[2], pos="above", size="footnotesize", color="accent")
