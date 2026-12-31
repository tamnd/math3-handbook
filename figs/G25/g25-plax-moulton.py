"""G25, Chapter 1, fig:plax-moulton. The three bent lines of ex:plax-moulton-lines.

The program computes the bend and the slope of each line from two points, with eq:plax-bend when the points are on
different sides of the axis, and it checks them against the example: (-1, -1), (3/2, -4/3) and (4, -1/2).
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure


def psi(y):
    return y if y >= 0 else 2 * y


def bent(p, q):
    """The bend a and the slope m of the line of Moulton's plane through p and q, with p to the left and above."""
    (x1, y1), (x2, y2) = p, q
    m = F(psi(y2) - psi(y1), x2 - x1)
    assert m < 0
    return x1 - psi(y1) / m, m


PAIRS = [((-1, 0), (1, -1)), ((0, 2), (3, -1)), ((0, 2), (2, 1))]
BENT = [bent(p, q) for p, q in PAIRS]
assert BENT == [(-1, -1), (F(3, 2), F(-4, 3)), (4, F(-1, 2))]


def at(a, m, x):
    y = m * (x - a)
    return y if y >= 0 else y / 2


for (p, q), (a, m) in zip(PAIRS, BENT):
    assert at(a, m, p[0]) == p[1] and at(a, m, q[0]) == q[1]

X0, X1, Y0, Y1 = -3.2, 6.2, -2.3, 3.2
ALT = ("The x-axis and the y-axis with three lines that go down to the right and bend where they cross the x-axis, at "
       "the points -1, 3/2 and 4. Below the axis each line is less steep. A dashed straight line joins (0, 2) and "
       "(3, -1) and crosses the axis at 2. A grey line that goes up to the right is straight.")


@figure("g25-plax-moulton", size=(FULL * 0.8, 2.6), alt=ALT)
def plot(a):
    a.axes(X0, X1, Y0, Y1, xticks=(), yticks=(), over=0.2)
    a.path([(X0, 0.35 * (X0 + 2.6)), (X1, 0.35 * (X1 + 2.6))], color="muted", width=0.8)
    a.segment((-0.9, 2.9), (4.1, -2.1), dash="dashed", width=0.7)
    for k, (b, m) in enumerate(BENT):
        left = max(X0, float(b + F(3) / m))
        a.curve([(left, float(m) * (left - float(b))), (float(b), 0.0), (X1, float(m) / 2 * (X1 - float(b)))]
                if k != 0 else [(left, float(m) * (left - float(b))), (float(b), 0.0), (3.4, -2.2)])
        a.point((float(b), 0.0), hollow=True, r=1.7)
    a.point((-1, 0), "(-1, 0)", pos="below left", size="footnotesize")
    a.point((1, -1), "(1, -1)", pos="below left", size="footnotesize")
    a.point((0, 2), "(0, 2)", pos="above right", size="footnotesize")
    a.point((3, -1), "(3, -1)", pos="above right", size="footnotesize")
    a.point((2, 1), "(2, 1)", pos="above right", size="footnotesize")
    a.view(X0 - 0.3, X1 + 0.5, Y0 - 0.2, Y1 + 0.3)
