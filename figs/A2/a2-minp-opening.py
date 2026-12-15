"""A2, Chapter 5, fig:minp-opening. The powers of A in the plane that I and A span.

A = [[1, 2], [3, 4]]. Each power A^k is a combination a I + b A, drawn as the point (a, b): I = (1, 0), A = (0, 1),
A^2 = 2I + 5A = (2, 5) and A^3 = 10I + 27A = (10, 27). The vertical axis is drawn at 0.3 of the scale of the
horizontal one. The method: the program computes the powers with fractions and solves for a and b.
"""

from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure, style


def mul(p, q):
    return [[sum(p[i][k] * q[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


A = [[Fr(1), Fr(2)], [Fr(3), Fr(4)]]
A2 = mul(A, A)
A3 = mul(A2, A)


def coords(m):
    """The pair (a, b) with m = a I + b A: the off-diagonal entries give b, the corner (0, 0) gives a."""
    b = m[0][1] / A[0][1]
    a = m[0][0] - b * A[0][0]
    assert m == [[a + b * A[0][0], b * A[0][1]], [b * A[1][0], a + b * A[1][1]]]
    return a, b


assert coords(A2) == (2, 5)                                 # A^2 = 2I + 5A
assert coords(A3) == (10, 27)                               # A^3 = 10I + 27A
SY = 0.3
PTS = {"I": (1, 0), "A": (0, 1), "A^2": coords(A2), "A^3": coords(A3)}

ALT = ("Axes labelled 'coefficient of I' across and 'coefficient of A' up. Arrows from the origin to the points "
       "I = (1, 0), A = (0, 1), A squared = (2, 5) and A cubed = (10, 27). The vertical scale is compressed.")


@figure("a2-minp-opening", size=(WIDE, 2.7), alt=ALT)
def opening(c):
    c.axes(0, 11, 0, 27 * SY, xlabel="\\text{coefficient of } I", ylabel="\\text{coefficient of } A",
           xticks=[0, 2, 4, 6, 8, 10], yticks=[k * 5 * SY for k in range(6)],
           yticklabels=[str(5 * k) for k in range(6)])
    pos = {"I": "below", "A": "above right", "A^2": "right", "A^3": "right"}
    for name, (a, b) in PTS.items():
        p = (float(a), float(b) * SY)
        col = "accent" if name in ("A^2", "A^3") else "ink"
        c.arrow((0, 0), p, color=col, width=style.VECTOR)
        c.point(p, label=f"{name} = ({a}, {b})" if name in ("A^2", "A^3") else name, pos=pos[name], color=col)
