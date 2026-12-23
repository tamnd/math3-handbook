"""P8, Chapter 7, fig:mci-monotone. The least eigenvalue of f(Q_s) - f(P) for four functions f.

Here P has the rows (2, 1) and (1, 1), and Q_s = P + s diag(1, 1/20). The program computes the functions by
eigenvectors and checks that the least eigenvalue is negative for the exponential function and the square and positive
for the logarithm and minus the inverse, on the whole range 0 < s <= 3 of the figure.
"""

import numpy as np

from mhb.figlib import FULL, figure

P = np.array([[2.0, 1.0], [1.0, 1.0]])
STEP = np.diag([1.0, 0.05])
S = np.linspace(0, 3, 121)


def apply(f, m):
    d, q = np.linalg.eigh(m)
    return (q * f(d)) @ q.T


def least(f):
    return np.array([np.linalg.eigvalsh(apply(f, P + s * STEP) - apply(f, P))[0] for s in S])


EXP, SQUARE, LOG, INVERSE = least(np.exp), least(np.square), least(np.log), least(lambda x: -1 / x)
assert EXP[1:].max() < 0 and SQUARE[1:].max() < 0
assert LOG[1:].min() > 0 and INVERSE[1:].min() > 0
print("ranges", EXP.min(), SQUARE.min(), LOG.max(), INVERSE.max())

ALT = ("Two panels over s from 0 to 3. (a) The solid curve for the exponential function and the dashed curve for the "
       "square start at 0 and are negative for every s > 0. (b) The solid curve for the logarithm and the dashed curve "
       "for minus the inverse start at 0 and are positive for every s > 0.")


@figure("p8-mci-monotone", size=(0.85 * FULL, 1.7), panels=2, share=False, aspect="auto", alt=ALT)
def monotone(a, b):
    a.axes(0, 3, -0.25, 0.05, xlabel="$s$", ylabel="", xticks=[1, 2, 3], yticks=[-0.2, -0.1], origin=(0, 0), over=0.015, zero="",
           xticklabels=["", "", ""])
    b.axes(0, 3, 0, 0.22, xlabel="$s$", ylabel="", xticks=[1, 2, 3], yticks=[0.1, 0.2], over=0.012, zero="")
    for k in (1, 2, 3):
        a.label((k, 0), str(k), pos="above", size="footnotesize")
    for c, full, dashed in ((a, EXP, SQUARE), (b, LOG, INVERSE)):
        c.curve([(float(s), float(v)) for s, v in zip(S, full)], color="accent", width=1.3)
        c.curve([(float(s), float(v)) for s, v in zip(S, dashed)], color="ink", width=0.9, dash="dashed")
    a.caption = r"$e^x$ and $x^2$"
    b.caption = r"$\log x$ and $-1/x$"
