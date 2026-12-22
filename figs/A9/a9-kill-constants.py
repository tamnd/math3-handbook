"""A9, Chapter 4, fig:kill-constants. The constants c with kappa = c tr(xy) on sl_n, so_n and sp_2n.

The program finds each constant for n = 2, ..., 6 from the eigenvalues of ad x for one diagonal x (over C for so_n),
and checks it against 2n, n - 2 and 2n + 2. In so_n the element x has the eigenvalues 1, -1 and 0 on C^n.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

NS = [2, 3, 4, 5, 6]


def constant(eigs, trace_square):
    c = Fraction(sum(t * t for t in eigs), trace_square)
    assert c.denominator == 1
    return int(c)


def sl(n):
    a = [1, -1] + [0] * (n - 2)
    return constant([p - q for p in a for q in a], 2)


def so(n):   # so_n is the exterior square of C^n: sums of two eigenvalues in different places
    a = [1, -1] + [0] * (n - 2)
    return constant([a[i] + a[j] for i in range(n) for j in range(i + 1, n)], 2)


def sp(n):   # sp_2n is the symmetric square of C^2n
    a = [1, -1] + [0] * (2 * n - 2)
    return constant([a[i] + a[j] for i in range(2 * n) for j in range(i, 2 * n)], 2)


ROWS = [(r"\mathfrak{sp}_{2n}", [sp(n) for n in NS], "ink", "above", False),
        (r"\mathfrak{sl}_n", [sl(n) for n in NS], "accent", "below", False),
        (r"\mathfrak{so}_n", [so(n) for n in NS], "ink", "above", True)]
assert ROWS[0][1] == [2 * n + 2 for n in NS]
assert ROWS[1][1] == [2 * n for n in NS]
assert ROWS[2][1] == [n - 2 for n in NS]

ALT = ("Points over n = 2, 3, 4, 5, 6 on three lines. For sp_2n the constants are 6, 8, 10, 12, 14. For sl_n they are 4, "
       "6, 8, 10, 12. For so_n they are 0, 1, 2, 3, 4. Each constant is written next to its point.")
X, Y = 0.75, 0.14


@figure("a9-kill-constants", size=(FULL, 2.6), alt=ALT)
def constants(c):
    c.arrow((1.5 * X, 0), (6.5 * X, 0), color="muted", width=0.5)
    c.label((6.5 * X, 0), "n", pos="right", size="footnotesize")
    for n in NS:
        c.segment((n * X, -0.03), (n * X, 0.03), color="muted", width=0.5)
        c.label((n * X, -0.05), str(n), pos="below", size="footnotesize")
    for name, vals, color, pos, hollow in ROWS:
        pts = [(n * X, v * Y) for n, v in zip(NS, vals)]
        c.polyline(pts, color=color, width=0.5, dash="dashed")
        for p, v in zip(pts, vals):
            c.point(p, color=color, hollow=hollow)
            c.label(p, str(v), pos=pos, color=color, size="footnotesize", gap=4)
        c.label((pts[-1][0] + 0.12, pts[-1][1]), name, pos="right", color=color, size="footnotesize")
