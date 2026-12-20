"""T4, Chapter 4, fig:mord-descent.

The descent from 20P on y^2 + y = x^3 - x with P = (0, 0), as four bars whose heights are the naive heights of 20P,
10P, 5P and 2P: 20.34, 5.08, 1.39 and 0. The arrows between bars name the step: subtract O and halve, twice, then
subtract P and halve.

The method: the program computes the multiples with exact fractions, checks the three equations 20P = O + 2 * 10P,
10P = O + 2 * 5P and 5P = P + 2 * 2P as equalities of points, and rounds the heights to the values of the text.
"""

from fractions import Fraction as Fr
from math import log

from mhb.figlib import FULL, figure


def add(p, q):
    """The sum on y^2 + y = x^3 - x; None is O."""
    if p is None:
        return q
    if q is None:
        return p
    (x1, y1), (x2, y2) = p, q
    if x1 == x2:
        if y1 + y2 + 1 == 0:
            return None
        lam = (3 * x1 * x1 - 1) / (2 * y1 + 1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, -lam * x3 - (y1 - lam * x1) - 1)


M, Q = {}, None
for n in range(1, 21):
    Q = add(Q, (Fr(0), Fr(0)))
    M[n] = Q
P = M[1]
assert M[20] == add(None, add(M[10], M[10])) and M[10] == add(M[5], M[5]) and M[5] == add(P, add(M[2], M[2]))
CHAIN = [20, 10, 5, 2]
HT = [log(max(abs(M[n][0].numerator), M[n][0].denominator)) for n in CHAIN]
assert [round(h, 2) for h in HT] == [20.34, 5.08, 1.39, 0.0]
STEPS = ["O", "O", "P"]

ALT = ("Four bars in a row, labelled 20P, 10P, 5P and 2P below, with heights 20.34, 5.08, 1.39 and 0 written above "
       "them; the last bar has no height and shows as a dot on the axis. Under the axis, arrows lead from each "
       "label to the next, marked subtract O and halve, subtract O and halve, and subtract P and halve.")


@figure("t4-mord-descent", size=(FULL, 2.2), aspect="auto", alt=ALT)
def descent(c):
    c.view(-1.2, 12.0, -5.2, 24.5)
    c.axes(0, 11.4, 0, 22, xlabel="", ylabel="h", xticks=(), yticks=[5, 10, 15, 20], over=0.4, zero="")
    xs = [1.2 + 3 * i for i in range(4)]
    for x, n, h in zip(xs, CHAIN, HT):
        if h > 0:
            c.polygon([(x - 0.5, 0), (x + 0.5, 0), (x + 0.5, h), (x - 0.5, h)], fill="series1", color="series1",
                      width=0.4)
        else:
            c.point((x, 0), r=2.0, color="series1")
        c.label((x, -2.0), f"{n}P", pos="center")
        c.label((x, h), f"{h:.2f}" if h > 0 else "0", pos="above", size="footnotesize", gap=2)
    for i, s in enumerate(STEPS):
        a, b = xs[i] + 0.75, xs[i + 1] - 0.75
        c.arrow((a, -2.0), (b, -2.0), width=0.6)
        c.text(((a + b) / 2, -2.0), f"subtract ${s}$, halve", pos="below", size="footnotesize", gap=4)
