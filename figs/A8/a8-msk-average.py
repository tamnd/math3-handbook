"""A8, Chapter 2, fig:msk-average. Four conjugates of a projection under the rotations of C_4, and their average.

R is the rotation through 90 degrees and pi = [[1, -1], [0, 0]] is the projection onto the x-axis along the line of
(1, 1). The program checks that each conjugate R^k pi R^{-k} is a projection, that they alternate between pi and the
projection [[0, 0], [1, 1]] onto the y-axis along the line of (1, -1), and that their average is (I + R)/2, which
commutes with R but is not a projection: the x-axis is not invariant, so the theorem does not apply.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def app(a, v):
    return (a[0][0] * v[0] + a[0][1] * v[1], a[1][0] * v[0] + a[1][1] * v[1])


I = [[1, 0], [0, 1]]
R = [[0, -1], [1, 0]]
RI = [[0, 1], [-1, 0]]
PI = [[1, -1], [0, 0]]
CONJ = []
A, B = I, I
for k in range(4):
    CONJ.append(mul(mul(A, PI), B))
    A, B = mul(R, A), mul(B, RI)
assert all(mul(P, P) == P for P in CONJ)
assert CONJ[0] == CONJ[2] == PI and CONJ[1] == CONJ[3] == [[0, 0], [1, 1]]
AVG = [[Fraction(sum(P[i][j] for P in CONJ), 4) for j in range(2)] for i in range(2)]
assert AVG == [[Fraction(I[i][j] + R[i][j], 2) for j in range(2)] for i in range(2)]
assert mul(AVG, R) == mul(R, AVG) and mul(AVG, AVG) != AVG
V = (0.7, 0.3)
IMG = [(1, 0), (0, 1), (1, 0), (0, 1)]
KER = [(1, 1), (1, -1), (1, 1), (1, -1)]
for P, im, ker in zip(CONJ, IMG, KER):
    assert app(P, ker) == (0, 0) and app(P, im) == im
AV = tuple(float(x) for x in app(AVG, V))
assert abs(AV[0] - 0.2) < 1e-12 and abs(AV[1] - 0.5) < 1e-12

ALT = ("Five small panels in a row. The first four show the conjugates of the projection pi by R to the power 0, 1, 2 "
       "and 3. Each has an image line, the x-axis or the y-axis, a dashed kernel line at 45 degrees, a vector v and its "
       "image, joined by a dotted segment parallel to the kernel. The fifth panel shows the average, which turns v "
       "through 45 degrees and shrinks it, and is not a projection.")

TITLES = [r"\pi", r"R\pi R^{-1}", r"R^2\pi R^{-2}", r"R^3\pi R^{-3}", r"\bar{\pi} = \tfrac{1}{2}(I + R)"]


@figure("a8-msk-average", size=(FULL, 1.6), alt=ALT)
def average(c):
    h = 1.05
    for k in range(5):
        cx = 2.75 * k
        c.segment((cx - h, 0), (cx + h, 0), color="light", width=0.5)
        c.segment((cx, -h), (cx, h), color="light", width=0.5)
        p = (cx + V[0], V[1])
        c.label((cx, h + 0.45), TITLES[k], pos="center", size="footnotesize")
        if k < 4:
            im, ker = IMG[k], KER[k]
            c.segment((cx - h * im[0], -h * im[1]), (cx + h * im[0], h * im[1]), color="series1", width=1.2)
            c.segment((cx - 0.8 * ker[0], -0.8 * ker[1]), (cx + 0.8 * ker[0], 0.8 * ker[1]), color="series2",
                      width=0.9, dash="dashed")
            w = app(CONJ[k], V)
            q = (cx + w[0], w[1])
            c.segment(p, q, color="muted", width=0.5, dash="dotted")
            c.arrow((cx, 0), q, color="series1", width=0.9)
        else:
            q = (cx + AV[0], AV[1])
            c.arrow((cx, 0), q, color="series1", width=0.9)
            c.arc((cx, 0), 0.35, 23.2, 68.2, color="muted", width=0.5)
        c.arrow((cx, 0), p, color="ink", width=0.9)
        c.label(p, "v", pos="right", size="scriptsize")
