"""T8, Chapter 8, fig:drot-convergents. The exponents of the convergents of the cube root of 2 for 1 <= n <= 44.

The program computes the partial quotients of 2^(1/3) with integers from x^3 - 2 and checks the numbers of the text.
"""

from decimal import Decimal as D, getcontext
from math import sqrt

from mhb.figlib import figure

getcontext().prec = 90


def quotients(count):
    """Partial quotients of the root of x^3 - 2 above 1: f(x) becomes -x^3 f(a + 1/x)."""
    a3, a2, a1, a0 = 1, 0, 0, -2
    out = []
    for _ in range(count):
        a = 1
        while ((a3 * (a + 1) + a2) * (a + 1) + a1) * (a + 1) + a0 <= 0:
            a += 1
        out.append(a)
        b0 = ((a3 * a + a2) * a + a1) * a + a0
        b1 = (3 * a3 * a + 2 * a2) * a + a1
        b2 = 3 * a3 * a + a2
        a3, a2, a1, a0 = -b0, -b1, -b2, -a3
    return out


A = quotients(46)
assert A[:15] == [1, 3, 1, 5, 1, 1, 4, 1, 1, 8, 1, 14, 1, 10, 2] and A[35] == 534 == max(A)
ALPHA = D(2) ** (D(1) / 3)
p0, q0, p1, q1 = 1, 0, A[0], 1
PTS = {}
for n in range(1, 45):
    p0, q0, p1, q1 = p1, q1, A[n] * p1 + p0, A[n] * q1 + q0
    e = -(abs(ALPHA - D(p1) / q1)).ln() / D(q1).ln()
    PTS[n] = (float(D(q1).log10()), float(e), q1)
assert PTS[12][2] == 76504 and PTS[34][2] == 57348453460122131
assert [int(PTS[n][1] * 10**4) for n in (1, 2, 3, 4, 5, 12, 34)] == [23772, 33276, 22199, 22211, 24147, 22155, 21627]
assert [n for n in PTS if PTS[n][1] > 3] == [2] and all(2 < PTS[n][1] < 2.5 for n in PTS if n != 2)
XMAX = max(x for x, _, _ in PTS.values())
assert 22 < XMAX < 24.5
LINES = [(3, r"\text{Liouville } 3", 3), (2.5, r"\text{Thue, Siegel } 2.5", 2.555), (sqrt(6), r"\text{Dyson } \sqrt6", 2.395),
         (2, r"\text{Roth } 2", 2)]

ALT = ("A plot of 44 points. The horizontal axis is the decimal logarithm of q from 0 to about 24, the vertical axis is the exponent "
       "from 1.9 to 3.5. Horizontal lines at 3, 2.5, 2.45 and 2. One point, 5/4 with the exponent 3.33, is above the line 3. "
       "All other points are below 2.5, and the later ones come close to the line 2 from above. The point for q_34 near 16.8 "
       "stands out with 2.16.")


@figure("t8-drot-convergents", size=(5.2, 3.0), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.6, 33, 1.66, 3.58)
    c.axes(0, 24.6, 1.85, 3.5, xlabel=r"\log_{10}q_n", ylabel="", xticks=[5, 10, 15, 20], yticks=[2, 2.5, 3], origin=(0, 1.85),
           zero="0", over=0)
    for y, name, ly in LINES:
        c.path([(0, y), (24.6, y)], color="series2" if y == 2 else "muted", width=0.7, dash="solid" if y == 2 else "dashed")
        c.label((24.8, ly), name, pos="right", color="series2" if y == 2 else "muted", size="footnotesize")
    for n, (x, e, _) in PTS.items():
        c.point((x, e), color="series1", r=1.4)
    c.label((PTS[2][0], PTS[2][1]), "5/4", pos="right", size="footnotesize")
    c.label((PTS[34][0], PTS[34][1]), "q_{34}", pos="above", size="footnotesize")
