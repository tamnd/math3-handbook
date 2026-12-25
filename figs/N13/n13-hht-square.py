"""N13, Chapter 3, fig:hht-square. The identity (Hf)^2 = f^2 + 2 H(f Hf) for a triangle.

f(x) = max(0, 1 - |x|) and pi Hf(x) = k(x + 1) - 2 k(x) + k(x - 1) with k(u) = u log|u|. The program computes H(f Hf)
as an integral over t > 0 of (h(x - t) - h(x + t))/(pi t), h = f Hf, by midpoint sums, and checks that it equals
((Hf)^2 - f^2)/2 at the marked points up to 0.001. It checks the formula for Hf in the same way.
"""

import numpy as np

from mhb.figlib import FULL, figure


def k(u):
    u = np.asarray(u, float)
    return np.where(u == 0, 0.0, u * np.log(np.abs(np.where(u == 0, 1.0, u))))


def f(x):
    return np.maximum(0, 1 - np.abs(x))


def Hf(x):
    return (k(np.asarray(x) + 1) - 2 * k(x) + k(np.asarray(x) - 1)) / np.pi


def h(x):
    return f(x) * Hf(x)


def transform(g, x, n=40000):
    t = (np.arange(n) + 0.5) * (abs(x) + 1) / n
    return float(np.sum((g(x - t) - g(x + t)) / t) * (abs(x) + 1) / n / np.pi)


DOTS = [-2.0, -1.5, -1.0, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0]
for x in DOTS:
    assert abs(transform(f, x) - float(Hf(x))) < 1e-3
    assert abs(transform(h, x) - (float(Hf(x)) ** 2 - float(f(x)) ** 2) / 2) < 1e-3
assert abs(transform(h, 0.0) + 0.5) < 1e-3

ALT = ("Two panels over -2.5 < x < 2.5. Left: the triangle f with the height 1 and its transform Hf, an odd curve "
       "with a maximum a little above 1/2, about 0.56, near x = 0.7. Right: the product f Hf, odd and zero outside "
       "[-1, 1], and its transform, an even curve with the value -1/2 at 0. Dots at 13 points lie on this curve.")

XS = np.linspace(-2.5, 2.5, 401)


@figure("n13-hht-square", size=(FULL * 0.95, 2.0), panels=2, share=True, aspect="auto", alt=ALT)
def square(left, right):
    for c in (left, right):
        c.axes(-2.5, 2.5, -0.6, 1, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2],
               yticks=[0.5, 1] if c is left else [-0.5, 0.5, 1],
               yticklabels=[r"\frac12", "1"] if c is left else [r"-\frac12", r"\frac12", "1"], over=0.15)
    left.path([(-0.05, -0.5), (0.05, -0.5)], color="ink", width=0.5)
    left.label((0.08, -0.5), r"-\frac12", pos="right", size="scriptsize", gap=3)
    left.path([(-2.5, 0), (-1, 0), (0, 1), (1, 0), (2.5, 0)], color="ink", width=1.2)
    left.path([(x, float(Hf(x))) for x in XS], color="accent", width=1.4)
    left.label((0.4, 0.6), "f", pos="above right", size="scriptsize")
    left.label((1.5, float(Hf(1.5))), "Hf", pos="above right", color="accent", size="scriptsize")
    left.caption = "$f$ and $Hf$"
    right.path([(x, float(h(x))) for x in XS], color="ink", width=1.2)
    right.path([(x, transform(h, x, 8000)) for x in XS], color="accent", width=1.4)
    for x in DOTS:
        right.point((x, (float(Hf(x)) ** 2 - float(f(x)) ** 2) / 2), color="accent", r=1.6)
    right.label((0.5, float(h(0.5))), r"f \, Hf", pos="above right", size="scriptsize")
    right.label((-0.3, -0.42), r"H(f \, Hf)", pos="left", color="accent", size="scriptsize", gap=5)
    right.caption = r"$f \, Hf$ and $H(f \, Hf)$"
