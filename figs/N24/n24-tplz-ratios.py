"""N24, Chapter 10, fig:tplz-ratios. The numbers D_n / 2^n for the symbol 5/2 - z - 1/z, n = 1, ..., 8.

The determinants come from the recursion D_n = (5/2) D_{n-1} - D_{n-2} in exact fractions. The program checks them
with the formula (4/3) 2^n - (1/3) 2^{-n}.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

D = [Fraction(1), Fraction(5, 2)]
while len(D) < 9:
    D.append(Fraction(5, 2) * D[-1] - D[-2])
for _n, _d in enumerate(D):
    assert _d == Fraction(4, 3) * 2 ** _n - Fraction(1, 3) / 2 ** _n
R = [D[n] / 2 ** n for n in range(1, 9)]
assert R[0] == Fraction(5, 4) and all(x < y < Fraction(4, 3) for x, y in zip(R, R[1:]))
assert Fraction(4, 3) - R[-1] < Fraction(1, 10 ** 5)

ALT = ("Eight dots over n = 1 to 8. They start at 1.25 for n = 1, rise to 1.31 for n = 2, and from n = 4 on they lie on a "
       "dashed horizontal line at the height 4/3. The vertical axis runs from 1.24 to 1.34.")


def y(v):
    """The height of the value v: 40 units for one unit of the ratio, from 1.24."""
    return 40 * (float(v) - 1.24)


@figure("n24-tplz-ratios", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def ratios(c):
    c.axes(0, 8.3, 0, 4, xlabel="n", ylabel="D_n / 2^n", xticks=list(range(1, 9)),
           yticks=[y(v) for v in (1.24, 1.26, 1.28, 1.3, 1.32)],
           yticklabels=["1.24", "1.26", "1.28", "1.30", "1.32"], over=0.4, zero="")
    c.segment((0, y(4 / 3)), (8.3, y(4 / 3)), color="muted", width=0.8, dash="dashed")
    c.label((0, y(4 / 3)), r"\frac43", pos="left", size="footnotesize", gap=4)
    pts = [(n + 1, y(r)) for n, r in enumerate(R)]
    c.polyline(pts, color="series1", width=0.6)
    c.points(pts, color="series1", r=2.1)
