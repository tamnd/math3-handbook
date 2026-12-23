"""G12, Chapter 12, fig:mahl-dani.

The length of a shortest vector of g_t Lambda_alpha for 0 <= t <= 10, for the golden number, pi and 2/7.

The program reduces the basis for each t, checks the lower bound 0.8740 for the golden number, the values 0.3520 and
0.0825 for the fractions 22/7 and 355/113, and the values for 2/7 that the text prints.
"""

import math

from mhb.figlib import FULL, figure

PHI = (1 + math.sqrt(5)) / 2


def ell(alpha, t):
    a = math.exp(t)
    v, w = (a, 0.0), (a * alpha, 1 / a)
    while True:
        if math.hypot(*w) < math.hypot(*v):
            v, w = w, v
        m = round((v[0] * w[0] + v[1] * w[1]) / (v[0] ** 2 + v[1] ** 2))
        u = (w[0] - m * v[0], w[1] - m * v[1])
        if m == 0 or math.hypot(*u) >= math.hypot(*w):
            return math.hypot(*v)
        w = u


TS = [i / 100 for i in range(1001)]
ROWS = [[ell(a, t) for t in TS] for a in (PHI, math.pi, 2 / 7)]
LOW = math.sqrt(2) / PHI
assert min(ROWS[0]) >= LOW - 1e-9 and abs(ell(PHI, math.log(PHI)) - LOW) < 1e-9 and abs(LOW - 0.8740) < 5e-5
T1, T2 = (math.log(q / abs(q * math.pi - p)) / 2 for p, q in ((22, 7), (355, 113)))
assert abs(ell(math.pi, T1) - 0.3520) < 5e-5 and abs(ell(math.pi, T2) - 0.0825) < 5e-5
assert abs(T1 - 3.34) < 5e-3 and abs(T2 - 7.57) < 5e-3
for t, want in enumerate((1, 0.8594, 0.9473, 0.3485, 0.1282)):
    assert abs(ell(2 / 7, t) - want) < 5e-5
ALT = ("Three curves over the time from 0 to 10. For the golden number the curve swings between 0.87 and 1.06. For pi it has "
       "two sharp minima, a low one near 7.6. For 2/7 it falls to 0 after the time 2.")


@figure("g12-mahl-dani", size=(FULL, 3.3), alt=ALT)
def picture(c):
    X, Y, D = 1.0, 1.25, 1.75
    for i, (row, name) in enumerate(zip(ROWS, (r"\varphi", r"\pi", r"\tfrac27"))):
        b = -D * i
        c.path([(0, b), (10 * X, b)], color="ink", width=0.7, layer=1)
        c.path([(0, b), (0, b + 1.15 * Y)], color="ink", width=0.7, layer=1)
        c.path([(0, b + Y), (10 * X, b + Y)], color="light", width=0.5, layer=0)
        c.label((0, b + Y), "1", pos="left", gap=4, size="footnotesize")
        c.label((0, b), "0", pos="left", gap=4, size="footnotesize")
        c.curve([(X * t, b + Y * y) for t, y in zip(TS, row)], width=1.5, layer=3)
        c.label((10 * X, b + 0.55 * Y), rf"\alpha = {name}", pos="right", gap=6, box=(1.1, 0.5))
    c.path([(0, Y * LOW), (10 * X, Y * LOW)], color="ink", width=0.8, dash="dashed", layer=2)
    c.label((X * T1, -D + Y * 0.352), r"\tfrac{22}{7}", pos="below", gap=3, size="footnotesize", box=(0.4, 0.45))
    c.label((X * T2, -D + Y * 0.0825), r"\tfrac{355}{113}", pos="right", gap=9, size="footnotesize", box=(0.6, 0.45))
    for k in (0, 2, 4, 6, 8, 10):
        c.path([(X * k, -2 * D), (X * k, -2 * D - 0.07)], color="ink", width=0.7)
        c.label((X * k, -2 * D), str(k), pos="below", gap=5, size="footnotesize")
    c.label((9 * X, -2 * D), "t", pos="below", gap=5)
