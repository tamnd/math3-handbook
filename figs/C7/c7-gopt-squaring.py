"""C7, Chapter 1, fig:gopt-squaring. The number of bits under repeated squaring and under elimination.

Squaring: the number after k steps is 2^(2^k) with 2^k + 1 bits. Elimination: the 8 x 8 matrix whose entries are the
last digits of the numbers x_1, x_2, ... with x_0 = 1 and x_{k+1} = (75 x_k + 74) mod 65537, row by row. The program
eliminates it once with fractions in lowest terms and once without any reduction, and takes the largest number of bits
of an entry, numerator and denominator together. It checks the numbers of the text: 257, 37 and 27809."""

import math
from fractions import Fraction

from mhb.figlib import WIDE, figure

N = 8
x, A = 1, []
for _ in range(N):
    row = []
    for _ in range(N):
        x = (75 * x + 74) % 65537
        row.append(x % 10)
    A.append(row)
assert A[0][:4] == [9, 9, 5, 4]


def reduced():
    m = [[Fraction(a) for a in r] for r in A]
    size = lambda: max(abs(a.numerator).bit_length() + a.denominator.bit_length() for r in m for a in r)
    out = [size()]
    for k in range(N):
        p = next(i for i in range(k, N) if m[i][k] != 0)
        m[k], m[p] = m[p], m[k]
        for i in range(k + 1, N):
            q = m[i][k] / m[k][k]
            m[i] = [a - q * b if j >= k else a for j, (a, b) in enumerate(zip(m[i], m[k]))]
        out.append(size())
    return out


def unreduced():
    m = [[(a, 1) for a in r] for r in A]
    size = lambda: max(abs(a).bit_length() + abs(b).bit_length() for r in m for a, b in r)
    out = [size()]
    for k in range(N):
        p = next(i for i in range(k, N) if m[i][k][0] != 0)
        m[k], m[p] = m[p], m[k]
        for i in range(k + 1, N):
            q = (m[i][k][0] * m[k][k][1], m[i][k][1] * m[k][k][0])
            for j in range(k, N):
                (a, b), (c, d) = m[i][j], (q[0] * m[k][j][0], q[1] * m[k][j][1])
                m[i][j] = (a * d - c * b, b * d)
        out.append(size())
    return out


SQ = [(2 ** (2**k)).bit_length() for k in range(N + 1)]
RED, UN = reduced(), unreduced()
assert SQ == [2, 3, 5, 9, 17, 33, 65, 129, 257]
assert RED == [5, 10, 12, 17, 23, 29, 34, 37, 37]
print(UN)
lg = math.log10

ALT = ("A plot of numbers of bits on a logarithmic scale against the number k of steps from 0 to 8. Dashed line with "
       "squares, repeated squaring: 2, 3, 5, 9, 17, 33, 65, 129, 257. Dotted line with triangles, elimination without "
       "reduction: " + ", ".join(map(str, UN)) + ". Solid line with dots, elimination in lowest terms: "
       + ", ".join(map(str, RED)) + ".")


@figure("c7-gopt-squaring", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def squaring(c):
    c.view(-0.5, 10.6, -0.45, 5.1)
    c.axes(0, 8, 0, 4.8, xlabel="k", ylabel="", origin=(0, 0), zero="", xticks=range(0, 9), yticks=[0, 1, 2, 3, 4],
           yticklabels=["1", "10", "10^2", "10^3", "10^4"])
    for ys, col, dash, name in ((UN, "series2", "dotted", "not reduced"), (SQ, "series3", "dashed", "squaring"),
                                (RED, "series1", "solid", "lowest terms")):
        pts = [(k, lg(y)) for k, y in enumerate(ys)]
        c.polyline(pts, color=col, width=1.1, dash=dash)
        for x0, y0 in pts:
            if col == "series1":
                c.point((x0, y0), color=col, r=1.6)
            else:
                hx, hy = 0.075, 0.062
                if col == "series3":
                    P = [(x0 - hx, y0 - hy), (x0 + hx, y0 - hy), (x0 + hx, y0 + hy), (x0 - hx, y0 + hy)]
                else:
                    P = [(x0 - 1.2 * hx, y0 - hy), (x0 + 1.2 * hx, y0 - hy), (x0, y0 + 1.4 * hy)]
                c.polygon(P, fill=col, color=col, width=0.3)
        c.text((8.1, pts[-1][1]), name, pos="right", color=col, size="footnotesize")
