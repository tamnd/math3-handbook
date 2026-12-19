"""A4, Chapter 7, fig:rcrt-interpolation. The Lagrange basis for the nodes 0, 1 and 3, and an interpolating polynomial.

For the coprime ideals (x), (x - 1) and (x - 3) of R[x], the elements e_i of the Chinese remainder theorem are the
Lagrange basis polynomials l_0 = (x - 1)(x - 3)/3, l_1 = -x(x - 3)/2 and l_2 = x(x - 1)/6: each is 1 at its own node
and 0 at the other two. The polynomial f = 1 l_0 + 3 l_1 + 2 l_2 takes the values 1, 3 and 2 at 0, 1 and 3. The
program checks the values of the l_i at the nodes in exact arithmetic, and the values of f.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure, style

NODES = [0, 1, 3]
VALUES = [1, 3, 2]


def basis(i):
    def l(x):
        v = 1
        for j, a in enumerate(NODES):
            if j != i:
                v = v * (x - a) / (NODES[i] - a)
        return v
    return l


L = [basis(i) for i in range(3)]
for i in range(3):
    for j, a in enumerate(NODES):
        assert L[i](Q(a)) == (1 if i == j else 0)


def f(x):
    return sum(y * l(x) for y, l in zip(VALUES, L))


assert [f(Q(a)) for a in NODES] == VALUES

ALT = ("Left: three parabolas on the interval from -0.5 to 3.5, the Lagrange basis polynomials for the nodes 0, 1 and "
       "3. Each one has the value 1 at its own node and 0 at the other two nodes. Right: one parabola through the "
       "points (0, 1), (1, 3) and (3, 2), the sum of the three basis polynomials with the weights 1, 3 and 2.")


@figure("a4-rcrt-interpolation", size=(FULL, 2.2), panels=2, alt=ALT)
def interpolation(left, right):
    left.axes(-0.5, 3.6, -0.9, 1.5, xlabel="x", ylabel="", xticks=NODES, yticks=[1], xticklabels=["", "1", ""], zero="")
    left.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    left.label((3, 0), "3", pos="below", size="footnotesize", gap=5)
    for i, l in enumerate(L):
        left.function(lambda x, l=l: float(l(x)), -0.45, 3.5, ymax=1.5, color=f"series{i + 1}",
                      dash=style.SERIES_DASH[i], width=style.CURVE)
        left.label((NODES[i], 1.0), rf"l_{i}", pos="above left" if i == 2 else "above right", size="footnotesize", color=f"series{i + 1}", gap=4)
        left.point((NODES[i], 1.0), color=f"series{i + 1}", r=1.8)
    right.axes(-0.5, 3.6, -0.5, 3.6, xlabel="x", ylabel="", xticks=NODES, yticks=[1, 2, 3])
    right.function(lambda x: float(f(Q(x))), -0.3, 3.4, ymax=3.6, color="ink", width=style.CURVE)
    for a, y in zip(NODES, VALUES):
        right.point((a, y), color="ink", r=2.0)
