"""N12, Chapter 7, fig:krel-hardy. The family that shows that the constant of Hardy's inequality is best.

In R^3, c = 1/2 and u_eps(x) = phi(|x|) with phi(r) = r^(eps - 1/2) (1 - r) on r < 1. (a) phi for eps = 0.4, 0.2,
0.1, scaled to the value 1 at r = 0.1, on 0.01 <= r <= 1. (b) The ratio int |grad u|^2 / int |u|^2 |x|^-2 against
eps. Both integrals are omega times elementary integrals; the ratio is exactly (eps + 1/2)^2, which decreases to the
best constant 1/4 as eps -> 0. The program checks the closed forms against quadrature and the monotonicity.
"""

import numpy as np

from mhb.figlib import FULL, figure


def ratio(e):
    a = e - 0.5
    num = a * a / (2 * e) - 2 * a * (a + 1) / (2 * e + 1) + (a + 1) ** 2 / (2 * e + 2)
    den = 1 / (2 * e) - 2 / (2 * e + 1) + 1 / (2 * e + 2)
    assert abs(den - 1 / (e * (2 * e + 1) * (2 * e + 2))) < 1e-9 * den
    return num / den


for e in (0.3, 0.6, 0.9):
    t = np.linspace(0, 1, 400001)
    r = t ** (1 / (2 * e))  # r^(2 eps - 1) dr = dt / (2 eps), which removes the singularity
    num = np.trapezoid((e - 0.5 - (e + 0.5) * r) ** 2, t) / (2 * e)
    den = np.trapezoid((1 - r) ** 2, t) / (2 * e)
    assert abs(num / den - ratio(e)) < 1e-5
EPS = np.linspace(0.01, 1, 100)
RAT = np.array([ratio(e) for e in EPS])
assert np.all(np.diff(RAT) > 0) and np.max(np.abs(RAT - (EPS + 0.5) ** 2)) < 1e-9


def profile(e):
    return lambda r: (r / 0.1) ** (e - 0.5) * (1 - r) / 0.9


assert abs(profile(0.1)(0.01) - 10 ** 0.4 * 0.99 / 0.9) < 1e-12

ALT = ("Two panels. Left: on 0.01 <= r <= 1, three profiles that equal 1 at r = 0.1, rise towards r = 0 and fall "
       "to 0 at r = 1; the one for eps = 0.1 rises highest, to about 2.8. Right: against eps from 0 to 1, the "
       "ratio rises from 1/4 (a dashed level) to 2.25, as the parabola (eps + 1/2)^2.")


@figure("n12-krel-hardy", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def hardy(a, b):
    a.axes(0, 1, 0, 3, xlabel="r", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3])
    for e, col in ((0.4, "series1"), (0.2, "series2"), (0.1, "series3")):
        a.function(profile(e), 0.01, 1, n=300, color=col)
    a.point((0.1, 1), color="ink", r=1.2)
    a.label((0.02, profile(0.1)(0.02)), "\\varepsilon = 0.1", pos="right", size="scriptsize", color="series3")
    a.label((0.5, profile(0.4)(0.5)), "\\varepsilon = 0.4", pos="above right", size="scriptsize",
            color="series1")
    b.axes(0, 1, 0, 2.4, xlabel="\\varepsilon", ylabel="", xticks=[0.5, 1], yticks=[0.25, 1, 2],
           yticklabels=["\\tfrac14", "1", "2"])
    b.curve(list(zip(EPS.tolist(), RAT.tolist())), color="series1")
    b.segment((0, 0.25), (1, 0.25), color="series2", width=0.7, dash="dashed")
    a.caption = r"profiles $\varphi$, scaled"
    b.caption = r"$\int |\nabla u_\varepsilon|^2 \big/ \int |u_\varepsilon|^2 |x|^{-2}$"
