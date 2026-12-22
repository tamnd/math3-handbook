"""N8, Chapter 5, fig:ftr-pairs. Four functions on R (solid) and their Fourier transforms (dashed), on [-3, 3].

(a) The indicator of [-1/2, 1/2] and sin(pi xi)/(pi xi). (b) e^{-|x|} and 2/(1 + 4 pi^2 xi^2). (c) e^{-pi x^2},
its own transform. (d) The Cauchy density 1/(pi (1 + x^2)) and e^{-2 pi |xi|}. The values of the transforms at 0
are the integrals 1, 2, 1, 1. The program computes each transform by the midpoint rule at xi = 0, 0.3, 1.2 and checks
it against the formula (the Cauchy density is cut at |x| = 2000, whose tail costs at most 2/(2000 pi) = 3.2e-4).
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def box(x):
    return 1.0 if abs(x) < 0.5 else 0.5 if abs(x) == 0.5 else 0.0


def sinc(xi):
    return 1.0 if xi == 0 else math.sin(PI * xi) / (PI * xi)


PAIRS = [
    (box, sinc, 0.5, 2000),
    (lambda x: math.exp(-abs(x)), lambda xi: 2 / (1 + 4 * PI * PI * xi * xi), 40, 200000),
    (lambda x: math.exp(-PI * x * x), lambda xi: math.exp(-PI * xi * xi), 8, 20000),
    (lambda x: 1 / (PI * (1 + x * x)), lambda xi: math.exp(-2 * PI * abs(xi)), 2000, 400000),
]


def transform(f, xi, a, m):
    h = 2 * a / m
    return sum(f(x) * math.cos(2 * PI * x * xi) for x in (-a + (k + 0.5) * h for k in range(m))) * h


for (f, g, a, m), tol in zip(PAIRS, (1e-6, 1e-6, 1e-12, 4e-4)):
    for xi in (0, 0.3, 1.2):
        assert abs(transform(f, xi, a, m) - g(xi)) < tol
assert [g(0) for _, g, _, _ in PAIRS] == [1, 2, 1, 1]

ALT = ("Four panels over [-3, 3], each with a function drawn solid and its transform dashed. (a) The box of height 1 "
       "on [-1/2, 1/2] and the sinc curve, 1 at 0 with zeros at the nonzero integers. (b) The peak e^-|x| and the "
       "bell 2/(1 + 4 pi^2 xi^2) of height 2. (c) The Gaussian e^(-pi x^2), equal to its transform: one curve. "
       "(d) The Cauchy density of height 1/pi and the peak e^(-2 pi |xi|) of height 1.")

CAPS = [r"$\mathbf{1}_{[-1/2, 1/2]}$", r"$e^{-|x|}$", r"$e^{-\pi x^2}$", r"$\frac{1}{\pi(1 + x^2)}$"]
TOPS = [1.1, 2.1, 1.1, 1.1]


@figure("n8-ftr-pairs", size=(FULL * 0.95, 3.2), panels=4, cols=2, share=False, aspect="auto", alt=ALT)
def pairs(*cs):
    for c, (f, g, _, _), cap, top in zip(cs, PAIRS, CAPS, TOPS):
        lo = -0.3 if f is box else 0
        yt = [0, 1] if lo < 0 else [1] if top < 2 else [1, 2]
        c.axes(-3.1, 3.1, lo, top, xlabel="", ylabel="", xticks=[-3, -1, 1, 3], yticks=yt, origin=(-3.1, lo),
               over=0.15, zero="")
        if lo < 0:
            c.path([(-3.1, 0), (3.1, 0)], color="muted", width=0.4)
        if f is box:
            c.path([(-3, 0), (-0.5, 0)], color="series1", width=0.9)
            c.path([(-0.5, 1), (0.5, 1)], color="series1", width=0.9)
            c.path([(0.5, 0), (3, 0)], color="series1", width=0.9)
        else:
            c.function(f, -3, 3, n=400, color="series1", width=0.9)
        c.function(g, -3, 3, n=600, color="series2", width=0.9, dash="dashed")
        c.caption = cap
