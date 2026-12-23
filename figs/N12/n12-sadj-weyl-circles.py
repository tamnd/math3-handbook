"""N12, Chapter 2, fig:sadj-weyl-circles. Weyl's circles for z = i and the condition u(0) = 0.

The program runs alg:sadj-weyl-circle (the Go function WeylCircle of examples/N12/extensions) with alpha = 0 and
N = 4000 b steps of the classical Runge-Kutta method, and checks the table of the chapter: for q = 0 the circles
shrink to the point (-1 + i)/sqrt 2, for q = -x^4 the radius stays near 0.24 at b = 6.
"""

import cmath
import math

from mhb.figlib import figure


def weyl(q, z, b, n):
    """Center and radius of the circle at b, for alpha = 0."""
    def rhs(x, s):
        th, dth, ph, dph, _ = s
        w = q(x) - z
        return (dth, w * th, dph, w * ph, abs(ph) ** 2)

    s = (1 + 0j, 0j, 0j, 1 + 0j, 0j)
    h = b / n
    for j in range(n):
        x = j * h
        k1 = rhs(x, s)
        k2 = rhs(x + h / 2, tuple(a + h / 2 * c for a, c in zip(s, k1)))
        k3 = rhs(x + h / 2, tuple(a + h / 2 * c for a, c in zip(s, k2)))
        k4 = rhs(x + h, tuple(a + h * c for a, c in zip(s, k3)))
        s = tuple(a + h / 6 * (c1 + 2 * c2 + 2 * c3 + c4) for a, c1, c2, c3, c4 in zip(s, k1, k2, k3, k4))
    th, dth, ph, dph, p = s
    e = (th.conjugate() * dph - dth.conjugate() * ph) / 2j
    y, p = z.imag, p.real
    return e.conjugate() / (y * p), 1 / (2 * y * p)


def free(x):
    return 0.0


def quartic(x):
    return -x ** 4


BL, BR = (1.5, 2.0, 3.0), (1.5, 2.0, 3.0, 6.0)
LEFT = {b: weyl(free, 1j, b, int(4000 * b)) for b in BL}
RIGHT = {b: weyl(quartic, 1j, b, int(4000 * b)) for b in BR}


def close(cr, c, r):
    return abs(cr[0] - c) < 6e-4 and abs(cr[1] - r) < 6e-4


assert close(LEFT[2.0], -0.8219 + 0.6562j, 0.1741)
assert close(LEFT[3.0], -0.6987 + 0.6807j, 0.0396)
assert close(RIGHT[2.0], -0.9349 + 0.8318j, 0.3761)
assert close(RIGHT[3.0], -0.9059 + 0.7899j, 0.3010)
assert close(RIGHT[6.0], -0.8825 + 0.7635j, 0.2437)
LIM = -cmath.exp(-1j * math.pi / 4)
assert abs(LIM - (-1 + 1j) / math.sqrt(2)) < 1e-12
for d in (LEFT, RIGHT):
    bs = sorted(d)
    for b0, b1 in zip(bs, bs[1:]):
        (c0, r0), (c1, r1) = d[b0], d[b1]
        assert abs(c1 - c0) + r1 <= r0 + 1e-9
assert abs(LIM - LEFT[3.0][0]) < LEFT[3.0][1]

ALT = ("Two panels in the complex plane of m. Left, for q = 0: three nested circles for b = 1.5, 2 and 3, each inside "
       "the one before, shrinking around the point (-1 + i)/sqrt 2, which is marked by a dot. Right, for q = -x^4: four "
       "nested circles for b = 1.5, 2, 3 and 6; they shrink more and more slowly, and the last still has radius about "
       "0.24.")


def panel(c, data, lim):
    c0, r0 = data[min(data)]
    pad = 0.12
    x0, x1 = c0.real - r0 - pad, c0.real + r0 + pad
    y0, y1 = c0.imag - r0 - pad, c0.imag + r0 + pad
    c.view(x0, x1 + 0.05, y0, y1 + 0.05)
    c.axes(x0, x1, y0, y1, xlabel=r"\operatorname{Re} m", ylabel=r"\operatorname{Im} m", xticks=[-1, -0.5],
           yticks=[0.5, 1], origin=(x0, y0), over=0.05)
    for b in sorted(data):
        cen, r = data[b]
        c.circle((cen.real, cen.imag), r, color="accent", width=1.0 if b == max(data) else 0.7)
    if lim is not None:
        c.point((lim.real, lim.imag), r=1.5)
    b = min(data)
    cen, r = data[b]
    c.label((cen.real - r * 0.71, cen.imag + r * 0.71), r"b = 1.5", pos="above left", size="scriptsize",
            color="accent", gap=1)


@figure("n12-sadj-weyl-circles", size=(4.8, 2.4), panels=2, share=False, aspect="equal", alt=ALT)
def weyl_circles(left, right):
    panel(left, LEFT, LIM)
    panel(right, RIGHT, None)
