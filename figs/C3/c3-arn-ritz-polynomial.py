"""C3, Chapter 10, fig:arn-ritz-polynomial. The monic polynomial p of degree 4 whose roots are the Ritz values of
four Lanczos steps for A = diag(1, ..., 20) from the vector of ones, against the monic polynomial with four equally
spaced roots in [1, 20].

The Ritz values are 1.9327, 7.1256, 13.8744 and 19.0673. With v the unit vector of equal entries the program
checks that ||p(A)v|| = 733.4, against 751.1 for the roots at the Chebyshev points of [1, 20] and 1851.8 for the
equally spaced roots, and that no monic polynomial of degree 4 does better: a least squares fit of the lower
coefficients gives p again."""

import math

import numpy as np

from _arn import diag_op, lanczos, ritz
from mhb.figlib import WIDE, figure

D = np.arange(1, 21.0)
V = np.ones(20) / math.sqrt(20)
K = 4
THETA = ritz(*lanczos(diag_op(D), V, K)[:2])
assert [round(t, 4) for t in THETA] == [1.9327, 7.1256, 13.8744, 19.0673]
EQ = np.linspace(1, 20, K + 2)[1:-1]
CH = [10.5 + 9.5 * math.cos((2 * j + 1) * math.pi / (2 * K)) for j in range(K)]


def mono(roots):
    return lambda t: float(np.prod([t - r for r in roots]))


def size(f):
    return float(np.linalg.norm([f(x) * vx for x, vx in zip(D, V)]))


P, Q = mono(THETA), mono(EQ)
assert round(size(P), 1) == 733.4 and round(size(mono(CH)), 1) == 751.1 and round(size(Q), 1) == 1851.8
# by thm:arn-minimal, ||p_4(A) v_1|| is the product beta_1 beta_2 beta_3 beta_4 of the Lanczos numbers
assert round(float(np.prod(lanczos(diag_op(D), V, K)[1][:K])), 1) == 733.4
# the best monic polynomial: minimize || (A^4 + c3 A^3 + ... + c0) v || over c by least squares
B = np.array([[x**j * vx for j in range(K)] for x, vx in zip(D, V)])
c, *_ = np.linalg.lstsq(B, -np.array([x**K * vx for x, vx in zip(D, V)]), rcond=None)
assert np.allclose(np.sort(np.roots(np.r_[1, c[::-1]]).real), THETA, atol=1e-8)
YM = 3000

ALT = ("Two quartic curves over t from 0 to 21, with the eigenvalues 1 to 20 marked as ticks on the axis. The "
       "solid curve has its roots at the four Ritz values 1.93, 7.13, 13.87 and 19.07, marked as dots, and stays "
       "within about 1330 in absolute value on [1, 20]. The dashed curve has equally spaced roots and swings much "
       "higher near the ends, past the top of the frame.")


@figure("c3-arn-ritz-polynomial", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def ritz_polynomial(c):
    c.axes(0, 21, -YM, YM, xlabel="t", ylabel="p(t)", xticks=[1, 5, 10, 15, 20], yticks=[-2000, 0, 2000],
           origin=(0, -YM), zero="", grid=False, over=0.4)
    # The t axis is at the bottom, so that no curve crosses its tick labels; the line p = 0 is drawn on its own.
    c.path([(0, 0), (21, 0)], color="ink", width=0.5)
    for f, col, dash in ((Q, "muted", "dashed"), (P, "accent", "solid")):
        ts = [0.6 + 19.8 * i / 800 for i in range(801)]
        run = []
        for t in ts:
            if abs(f(t)) <= YM:
                run.append((t, f(t)))
            elif run:
                c.path(run, color=col, width=1.0, dash=dash)
                run = []
        if run:
            c.path(run, color=col, width=1.0, dash=dash)
    for x in D:
        c.tick((x, 0), length=2.5, color="ink")
    for t in THETA:
        c.point((t, 0), r=1.7, color="accent")
    c.label((10.5, P(10.5)), r"\text{Ritz values as roots}", pos="above", size="footnotesize", color="accent", gap=3)
    c.label((18.4, 2400), r"\text{equally spaced roots}", pos="left", size="footnotesize", color="muted", gap=3)
