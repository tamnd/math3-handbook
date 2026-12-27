"""N23, Chapter 6, fig:sdpt-debye. Paths of steepest descent of Re f for f(w) = sinh w/cosh(alpha) - w.

On the path Im f = cosh a sin b/cosh(alpha) - b = 0, so a = arcosh(b cosh(alpha)/sin b) for |b| < pi. The program checks that
Re f falls on both sides of the real axis, that the path crosses it at alpha, and the corner for alpha = 0.
"""

import cmath
import math

from mhb.figlib import FULL, figure

ALPHAS = (1.2, 0.5, 0.0)


def path(b, al):
    q = b / math.sin(b) if b else 1.0
    return complex(math.acosh(max(1.0, q * math.cosh(al))), b)


def f(w, al):
    return cmath.sinh(w) / math.cosh(al) - w


for _al in ALPHAS:
    assert abs(path(0, _al) - _al) < 1e-12
    for _k in range(1, 300):
        _b = _k / 100
        assert abs(f(path(_b, _al), _al).imag) < 1e-11
        assert f(path(_b, _al), _al).real < f(path(_b - 0.01, _al), _al).real
assert abs(math.degrees(cmath.phase(path(1e-3, 0.0))) - 60) < 0.01

ALT = ("Three planes with dashed horizontal lines at the heights pi and -pi. In each a curve comes from the right just above the lower "
       "dashed line, turns, crosses the horizontal axis and goes back to the right below the upper dashed line. Left: it "
       "crosses at a dot near 1.2, and a second dot is at -1.2. Middle: the dots are nearer, at 0.5 and -0.5. Right: there is one "
       "dot at 0, and the curve has a corner there.")


@figure("n23-sdpt-debye", size=(FULL, 2.6), alt=ALT, panels=3)
def debye(*panels):
    for c, al in zip(panels, ALPHAS):
        c.view(-1.9, 4.1, -4.4, 3.6)
        c.arrow((-1.9, 0), (4.1, 0), color="muted", width=0.5)
        c.arrow((0, -3.5), (0, 3.6), color="muted", width=0.5)
        for s, name in ((1, r"\pi"), (-1, r"-\pi")):
            c.segment((-1.9, s * math.pi), (4.1, s * math.pi), color="muted", width=0.6, dash="dashed")
            c.label((0, s * math.pi), name, pos="above left" if s > 0 else "below left", size="scriptsize", gap=2)
        bs = [k / 400 * 3.05 for k in range(401)]
        pts = [path(b, al) for b in bs]
        pts = [(z.real, z.imag) for z in pts if z.real <= 3.8]
        c.path([(a, -b) for a, b in pts[::-1]], color="series1", width=1.5)
        c.path(pts, color="series1", width=1.5, arrow="->")
        mid = [p for p in pts if p[1] <= 2.2]
        c.arrow((mid[-1][0], -mid[-1][1]), (mid[-9][0], -mid[-9][1]), color="series1", width=1.5)
        for a in {al, -al}:
            c.point((a, 0), color="ink", r=1.9)
        c.label((1.1, -4.0), rf"\alpha = {al:g}", pos="center", size="footnotesize")
