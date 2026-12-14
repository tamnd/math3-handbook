"""A1, Chapter 5, fig:polynomial-basis. Two bases of P_2, drawn as graphs on [-0.4, 2.4].

(a) The monomials 1, x, x^2. (b) The Lagrange basis for the points 0, 1, 2: L0 = (x - 1)(x - 2)/2, L1 = -x(x - 2),
L2 = x(x - 1)/2. The method: the program checks L_j(i) = 1 for i = j and 0 for i != j, and marks these nine values
as dots.
"""

from mhb.figlib import FULL, figure, style


def L0(x):
    return (x - 1) * (x - 2) / 2


def L1(x):
    return -x * (x - 2)


def L2(x):
    return x * (x - 1) / 2


LAG = (L0, L1, L2)
for j, Lj in enumerate(LAG):
    for i in range(3):
        assert Lj(i) == (1 if i == j else 0)
X0, X1 = -0.4, 2.4
DASH = ("solid", "dashed", "dotted")

ALT = ("Two panels of graphs. Left: the constant 1, the line x and the parabola x squared. Right: three parabolas "
       "L0, L1 and L2; each is 1 at one of the points 0, 1, 2 and 0 at the other two, marked with dots.")


@figure("a1-polynomial-basis", size=(FULL, 2.2), panels=2, alt=ALT)
def polys(a, b):
    for c in (a, b):
        c.view(-0.6, 2.9, -0.7, 2.6)
        c.segment((-0.6, 0), (2.6, 0), color="muted", width=style.AXIS)
        c.segment((0, -0.7), (0, 2.6), color="muted", width=style.AXIS)
        for t in (1, 2):
            c.tick((t, 0))
            c.label((t, 0), str(t), pos="below", size="footnotesize")
    a.function(lambda x: 1.0 + 0 * x, X0, X1, color="ink", width=style.VECTOR)
    a.function(lambda x: x, X0, X1, color="ink", width=style.VECTOR, dash="dashed", ymax=2.5)
    a.function(lambda x: x * x, X0, X1, color="accent", width=style.CURVE, ymax=2.5)
    a.label((2.4, 1.0), "1", pos="right")
    a.label((2.4, 2.4), "x", pos="right")
    a.label((1.58, 2.5), "x^2", pos="left", color="accent")
    a.caption = "monomials"
    b.tick((0, 1), direction=(1, 0))
    b.label((0, 1), "1", pos="left", size="footnotesize")
    for j, Lj in enumerate(LAG):
        b.function(Lj, X0, X1, color="accent" if j == 1 else "ink",
                   width=style.CURVE if j == 1 else style.VECTOR, dash=DASH[j], ymax=2.5)
        for i in range(3):
            b.point((i, Lj(i)), r=1.6, hollow=(i != j))
    b.label((-0.3, L0(-0.3)), "L_0", pos="right")
    b.label((1.0, 1.0), "L_1", pos="above", color="accent")
    b.label((2.3, L2(2.3)), "L_2", pos="left")
    b.caption = "Lagrange basis for 0, 1, 2"
