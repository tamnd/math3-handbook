"""T3, Chapter 1, fig:ands-hyperbola. The lattice points under the hyperbola ab = 30 and the two strips.

The program checks the count D(30) = 111 with the hyperbola method."""

from _ands import tau
from mhb.figlib import WIDE, figure, tint

X, Y, Z = 30, 5, 6
first = sum(X // a for a in range(1, Y + 1))
second = sum(X // b for b in range(1, Z + 1))
D = sum(tau(n) for n in range(1, X + 1))
assert Y * Z == X and first + second - Y * Z == D == 111
ALT = ("Lattice points (a, b) with positive coordinates on and under the curve ab = 30, for a and b up to 30. A light vertical "
       "strip covers the points with a at most 5, and a light horizontal strip the points with b at most 6. The "
       "rectangle where they cross is darker, and its corner (5, 6) lies on the curve. Every point is in a strip.")


@figure("t3-ands-hyperbola", size=(WIDE, 2.9), aspect="auto", alt=ALT)
def hyperbola(c):
    curve = [(X / b, b) for b in [30.5 - 29.5 * i / 200 for i in range(201)]]
    up = [p for p in curve if p[0] <= Y]
    c.region([(0.5, 0.5), (0.5, 30.5)] + [p for p in up if p[0] > 0.5] + [(Y + 0.4, X / (Y + 0.4)), (Y + 0.4, 0.5)], k=0.85)
    low = [p for p in curve if p[0] > X / (Z + 0.4)]
    c.region([(0.5, 0.5), (0.5, Z + 0.4), (X / (Z + 0.4), Z + 0.4)] + low + [(30.5, 1), (30.5, 0.5)], k=0.85)
    c.region([(0.5, 0.5), (Y + 0.4, 0.5), (Y + 0.4, Z + 0.4), (0.5, Z + 0.4)], k=0.6)
    c.axes(0, 30.5, 0, 30.5, xlabel="a", ylabel="b", xticks=[1, 5, 10, 20, 30], yticks=[1, 6, 10, 20, 30], over=1.2, zero="")
    c.curve(curve, width=1.0)
    for a in range(1, X + 1):
        for b in range(1, X // a + 1):
            c.point((a, b), color="ink", r=0.9)
    c.label((12, 6.5), "ab = 30", pos="above right", size="footnotesize")
