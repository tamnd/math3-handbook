"""N13, Chapter 11, fig:hrs-opening. Three Gaussian bumps in the plane, and the size of the transform on the unit circle.

With f(x) = sum of exp(-pi |x - x_j|^2) the transform is exp(-pi |xi|^2) times the sum of the waves exp(-2 pi i x_j . xi).
The program compares the wave sum with a Riemann sum of the integral for a few angles.
"""

import cmath
import math

from mhb.figlib import FULL, figure

X = [(-1.4, -0.6), (1.1, -1.0), (0.3, 1.3)]


def waves(t):
    return sum(cmath.exp(-2j * math.pi * (a * math.cos(t) + b * math.sin(t))) for a, b in X)


def transform(t, h=0.125, r=5):
    n = int(r / h)
    s = 0
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = i * h, j * h
            v = sum(math.exp(-math.pi * ((x - a) ** 2 + (y - b) ** 2)) for a, b in X)
            s += v * cmath.exp(-2j * math.pi * (x * math.cos(t) + y * math.sin(t)))
    return s * h * h


for t in (0.0, 1.0, 2.5):
    assert abs(transform(t) - math.exp(-math.pi) * waves(t)) < 1e-9
VALUES = [(math.pi * k / 180, abs(waves(math.pi * k / 180))) for k in range(361)]
assert max(v for _, v in VALUES) <= 3
# the other two bumps add less than 1e-3 on the level circles of one bump
for a, b in X:
    for c, d in X:
        if (a, b) != (c, d):
            assert 2 * math.exp(-math.pi * (math.hypot(a - c, b - d) - 0.86) ** 2) < 1e-3

ALT = ("Left: three round spots in the plane, dark at their centers x_1, x_2 and x_3. Right: a curve over the angles from 0 to "
       "2 pi. It goes up and down many times between 0 and nearly 3, and a dashed line marks the height 3.")


@figure("n13-hrs-opening", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", ratios=(1.0, 1.7), alt=ALT)
def opening(f, g):
    f.view(-2.87, 2.7, -2.4, 2.6)
    for level, k in ((0.1, 0.85), (0.3, 0.68), (0.5, 0.5), (0.8, 0.3)):
        for p in X:
            r = math.sqrt(-math.log(level) / math.pi)
            f.region([(p[0] + r * math.cos(math.pi * i / 45), p[1] + r * math.sin(math.pi * i / 45)) for i in range(90)],
                     color="accent", k=k)
    f.path([(-2.75, -2.3), (2.6, -2.3), (2.6, 2.5), (-2.75, 2.5)], color="ink", width=0.6, closed=True)
    for j, p in enumerate(X):
        q, side = ((p[0] + 0.86, p[1]), "right") if j == 2 else ((p[0], p[1] + 0.86), "above")
        f.label(q, f"x_{j + 1}", pos=side, size="footnotesize", gap=2)
    f.caption = "$f$"
    g.axes(0, 2 * math.pi, 0, 3, xlabel=r"\theta", ylabel="", xticks=[math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi],
           xticklabels=[r"\frac{\pi}{2}", r"\pi", r"\frac{3\pi}{2}", r"2\pi"], yticks=[1, 2, 3], over=0.3)
    g.path([(0, 3), (2 * math.pi, 3)], color="muted", width=0.5, dash="dashed")
    g.curve(VALUES, color="accent")
    g.caption = r"$e^{\pi} |\hat f|$ on the circle"
