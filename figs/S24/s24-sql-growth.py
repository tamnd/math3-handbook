"""S24, Chapter 8, fig:sql-growth (04-sql-growth.md).

The ladder of growth, on a logarithmic scale: the heights are log10 of log2(n), n, n^2, 2^n and n! for n = 1, ...,
20 (log2(n) from n = 2). Each sequence tends to infinity, and each one is left behind by the next: at n = 20,
log2(20) = 4.3, 20^2 = 400, 2^20 = 1 048 576 and 20! = 2.4 * 10^18.
"""
import math

from mhb.figlib import WIDE, figure

ROWS = (("\\log_2 n", lambda n: math.log2(n)), ("n", lambda n: n), ("n^2", lambda n: n * n),
        ("2^n", lambda n: 2.0 ** n), ("n!", lambda n: float(math.factorial(n))))
assert math.factorial(20) == 2432902008176640000 and 2 ** 20 == 1048576
assert all(ROWS[k][1](20) < ROWS[k + 1][1](20) for k in range(4))

ALT = ("Axes with n from 0 to 20 and a logarithmic height axis from 1 to 10 to the power 19. Five rows of dots joined "
       "by thin lines: log2 n lowest and nearly flat, then n, then n squared, then 2 to the n rising along a straight "
       "line, and n factorial highest, curving upwards. Each row is labelled at its right end.")


@figure("s24-sql-growth", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def growth(c):
    c.axes(0, 21, -2, 19.5, xlabel="", ylabel="", xticks=[5, 10, 15, 20], yticks=[0, 3, 6, 9, 12, 15, 18],
           yticklabels=["1", "10^3", "10^6", "10^9", "10^{12}", "10^{15}", "10^{18}"], over=1.0, zero="", origin=(0, -2))
    for k, (name, f) in enumerate(ROWS):
        pts = [(n, math.log10(f(n))) for n in range(2 if k == 0 else 1, 21)]
        col = "accent" if k in (3, 4) else "ink"
        c.path(pts, color=col, width=0.7)
        for p in pts:
            c.point(p, color=col, r=1.1)
        at = pts[12] if k == 0 else pts[-1]
        c.label(at, name, pos="below" if k == 0 else "right", size="footnotesize", color=col)
