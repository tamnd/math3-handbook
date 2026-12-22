"""N8, Chapter 11, fig:uncp-spectrogram. The chirp exp(i pi c t^2) with c = 2 and its spectrogram.

|V_g f(x, xi)|^2 = sqrt(2/(1 + c^2)) exp(-2 pi (xi - c x)^2/(1 + c^2)) for g(t) = 2^(1/4) exp(-pi t^2). The program
checks this against the integral at several points, the largest value 0.6325, and the half-widths of the bands on
which the value is at least 3/4, 1/2, 1/4 and 1/16 of the largest one.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi
C = 2.0
TOP = math.sqrt(2 / (1 + C * C))
LEVELS = (3 / 4, 1 / 2, 1 / 4, 1 / 16)


def spec(x, xi):
    return TOP * math.exp(-2 * PI * (xi - C * x) ** 2 / (1 + C * C))


def integral(x, xi, m=4000, r=6.0):
    d = 2 * r / m
    s = [-r + j * d for j in range(m + 1)]
    v = sum(cmath.exp(1j * PI * C * (x + u) ** 2 - PI * u * u - 2j * PI * (x + u) * xi) for u in s) * d * 2 ** 0.25
    return abs(v) ** 2


HALF = {q: math.sqrt((1 + C * C) * math.log(1 / q) / (2 * PI)) for q in LEVELS}
assert round(TOP, 4) == 0.6325
for x, xi in ((0, 0), (1, 2), (1, 3), (-0.5, 0.2)):
    assert abs(integral(x, xi) - spec(x, xi)) < 1e-9
for q, h in HALF.items():
    assert abs(spec(0.5, 1 + h) - q * TOP) < 1e-12

ALT = ("Two panels. Left: cos(2 pi t^2) for t from -2 to 2. It is flat near 0 and oscillates faster and faster away "
       "from 0. Right: the plane of x and xi. Four nested bands around the line xi = 2x, darker toward the line, "
       "show where the spectrogram is at least 3/4, 1/2, 1/4 and 1/16 of its largest value 0.6325.")


def band(h, x0, x1, y0, y1):
    """The part of |xi - C x| <= h in the rectangle, as a polygon (cut by four half planes)."""
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for s in (1, -1):
        out = []
        for p, q in zip(pts, pts[1:] + pts[:1]):
            a, b = h - s * (p[1] - C * p[0]), h - s * (q[1] - C * q[0])
            if a >= 0:
                out.append(p)
            if a * b < 0:
                u = a / (a - b)
                out.append((p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1])))
        pts = out
    return pts


@figure("n8-uncp-spectrogram", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def spectrogram(left, right):
    left.axes(-2, 2, -1.1, 1.1, xlabel="t", ylabel="", xticks=[-2, -1, 1, 2], yticks=[-1, 1], over=0.15, origin=(-2, 0),
              zero="", bare=("x-2", "x-1", "x1", "x2"))
    left.function(lambda t: math.cos(PI * C * t * t), -2, 2, n=900, color="accent", width=0.8)
    for t in (-1, 0, 1, 2):
        left.label((t, -1.1), str(t), pos="below", size="footnotesize", gap=2)
    for q, k in zip(reversed(LEVELS), (0.12, 0.26, 0.42, 0.6)):
        right.region(band(HALF[q], -2, 2, -4, 4), color="accent", k=k)
    right.axes(-2, 2, -4, 4, xlabel="x", ylabel=r"\xi", xticks=[-2, -1, 0, 1, 2], yticks=[-4, -2, 0, 2, 4], over=0.2,
               origin=(-2, -4))
    right.segment((-2, -4), (2, 4), color="ink", width=0.8)
    right.label((-0.6, 2.4), r"\xi = 2x", pos="center", size="scriptsize")
