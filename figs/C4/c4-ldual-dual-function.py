"""C4, Chapter 4, fig:ldual-dual-function. The dual function as the lower envelope of affine functions of lambda.

The problem is: minimize x^2 + 1 subject to (x - 2)(x - 4) <= 0. For each x the Lagrange function is the affine
function lambda -> x^2 + 1 + lambda (x - 2)(x - 4), and q is their infimum over x. The program checks the formula
q(lambda) = 1 + 8 lambda - 9 lambda^2 / (1 + lambda) against the minimum over a fine grid of x, checks that each
drawn line lies above q, and that q has its maximum 5 at lambda = 2, where the line of x = 2 is flat at 5."""

import numpy as np

from mhb.figlib import WIDE, figure

XS = (0, 1, 1.5, 2, 2.5, 3)
L1, TMAX = 6.0, 12.0


def line(x):
    return lambda lam: x * x + 1 + lam * (x - 2) * (x - 4)


def q(lam):
    return 1 + 8 * lam - 9 * lam * lam / (1 + lam)


GRID = np.linspace(-2, 8, 20001)
for lam in np.linspace(0, L1, 61):
    assert abs(q(lam) - min(line(x)(lam) for x in GRID)) < 1e-6
    assert all(line(x)(lam) >= q(lam) - 1e-12 for x in XS)
LAMS = np.linspace(0, L1, 6001)
assert abs(max(q(t) for t in LAMS) - 5) < 1e-12 and abs(LAMS[int(np.argmax([q(t) for t in LAMS]))] - 2) < 1e-9
assert line(2)(0) == 5 and line(2)(L1) == 5

ALT = ("Axes lambda and t. Six straight lines, one for each of x = 0, 1, 1.5, 2, 2.5 and 3: the first ones rise "
       "steeply, the line of x = 2 is horizontal at height 5, and the last two fall. Below them a concave curve in the "
       "accent colour, their lower envelope q, rises from 1 to its maximum 5 at lambda = 2, where it touches the "
       "horizontal line, and then falls.")


@figure("c4-ldual-dual-function", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def dual_function(c):
    c.view(-0.5, L1 + 0.9, -0.8, TMAX + 0.9)
    c.axes(0, L1, 0, TMAX, xlabel="\\lambda", ylabel="t", xticks=[1, 2, 3, 4, 5], yticks=[1, 5, 10])
    for x in XS:
        end = min(L1, (TMAX - x * x - 1) / ((x - 2) * (x - 4))) if (x - 2) * (x - 4) > 0 else L1
        c.segment((0, line(x)(0)), (end, line(x)(end)), color="muted", width=0.6)
        c.label((end, line(x)(end)), f"x = {x:g}", pos="right" if end == L1 else "above", size="scriptsize",
                color="muted")
    c.function(q, 0, L1)
    c.point((2, 5), color="accent")
    c.label((4.2, q(4.2)), "q", pos="below", color="accent")
