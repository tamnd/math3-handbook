"""N8, Chapter 6, fig:plch-hermite. The normalized Hermite functions e_0, ..., e_4.

e_n = h_n / ||h_n||, h_n(x) = H_n(sqrt(2 pi) x) exp(-pi x^2), computed by the recurrence of alg:plch-hermite and
checked against the polynomials H_0, ..., H_4. The program checks the values e_0(0) = 1.1892, e_2(0) = -0.8409 and
e_4(0) = 0.7282, that e_n has n sign changes on [-3, 3], and that e_n has the parity of n.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
POLY = [[1], [0, 2], [-2, 0, 4], [0, -12, 0, 8], [12, 0, -48, 0, 16]]


def herm(n, x):
    y = math.sqrt(2 * PI) * x
    prev, cur = 0.0, math.exp(-y * y / 2)
    out = []
    for k in range(n):
        out.append(2 ** 0.25 * cur)
        prev, cur = cur, math.sqrt(2 / (k + 1)) * y * cur - math.sqrt(k / (k + 1)) * prev
    return out


def e(n, x):
    return herm(n + 1, x)[n]


for n in range(5):
    for x in (-1.3, 0.2, 0.7):
        y = math.sqrt(2 * PI) * x
        h = sum(c * y ** j for j, c in enumerate(POLY[n])) * math.exp(-PI * x * x)
        assert abs(e(n, x) - h / math.sqrt(2 ** (n - 0.5) * math.factorial(n))) < 1e-12
    assert all(abs(e(n, -x) - (-1) ** n * e(n, x)) < 1e-12 for x in (0.3, 1.1, 2.0))
    vals = [e(n, -3 + 6 * i / 6000) for i in range(6001)]
    assert sum(1 for a, b in zip(vals, vals[1:]) if a * b < 0 or (b == 0 and a != 0)) == n
assert [round(e(n, 0), 4) for n in (0, 2, 4)] == [1.1892, -0.8409, 0.7282]

ALT = ("Two panels on the interval from -3 to 3. Left: the even Hermite functions e_0, e_2, e_4, with the values "
       "1.1892, -0.8409 and 0.7282 at 0, and 0, 2 and 4 zeros. Right: the odd ones e_1 and e_3, with 1 and 3 zeros. "
       "All of them decay fast outside the interval from -2 to 2.")


@figure("n8-plch-hermite", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def hermite(left, right):
    for c, ns in ((left, (0, 2, 4)), (right, (1, 3))):
        c.axes(-3, 3, -1.3, 1.4, xlabel="x", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[-1, 1], over=0.2,
               origin=(-3, 0), bare=("x0", "x-1") if c is right else ())
        for i, n in enumerate(ns):
            col = f"series{n + 1}"
            c.function(lambda x, n=n: e(n, x), -3, 3, n=400, color=col, width=0.9,
                       dash=["solid", "dashed", "dotted", "dash dot", "densely dashed"][n])
    for n in (0, 2, 4):
        left.point((0, e(n, 0)), color=f"series{n + 1}", r=1.3)
    left.label((0.0, e(0, 0)), "e_0", pos="above right", size="scriptsize", color="series1", gap=3)
    left.label((0.0, e(2, 0)), "e_2", pos="below right", size="scriptsize", color="series3", gap=3)
    left.label((-0.97, e(4, -0.97)), "e_4", pos="above left", size="scriptsize", color="series5", gap=3)
    right.label((0.45, e(1, 0.45)), "e_1", pos="above right", size="scriptsize", color="series2", gap=3)
    right.label((-0.85, e(3, -0.85)), "e_3", pos="below left", size="scriptsize", color="series4", gap=3)
    left.caption = r"even $n$"
    right.caption = r"odd $n$"
