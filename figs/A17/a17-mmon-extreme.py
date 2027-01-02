"""A17, Chapter 8, fig:mmon-extreme. The extreme points g_lambda of K, and the integrator of the square root.

Left: g_lambda(t) = t/(lambda + (1 - lambda)t) on [0, 4] for lambda = 0, 1/8, 1/4, 1/2, 3/4, 1. Right: the integrator
alpha(lambda) = (2/pi) arcsin(sqrt lambda) of ex:mmon-root-measure on [0, 1]. The method: the program checks that
g_0 = 1, g_1(t) = t, g_lambda(1) = 1, and that g_lambda(t) tends to 1/(1 - lambda) (the value at t = 1e8). It checks
the formula of ex:mmon-root-measure, sqrt t = integral of g_lambda(t) d alpha(lambda), for t = 0.1, 0.5, 2, 4 and 9,
with the substitution lambda = sin(theta)^2, alpha = 2 theta/pi and the trapezoid rule on 20001 points. It checks
that alpha is increasing with alpha(0) = 0, alpha(1/2) = 1/2 and alpha(1) = 1, and that its slope is at least 10 on
[0, 0.0025] and on [0.9975, 1], so it grows fast near both ends. The labels at the right end stand at least 0.34
apart.
"""

import numpy as np

from mhb.figlib import figure, style


def g(lam):
    if np.isscalar(lam) and lam == 0:
        return lambda t: np.ones_like(np.asarray(t, dtype=float))
    return lambda t: t / (lam + (1 - lam) * t)


LAMS = [0.0, 0.125, 0.25, 0.5, 0.75, 1.0]
NAMES = ["0", r"\tfrac18", r"\tfrac14", r"\tfrac12", r"\tfrac34", "1"]
COLS = ["ink", "series5", "series4", "series3", "series2", "series1"]
T = np.linspace(0.0, 4, 401)
assert np.allclose(g(0.0)(T), 1) and np.allclose(g(1.0)(T), T)
for lam in LAMS:
    assert np.isclose(g(lam)(1.0), 1.0)
    if 0 < lam < 1:
        assert np.isclose(g(lam)(1e8), 1 / (1 - lam), rtol=1e-6)
TH = np.linspace(0, np.pi / 2, 20001)
for t in (0.1, 0.5, 2.0, 4.0, 9.0):
    vals = g(np.sin(TH) ** 2)(t) * 2 / np.pi
    assert np.isclose(np.trapezoid(vals, TH), np.sqrt(t), rtol=1e-8)


def alpha(lam):
    return 2 / np.pi * np.arcsin(np.sqrt(lam))


L = np.linspace(0, 1, 2001)
assert np.all(np.diff(alpha(L)) > 0)
assert np.isclose(alpha(0.0), 0) and np.isclose(alpha(0.5), 0.5) and np.isclose(alpha(1.0), 1)
assert (alpha(0.0025) - alpha(0)) / 0.0025 >= 10 and (alpha(1) - alpha(0.9975)) / 0.0025 >= 10
LY = [0.62, 1.0, 1.38, 1.76, 2.3, 3.9]
END = [g(lam)(4.0) for lam in LAMS]
assert all(b > a for a, b in zip(END, END[1:])) and all(b - a >= 0.34 for a, b in zip(LY, LY[1:]))

ALT = ("Two panels. Left: six graphs for t from 0 to 4 that all pass through the point (1, 1). The line t is the top "
       "one on the right, the constant 1 is the bottom one on the right, and four curves between them belong to "
       "lambda = 1/8, 1/4, 1/2 and 3/4; each of them flattens out to the right. Right: an S-shaped increasing curve "
       "alpha from (0, 0) to (1, 1), steep at both ends and less steep in the middle, through the point (1/2, 1/2).")


@figure("a17-mmon-extreme", size=(5.3, 2.5), panels=2, share=False, aspect="auto", ratios=(1.5, 1), alt=ALT)
def extreme(a, b):
    a.axes(0, 4, 0, 4, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4], over=0.3)
    for lam, name, col, y in zip(LAMS, NAMES, COLS, LY):
        f = g(lam)
        a.function(f, 0, 4, n=240, color=col, width=style.CURVE if lam in (0, 1) else style.VECTOR * 1.2)
        a.path([(4.0, f(4.0)), (4.25, y)], color=col, width=style.CONSTR)
        a.label((4.25, y), rf"\lambda = {name}", pos="right", color=col, size="footnotesize")
    a.caption = r"$g_\lambda(t) = t/(\lambda + (1 - \lambda)t)$"
    b.axes(0, 1, 0, 1, xlabel=r"\lambda", ylabel=r"\alpha", xticks=[0.5, 1], yticks=[0.5, 1],
           xticklabels=[r"\tfrac12", "1"], yticklabels=[r"\tfrac12", "1"], over=0.12)
    b.function(alpha, 0, 1, n=400, color="ink")
    b.point((0.5, 0.5), r=1.8)
    b.caption = r"$\alpha(\lambda) = \tfrac{2}{\pi}\arcsin\sqrt\lambda$"
