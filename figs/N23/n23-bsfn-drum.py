"""N23, Chapter 9, fig:bsfn-drum. The nodal lines of the first six modes of a round drum.

The program finds the zeros j_{n,k} for n <= 4 by bisection and sorts the modes by the frequency.
"""

import math

from mhb.figlib import FULL, figure, tint


def bessel(n, x):
    t, s, m = (x / 2) ** n / math.factorial(n), 0.0, 0
    while m < 60:
        s += t
        m += 1
        t *= -x * x / 4 / (m * (n + m))
    return s


def zeros(n, count):
    out, x = [], 0.05
    while len(out) < count:
        if bessel(n, x) * bessel(n, x + 0.05) < 0:
            a, b = x, x + 0.05
            for _ in range(60):
                c = (a + b) / 2
                a, b = (a, c) if bessel(n, a) * bessel(n, c) <= 0 else (c, b)
            out.append((a + b) / 2)
        x += 0.05
    return out


Z = {n: zeros(n, 3) for n in range(6)}
MODES = sorted((Z[n][k], n, k + 1) for n in Z for k in range(3))[:6]
LOW = MODES[0][0]
assert [(n, k) for _, n, k in MODES] == [(0, 1), (1, 1), (2, 1), (0, 2), (3, 1), (1, 2)]
assert [round(z / LOW, 3) for z, _, _ in MODES] == [1, 1.593, 2.136, 2.295, 2.653, 2.917]

ALT = ("Six discs in two rows, each with its nodal lines dashed and two shades for the two signs. Mode (0, 1) has no line, "
       "(1, 1) has one diameter, (2, 1) has two diameters, (0, 2) has one circle, (3, 1) has three diameters, and (1, 2) "
       "has one diameter and one circle. The numbers below are 1, 1.593, 2.136, 2.295, 2.653 and 2.917.")


@figure("n23-bsfn-drum", size=(FULL * 0.88, 3.55), alt=ALT)
def drum(c):
    c.view(-1.1, 7.1, -4.35, 1.1)
    for i, (z, n, k) in enumerate(MODES):
        x0, y0 = 3 * (i % 3), -2.75 * (i // 3)
        radii = [0.0] + [Z[n][m] / z for m in range(k)]
        cuts = [math.pi * (2 * m + 1) / (2 * n) for m in range(2 * n + 1)] if n else [0.0, 2 * math.pi]

        def arc(r, a, b):
            return [(x0 + r * math.cos(a + (b - a) * j / 48), y0 + r * math.sin(a + (b - a) * j / 48)) for j in range(49)]

        for m, (r0, r1) in enumerate(zip(radii, radii[1:])):
            for s, (a, b) in enumerate(zip(cuts, cuts[1:])):
                plus = bessel(n, z * (r0 + r1) / 2) * math.cos(n * (a + b) / 2) > 0
                pts = arc(r1, a, b) + (arc(r0, b, a) if r0 else ([(x0, y0)] if n else []))
                c.path(pts, color=None, closed=True, fill=tint("series1" if plus else "series2", 0.72), layer=1)
        for r in radii[1:-1]:
            c.circle((x0, y0), r, color="ink", width=0.9, dash="dashed")
        for a in cuts[:n] if n else []:
            c.segment((x0 - math.cos(a), y0 - math.sin(a)), (x0 + math.cos(a), y0 + math.sin(a)), color="ink", width=0.9,
                      dash="dashed")
        c.circle((x0, y0), 1, color="ink", width=1.2)
        c.label((x0, y0 - 1.0), rf"({n}, {k}) \qquad {z / LOW:.3f}" if i else r"(0, 1) \qquad 1", pos="below",
                size="footnotesize", gap=5)
