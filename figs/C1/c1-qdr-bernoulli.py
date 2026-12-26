"""C1, Chapter 6, fig:qdr-bernoulli. The Bernoulli polynomials B_1, ..., B_4 on [0, 1].

They are built from B_0 = 1 by B_k' = k B_(k-1) and int_0^1 B_k = 0, in exact fractions. The program checks the
closed forms x - 1/2, x^2 - x + 1/6, x^3 - 3x^2/2 + x/2 and x^4 - 2x^3 + x^2 - 1/30, that B_k(0) = B_k(1) for
k >= 2, the symmetry B_k(1 - x) = (-1)^k B_k(x), and that the values B_k(0) agree with the Bernoulli numbers of the
recurrence.
"""

from fractions import Fraction

import numpy as np

from _qdr import bernoulli
from mhb.figlib import FULL, figure, style

polys = [[Fraction(1)]]  # coefficients, constant first
for k in range(1, 5):
    prev = polys[-1]
    q = [Fraction(0)] + [k * c / (i + 1) for i, c in enumerate(prev)]  # an antiderivative of k B_(k-1)
    q[0] = -sum(c / (i + 1) for i, c in enumerate(q))  # make the integral over [0, 1] zero
    polys.append(q)
F = Fraction
assert polys[1] == [F(-1, 2), 1] and polys[2] == [F(1, 6), -1, 1] and polys[3] == [0, F(1, 2), F(-3, 2), 1]
assert polys[4] == [F(-1, 30), 0, 1, -2, 1]
B = bernoulli(4)
for k in range(1, 5):
    assert polys[k][0] == B[k]
    if k >= 2:
        assert sum(polys[k]) == polys[k][0]
X = np.linspace(0, 1, 201)
VAL = [np.polyval([float(c) for c in reversed(p)], X) for p in polys]
for k in range(1, 5):
    assert np.allclose(VAL[k][::-1], (-1) ** k * VAL[k])

ALT = ("Four curves over x from 0 to 1. B_1 is the line from -1/2 to 1/2. B_2 is a parabola with value 1/6 at both "
       "ends and -1/12 in the middle. B_3 is a small S shape through 0 at 0, 1/2 and 1. B_4 (accent) is a flat hump "
       "with value -1/30 at both ends and 7/240 in the middle.")


@figure("c1-qdr-bernoulli", size=(FULL * 0.75, 2.2), aspect="auto", alt=ALT)
def bern(c):
    c.axes(0, 1, -0.5, 0.5, xlabel="x", ylabel="", xticks=[0, 0.5, 1], yticks=[-0.5, 0, 0.5], origin=(0, -0.5),
           zero="", over=0.05, grid=True)
    for k in range(1, 5):
        c.curve([(float(x), float(v)) for x, v in zip(X, VAL[k])], color="accent" if k == 4 else "ink",
                width=style.CURVE if k == 4 else style.VECTOR, dash="dashed" if k == 3 else "solid")
    c.label((1, 0.5), "B_1", pos="right", size="footnotesize")
    c.label((1, 1 / 6), "B_2", pos="right", size="footnotesize")
    c.label((0.21, float(VAL[3][42])), "B_3", pos="above", size="footnotesize", gap=3)
    c.label((1, -1 / 30), "B_4", pos="right", size="footnotesize", color="accent")
