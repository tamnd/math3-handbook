"""T1, Chapter 6, fig:sqs-gaussian-division. Division with remainder in Z[i].

Divide a = 27 + 23i by b = 8 + i. The quotient a/b = (239 + 157i)/65 = 3.68 + 2.42i lies in the unit square around
the lattice point k = 4 + 2i, so it is within sqrt(2)/2 of it. The remainder r = a - kb = -3 + 3i has norm 18, less
than N(b) = 65. The program checks the arithmetic.
"""

import math

from mhb.figlib import figure

A, B = complex(27, 23), complex(8, 1)
Q = A / B
K = complex(round(Q.real), round(Q.imag))
R = A - K * B
assert abs(Q - complex(239, 157) / 65) < 1e-12 and K == complex(4, 2) and R == complex(-3, 3)
assert R.real ** 2 + R.imag ** 2 == 18 < B.real ** 2 + B.imag ** 2 == 65 and abs(Q - K) <= math.sqrt(2) / 2

ALT = ("Part of the lattice of Gaussian integers, with x from 0 to 5 and y from 0 to 4. The quotient (27 + 23i) "
       "divided by (8 + i), about 3.68 + 2.42i, is a blue point. The nearest lattice point 4 + 2i is orange, with "
       "the unit square around it shaded. A short arrow joins them; its length is at most half the diagonal of "
       "the square.")


@figure("t1-sqs-gaussian-division", size=(2.7, 2.2), alt=ALT)
def division(c):
    c.axes(0, 5.4, 0, 4.4, xlabel=r"\mathrm{Re}", ylabel=r"\mathrm{Im}", xticks=[1, 2, 3, 4, 5],
           yticks=[1, 2, 3, 4], over=0.2)
    for x in range(0, 6):
        for y in range(0, 5):
            c.point((x, y), color="muted", r=0.9)
    k = (K.real, K.imag)
    c.region([(3.5, 1.5), (4.5, 1.5), (4.5, 2.5), (3.5, 2.5)], color="series2", k=0.8, edge="series2")
    c.arrow((Q.real, Q.imag), k, color="ink", width=0.6)
    c.point((Q.real, Q.imag), color="series1", r=1.6)
    c.label((Q.real, Q.imag), r"\alpha/\beta", pos="above left", size="scriptsize", color="series1")
    c.point(k, color="series2", r=1.6)
    c.label((K.real, K.imag - 0.5), r"\kappa = 4 + 2i", pos="below", size="scriptsize", color="series2")
