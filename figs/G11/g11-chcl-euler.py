"""G11, Chapter 5, fig:chcl-euler. The Euler characteristic of a smooth hypersurface against its degree.

For a smooth hypersurface X of degree d in CP^n, chi(X) = d * a_{n-1}, where a_{n-1} is the coefficient of h^{n-1} in
(1 + h)^{n+1} (1 + d h)^{-1}, computed modulo h^n. The program computes these coefficients with integers and checks
them against the closed forms d(3 - d) for curves and d(d^2 - 4d + 6) for surfaces, the table 3, 4, 9, 24, 55, 108,
and the value -200 of the quintic threefold. The marked points are the degrees d = n + 1, where c_1(TX) = 0.
"""

from math import comb

from mhb.figlib import FULL, figure


def chi(n, d):
    top = [comb(n + 1, j) for j in range(n)]                  # (1 + h)^{n+1} modulo h^n
    inv = [(-d) ** j for j in range(n)]                       # (1 + d h)^{-1} modulo h^n
    a = [sum(top[i] * inv[j - i] for i in range(j + 1)) for j in range(n)]
    assert a[1 if n > 1 else 0] == (n + 1 - d if n > 1 else 1)  # c_1(TX) = (n + 1 - d) h
    return d * a[n - 1]


DEG = range(1, 7)
CURVES = [chi(2, d) for d in DEG]
SURFACES = [chi(3, d) for d in DEG]
assert CURVES == [d * (3 - d) for d in DEG] == [2, 2, 0, -4, -10, -18]
assert SURFACES == [d * (d * d - 4 * d + 6) for d in DEG] == [3, 4, 9, 24, 55, 108]
assert chi(4, 5) == -200 and chi(1, 4) == 4

DX = 0.8                                                      # distance between two degrees
PANELS = (
    # offset, values, vertical scale, zero level, ticks, marked degree, title
    (0.0, CURVES, 0.13, 2.34, (0, -10), 3, r"\text{(a) curves in } \mathbb{C}P^2"),
    (6.2, SURFACES, 0.024, 0.0, (0, 50, 100), 4, r"\text{(b) surfaces in } \mathbb{C}P^3"),
)

ALT = ("Two plots of the Euler characteristic chi against the degree d from 1 to 6. Panel (a), curves in the "
       "projective plane: the values 2, 2, 0, -4, -10, -18 fall below the axis chi = 0 after d = 3, and the point d = 3 "
       "with chi = 0 is marked. Panel (b), surfaces in projective 3-space: the values 3, 4, 9, 24, 55, 108 grow fast, "
       "and the point d = 4 with chi = 24 is marked. The marked points are the degrees where the first Chern class of "
       "the tangent bundle is zero.")


@figure("g11-chcl-euler", size=(FULL, 2.9), alt=ALT)
def euler(a):
    for x0, vals, k, z, ticks, mark, title in PANELS:
        def y(c):
            return z + k * c

        def x(d):
            return x0 + DX * (d - 1)

        lo, hi = min(vals + [0]), max(vals + [0])
        a.segment((x0 - 0.45, y(lo) - 0.1), (x0 - 0.45, y(hi) + 0.2), color="muted", width=0.5)
        a.segment((x0 - 0.45, y(0)), (x(6) + 0.4, y(0)), color="muted", width=0.5)
        for t in ticks:
            a.segment((x0 - 0.52, y(t)), (x0 - 0.45, y(t)), color="muted", width=0.5)
            a.label((x0 - 0.55, y(t)), str(t), pos="left", color="muted", size="footnotesize")
        a.label((x0 - 0.45, y(hi) + 0.25), r"\chi", pos="above", size="footnotesize")
        pts = [(x(d), y(v)) for d, v in zip(DEG, vals)]
        fine = []
        for i in range(101):
            s = 1 + 5 * i / 100
            v = s * (3 - s) if mark == 3 else s * (s * s - 4 * s + 6)
            fine.append((x(s), y(v)))
        a.curve(fine, color="series1", width=0.8)
        for d, (p, v) in zip(DEG, zip(pts, vals)):
            if d == mark:
                a.point(p, color="series2", r=2.6, hollow=True)
            a.point(p, color="series1", r=1.7)
            side = "above right" if mark == 3 else "above left"
            if mark == 3 and d <= 2:
                side = "above"
            a.label(p, str(v), pos=side, size="footnotesize", gap=3.5)
        for d in DEG:
            a.label((x(d), -0.55), str(d), pos="center", color="muted", size="footnotesize")
        a.label((x(6) + 0.45, -0.55), "d", pos="center", size="footnotesize")
        a.label((x0 + 2.0, 3.25), title, pos="center", size="footnotesize")
