"""N12, Chapter 4, fig:spub-halfline. Generalized eigenfunctions of the Dirichlet operator on the half-line.

(a) sin(k x) for k = 1/2, 1, 2 on [0, 4 pi]: each vanishes at 0 and solves -u'' = k^2 u, and none is square
integrable. (b) u(x) = x exp(-x^2/2) and its sine transform (S u)(k) = sqrt(2/pi) int_0^inf u(x) sin(k x) dx, which
is k exp(-k^2/2), the same function: the curve is u and the dots are S u computed by a Riemann sum on [0, 20].
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

KS = [0.5, 1.0, 2.0]
COLS = ["series1", "series2", "series3"]
XMAX = 4 * math.pi


def u(x):
    return x * np.exp(-x * x / 2)


XQ = np.linspace(0, 20, 200001)
DX = XQ[1] - XQ[0]
DOTS = []
for k in np.arange(0.25, 4.01, 0.25):
    s = math.sqrt(2 / math.pi) * float(np.sum(u(XQ) * np.sin(k * XQ))) * DX
    assert abs(s - float(u(k))) < 1e-9, k
    DOTS.append((float(k), s))
for k in KS:
    x, h = 1.3, 1e-4
    d2 = (math.sin(k * (x + h)) - 2 * math.sin(k * x) + math.sin(k * (x - h))) / (h * h)
    assert abs(-d2 - k * k * math.sin(k * x)) < 1e-5

ALT = ("Two panels. Left: three sine waves starting at 0 at the origin, with frequencies 1/2, 1 and 2, the slowest "
       "making one full oscillation, an arch and a trough, over the interval and the fastest four full oscillations; "
       "none decays. Right: the curve x e^(-x^2/2), which rises to about 0.61 at x = 1 and decays, with dots of its "
       "sine transform lying on it.")


@figure("n12-spub-halfline", size=(FULL, 1.9), panels=2, aspect="auto", share=False, alt=ALT)
def halfline(a, b):
    a.axes(0, XMAX, -1.25, 1.2, xlabel="x", ylabel="", origin=(0, -1.25),
           xticks=[math.pi, 2 * math.pi, 3 * math.pi, 4 * math.pi], xticklabels=[r"$\pi$", r"$2\pi$", r"$3\pi$", r"$4\pi$"], yticks=[-1, 0, 1])
    for k, col in zip(KS, COLS):
        a.function(lambda x, k=k: np.sin(k * x), 0, XMAX, n=400, color=col, width=1.0)
    a.label((math.pi, 1.0), r"k = \tfrac12", pos="above", size="scriptsize", color="series1")
    a.label((5 * math.pi / 2, 1.0), "k = 1", pos="above", size="scriptsize", color="series2")
    a.label((13 * math.pi / 4, 1.0), "k = 2", pos="above", size="scriptsize", color="series3")
    b.axes(0, 5, 0, 0.75, xlabel="x, k", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.25, 0.5])
    b.function(u, 0, 5, n=300, color="series1")
    for k, s in DOTS:
        b.point((k, s), color="series2", r=1.4)
    b.label((1, float(u(1.0))), "u = Su", pos="above right", size="footnotesize")
    a.caption = r"$\sin(kx)$"
    b.caption = r"$u$ and $S u$"
