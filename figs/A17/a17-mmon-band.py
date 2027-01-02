"""A17, Chapter 8, fig:mmon-band. The band min(1, t) <= f(t) <= max(1, t) with five members of K.

The shaded region is the band of @eq:mmon-band on [0, 4]. The curves are g_(3/4)(t) = 4t/(3 + t),
g_(1/2)(t) = 2t/(1 + t), sqrt t, (1 + t)/2 and g_(1/4)(t) = 4t/(1 + 3t), where g_lambda(t) = t/(lambda + (1 - lambda)t).
The method: the program checks that each curve has the value 1 at t = 1, that it lies in the band on a grid of
[0.01, 4], and that it passes Loewner's test, thm:mmon-loewner-matrix: the Loewner matrices at 200 random lists of
six points in (0, 4] have no eigenvalue below -1e-10. It checks the closed forms of g_(3/4), g_(1/2) and g_(1/4)
against the formula of g_lambda, and that the labels at the right end stand at least 0.3 apart in the order of the
values at t = 4.
"""

import numpy as np

from mhb.figlib import figure, style

RNG = np.random.default_rng(5)


def g(lam):
    return lambda t: t / (lam + (1 - lam) * t)


CURVES = [
    (lambda t: (1 + t) / 2, lambda t: 0.5 + 0 * t, r"\tfrac12(1 + t)", "series4"),
    (lambda t: 4 * t / (3 + t), lambda t: 12 / (3 + t) ** 2, r"g_{3/4}", "series1"),
    (np.sqrt, lambda t: 0.5 / np.sqrt(t), r"\sqrt t", "series3"),
    (lambda t: 2 * t / (1 + t), lambda t: 2 / (1 + t) ** 2, r"g_{1/2}", "series2"),
    (lambda t: 4 * t / (1 + 3 * t), lambda t: 4 / (1 + 3 * t) ** 2, r"g_{1/4}", "series5"),
]
T = np.linspace(0.01, 4, 400)
for lam, k in ((0.75, 1), (0.5, 3), (0.25, 4)):
    assert np.allclose(g(lam)(T), CURVES[k][0](T))


def loewner(f, df, xs):
    X, Y = np.meshgrid(xs, xs, indexing="ij")
    with np.errstate(divide="ignore", invalid="ignore"):
        L = (f(X) - f(Y)) / (X - Y)
    d = np.isclose(X, Y)
    L[d] = df(X[d])
    return L


for f, df, _, _ in CURVES:
    assert np.isclose(f(1.0), 1.0)
    assert np.all(f(T) >= np.minimum(1, T) - 1e-12) and np.all(f(T) <= np.maximum(1, T) + 1e-12)
    for _ in range(200):
        assert np.min(np.linalg.eigvalsh(loewner(f, df, RNG.uniform(0.01, 4, 6)))) > -1e-10
END = [f(4.0) for f, _, _, _ in CURVES]
assert all(a > b for a, b in zip(END, END[1:]))
LY = [2.85, 2.4, 1.95, 1.5, 1.05]
assert all(a - b >= 0.3 for a, b in zip(LY, LY[1:]))

ALT = ("A graph for t from 0 to 4. A shaded band lies between the two broken lines min(1, t) and max(1, t): under the "
       "constant 1 and above the line t on the left of t = 1, and between 1 and t on the right. Five curves run "
       "inside the band and all pass through the point (1, 1). At t = 4 they are, from the top: (1 + t)/2, "
       "g_3/4, the square root, g_1/2 and g_1/4.")


@figure("a17-mmon-band", size=(4.25, 2.7), aspect="auto", alt=ALT)
def band(cv):
    cv.axes(0, 4, 0, 4, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4], over=0.3)
    lower = [(t, min(1.0, t)) for t in np.linspace(0, 4, 81)]
    upper = [(t, max(1.0, t)) for t in np.linspace(4, 0, 81)]
    cv.region(lower + upper, color="muted", k=0.88)
    cv.path([(0, 0), (1, 1), (4, 4)], color="ink", width=style.VECTOR)
    cv.path([(0, 1), (4, 1)], color="ink", width=style.VECTOR)
    cv.label((3.3, 3.3), "t", pos="above left", size="footnotesize")
    cv.point((1, 1), r=1.8)
    for (f, _, text, col), y in zip(CURVES, LY):
        cv.function(f, 0, 4, n=240, color=col)
        cv.path([(4.0, f(4.0)), (4.25, y)], color=col, width=style.CONSTR)
        cv.label((4.25, y), text, pos="right", color=col, size="footnotesize")
