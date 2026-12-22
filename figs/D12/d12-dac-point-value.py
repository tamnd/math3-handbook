"""D12, Chapter 3, fig:dac-point-value. Two polynomials by values and their product.

A(x) = 1 + x/2 - x^2/4 and B(x) = 1 - x/2 + x^2/4 have degree 2, so their product C = AB has degree 4 and is fixed by
its values at five points. The panels show A and B with their values at x = -2, -1, 0, 1, 2 (left) and C with the five
products A(x_i) B(x_i) (right). The method: the program multiplies the coefficients by the school method, checks that
C(x_i) = A(x_i) B(x_i) at the five points, and recovers the coefficients of C from the five values by Lagrange
interpolation with exact fractions.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

A = [F(1), F(1, 2), F(-1, 4)]
B = [F(1), F(-1, 2), F(1, 4)]
C = [F(0)] * 5
for i, a in enumerate(A):
    for j, b in enumerate(B):
        C[i + j] += a * b
XS = [-2, -1, 0, 1, 2]


def ev(p, x):
    return sum(c * F(x) ** k for k, c in enumerate(p))


VA, VB = [ev(A, x) for x in XS], [ev(B, x) for x in XS]
VC = [a * b for a, b in zip(VA, VB)]
assert VC == [ev(C, x) for x in XS]
assert VC == [-3, F(7, 16), 1, F(15, 16), 1]


def mulpoly(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


L = [F(0)] * 5
for i, xi in enumerate(XS):
    basis, den = [F(1)], F(1)
    for j, xj in enumerate(XS):
        if j != i:
            basis = mulpoly(basis, [F(-xj), F(1)])
            den *= xi - xj
    for k in range(5):
        L[k] += VC[i] * basis[k] / den
assert L == C, (L, C)

ALT = ("Two plots side by side over x from -2 to 2. On the left, a parabola A open downward and a parabola B open upward, each "
       "with five dots at x = -2, -1, 0, 1 and 2. On the right, the curve of the product C = AB, a polynomial of "
       "degree 4, through five dots whose heights are the products of the heights of the dots on the left.")


def curve(c, p, col, dash="solid"):
    c.curve([(x / 50, float(ev(p, F(x, 50)))) for x in range(-110, 111)], color=col, width=style.VECTOR,
            dash=dash)


@figure("d12-dac-point-value", size=(FULL * 0.9, 2.2), panels=2, aspect="auto", share=False, alt=ALT)
def point_value(c1, c2):
    for c in (c1, c2):
        c.view(-2.6, 2.9, -3.6, 3.6)
        c.axes(-2.3, 2.3, -3.2, 3.2, xlabel="x", ylabel="", xticks=XS, yticks=[-3, -2, -1, 1, 2, 3],
               zero="", grid=False, halo=True)
    curve(c1, A, "ink")
    curve(c1, B, "accent", "dashed")
    for x, a, b in zip(XS, VA, VB):
        c1.point((x, float(a)), color="ink", r=1.9)
        c1.point((x, float(b)), color="accent", r=1.9, hollow=True)
    c1.label((0.6, float(ev(A, F(3, 5)))), "A", pos="above", size="footnotesize", gap=4)
    c1.label((-1.5, float(ev(B, F(-3, 2)))), "B", pos="above right", size="footnotesize", color="accent", gap=4)
    curve(c2, C, "ink")
    for x, v in zip(XS, VC):
        c2.point((x, float(v)), color="accent", r=2.0)
    c2.label((1.5, float(ev(C, F(3, 2)))), "C = AB", pos="above", size="footnotesize", gap=5)
