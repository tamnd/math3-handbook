"""N12, Chapter 9, fig:mmax-principle. The min-max values of -d^2/dx^2 - 6 sech^2 x.

The operator has the eigenvalues -4 and -1, with the eigenfunctions sech^2 x and tanh x sech x, and the essential
spectrum [0, infinity). (a) The spectrum on an energy axis. (b) mu_k against k = 1, ..., 7: -4, -1 and then 0. The
program checks the two eigenfunctions by centred differences, and checks that a finite difference matrix on
[-L, L] has exactly two eigenvalues below -0.05, close to -4 and -1.
"""

import numpy as np

from mhb.figlib import FULL, figure

H = 1e-3
X = np.arange(-15, 15, H)


def residual(u, e):
    y = u(X)
    d2 = (y[2:] - 2 * y[1:-1] + y[:-2]) / H ** 2
    v = -6 / np.cosh(X[1:-1]) ** 2
    return np.max(np.abs(-d2 + v * y[1:-1] - e * y[1:-1]))


assert residual(lambda x: 1 / np.cosh(x) ** 2, -4) < 1e-5
assert residual(lambda x: np.tanh(x) / np.cosh(x), -1) < 1e-5

L, M = 20.0, 2000
h = 2 * L / M
xs = -L + h * np.arange(1, M)
mat = np.diag(2 / h ** 2 - 6 / np.cosh(xs) ** 2) - np.diag(np.ones(M - 2) / h ** 2, 1) \
    - np.diag(np.ones(M - 2) / h ** 2, -1)
ev = np.linalg.eigvalsh(mat)
low = ev[ev < -0.05]
assert len(low) == 2 and abs(low[0] + 4) < 5e-3 and abs(low[1] + 1) < 5e-3

MU = [-4, -1, 0, 0, 0, 0, 0]

ALT = ("Two panels. Left: an energy axis from -5 to 3 with dots at -4 and -1 and a thick bar from 0 to the right, "
       "the essential spectrum. Right: the values mu_k against k = 1 to 7: -4 at k = 1, -1 at k = 2 and 0 for "
       "every k from 3 on, on a dashed line at Sigma = 0.")


@figure("n12-mmax-principle", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def principle(a, b):
    a.path([(-5.2, -1), (3.4, 1)], color=None)
    a.path([(-5.2, 0), (3.4, 0)], color="ink", width=0.5, arrow="->")
    a.label((3.4, 0), "t", pos="below left", gap=2)
    for x in (-4, -1, 0, 2):
        a.tick((x, 0), (0, 1))
        a.label((x, 0), f"{x}", pos="below", size="footnotesize", gap=2.6)
    a.segment((0, 0), (3.2, 0), color="series1", width=2.6)
    for x in (-4, -1):
        a.point((x, 0), color="series2", r=1.8)
    a.label((-4, 0), "\\lambda_1", pos="above", size="scriptsize", color="series2", gap=4)
    a.label((-1, 0), "\\lambda_2", pos="above", size="scriptsize", color="series2", gap=4)
    a.label((1.6, 0), "\\sigma_{ess}", pos="above", size="scriptsize", color="series1", gap=4)
    b.axes(0, 7.5, -4.5, 1, xlabel="k", ylabel="", xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[-4, -1, 0],
           origin=(0, -4.5), over=0.3)
    b.segment((0, 0), (7.5, 0), color="muted", width=0.6, dash="dashed")
    b.label((7.5, 0), "\\Sigma", pos="above left", size="scriptsize", color="muted")
    for k, m in enumerate(MU, 1):
        b.point((k, m), color="series2" if m < 0 else "series1", r=1.6)
    b.label((1, -4), "\\mu_1", pos="right", size="scriptsize", color="series2")
    b.label((2, -1), "\\mu_2", pos="right", size="scriptsize", color="series2")
    a.caption = r"the spectrum"
    b.caption = r"$\mu_k(A)$ against $k$"
