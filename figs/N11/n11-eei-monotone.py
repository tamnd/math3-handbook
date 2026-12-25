"""N11, Chapter 8, fig:eei-monotone. Three eigenvalues of -(A u')' = L u on (0, 1), A = 1 | kappa.

A solution is sin(w x) on the left and a multiple of sin(w (1 - x) / r) on the right, r^2 = kappa, L = w^2.
"""

import math

from mhb.figlib import FULL, figure


def match(w, kappa):
    r = math.sqrt(kappa)
    return math.sin(w / 2) * math.cos(w / 2 / r) * r + math.cos(w / 2) * math.sin(w / 2 / r)


def three(kappa):
    out, w, h = [], 1e-3, 0.01
    a = match(w, kappa)
    while len(out) < 3:
        b = match(w + h, kappa)
        if a * b < 0:
            lo, hi, s = w, w + h, a
            for _ in range(50):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if match(mid, kappa) * s > 0 else (lo, mid)
            out.append(lo * lo)
        w, a = w + h, b
    return out


ONE = three(1.0)
assert all(abs(ONE[k] - ((k + 1) * math.pi) ** 2) < 1e-6 for k in range(3))
assert all(abs(10 * x - y) < 1e-6 for x, y in zip(three(0.1), three(10.0)))  # the reflected string
assert all(0.96 < v / (4 * ((k + 1) * math.pi) ** 2) < 1 for k, v in enumerate(three(100.0)))
KS = [10 ** (-1 + 3 * i / 90) for i in range(91)]
CURVES = [three(k) for k in KS]
for K in range(3):
    assert all(CURVES[i][K] < CURVES[i + 1][K] < 4 * ((K + 1) * math.pi) ** 2 for i in range(90))

ALT = ("Three increasing curves on logarithmic axes, for kappa from 0.1 to 100. Each one rises toward its own dashed "
       "horizontal line. The lines are at 39.5, 158 and 355.")


@figure("n11-eei-monotone", size=(FULL * 0.85, 2.4), aspect="auto", alt=ALT)
def draw(c):
    log = math.log10
    c.axes(-1, 2, log(2), log(500), xlabel=r"\kappa", ylabel=r"\lambda", origin=(-1, log(2)), xticks=[-1, 0, 1, 2],
           xticklabels=["0.1", "1", "10", "100"], yticks=[log(3), 1, log(30), 2, log(300)],
           yticklabels=["3", "10", "30", "100", "300"], over=0.12)
    for k in range(3):
        y = log(4 * ((k + 1) * math.pi) ** 2)
        c.segment((-1, y), (2, y), color="muted", width=0.8, dash="dashed")
        c.path([(log(a), log(v[k])) for a, v in zip(KS, CURVES)], color="accent" if k == 0 else "ink", width=1.3)
        c.label((-0.9, log(CURVES[3][k])), rf"\lambda_{k + 1}", pos="above", size="footnotesize")
        c.point((0, log(ONE[k])), color="ink", r=1.6)
