"""N24, Chapter 1, fig:volt-half-plane. The transform of a kernel on the imaginary axis, and the point 1.

The kernel -(c/2) t^2 e^{-t} has the transform A(z) = -c/(1 + z)^3. The equation A(z) = 1 has the solutions
z = -1 + c^{1/3} w with w^3 = -1. The largest real part is -1 + c^{1/3}/2, which is negative for c < 8. The program checks
this for c = 4 and c = 16, and it counts how often the curve A(iy), y from +infinity to -infinity, goes around 1.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def a(c, y):
    return -c / (1 + 1j * y) ** 3


def curve(c, n=1600):
    """The points A(iy) for y = -tan(x), x from -pi/2 to pi/2."""
    pts = []
    for i in range(1, n):
        x = -math.pi / 2 + math.pi * i / n
        pts.append(a(c, -math.tan(x)))
    return pts


def turns(c):
    ps = [p - 1 for p in curve(c)]
    ps = [complex(-1)] + ps + [complex(-1)]
    return sum(cmath.phase(q / p) for p, q in zip(ps, ps[1:])) / (2 * math.pi)


for _c, _n in ((4, 0), (16, 2)):
    _zeros = [-1 + _c ** (1 / 3) * cmath.exp(1j * math.pi * (2 * _j + 1) / 3) for _j in range(3)]
    assert all(abs(-_c / (1 + _z) ** 3 - 1) < 1e-12 for _z in _zeros)
    assert sum(_z.real > 0 for _z in _zeros) == _n and abs(turns(_c) - _n) < 1e-9
    assert abs(a(_c, math.sqrt(3)) - _c / 8) < 1e-12

ALT = ("Two panels with the same part of the complex plane and a curve that is symmetric in the real axis. A dot marks the "
       "number 1. Left, for c = 4, the whole curve is visible. It has a large loop through minus 4, and a small loop from 0 "
       "to one half. The dot is outside both loops. Right, for c = 16, only the small loop from 0 to 2 is visible, with two "
       "arcs that leave the picture. The dot is inside the small loop.")


@figure("n24-volt-half-plane", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def half_plane(left, right):
    for p, c in ((left, 4), (right, 16)):
        p.axes(-4.4, 3.4, -3.1, 3.1, xlabel="", ylabel="", xticks=[-2], yticks=[], over=0.0)
        piece = []
        for q in [0j] + curve(c) + [0j, complex(9, 9)]:
            if -4.4 < q.real < 3.4 and abs(q.imag) < 3.1:
                piece.append((q.real, q.imag))
            elif piece:
                p.polyline(piece, color="series1" if c == 4 else "series2", width=1.2)
                piece = []
        p.point((1, 0), color="ink", r=1.8)
        p.label((1, -0.35), "1", pos="below right", size="footnotesize", gap=2)
        p.caption = f"$c = {c}$"
