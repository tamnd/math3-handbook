"""N1, Chapter 3, fig:cpl-limsup-liminf. The supremum and the infimum of the tails.

The sequence a_n = (-1)^n (1 + 1/n) for n = 1 to 24 (points). The upper steps are S_n = sup{a_k : k >= n}, the
lower steps I_n = inf{a_k : k >= n}. Since the tail from n + 1 is part of the tail from n, the upper steps fall and
the lower steps rise. They tend to limsup a_n = 1 and liminf a_n = -1 (dashed lines). The method: the program
computes S_n and I_n from the formulas S_n = 1 + 1/m for the least even m >= n and I_n = -(1 + 1/m) for the least
odd m >= n, and checks them against the maximum and the minimum of the terms from n to n + 400.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style


def a(n):
    return (-1) ** n * (1 + Fraction(1, n))


def S(n):
    m = n if n % 2 == 0 else n + 1
    return 1 + Fraction(1, m)


def I(n):
    m = n if n % 2 == 1 else n + 1
    return -(1 + Fraction(1, m))


assert all(S(n) == max(a(k) for k in range(n, n + 401)) for n in range(1, 60))
assert all(I(n) == min(a(k) for k in range(n, n + 401)) for n in range(1, 60))
assert all(S(n + 1) <= S(n) and I(n + 1) >= I(n) for n in range(1, 200))
NMAX = 24

ALT = ("A plot over n = 1 to 24 of points that alternate above and below the axis and close in on heights 1 and "
       "-1. A staircase above the points falls toward a dashed line at 1, marked limsup; a staircase below the "
       "points rises toward a dashed line at -1, marked liminf.")


def steps(f):
    pts = []
    for n in range(1, NMAX + 1):
        pts += [(n - 0.5, float(f(n))), (n + 0.5, float(f(n)))]
    return pts


@figure("n1-limsup-liminf", size=(FULL, 2.4), aspect="auto", alt=ALT)
def limsup(c):
    c.axes(0, NMAX + 0.5, -2.2, 1.8, xlabel="n", ylabel="a_n", xticks=[1, 5, 10, 15, 20], yticks=[-1, 1])
    for y in (1, -1):
        c.segment((0, y), (NMAX + 0.5, y), color="muted", width=style.CTRL, dash="dashed")
    c.path(steps(S), color="accent", width=style.CTRL)
    c.path(steps(I), color="accent", width=style.CTRL)
    for n in range(1, NMAX + 1):
        c.point((n, float(a(n))), r=1.4)
    c.label((NMAX + 0.5, 1), "\\limsup a_n", pos="right", color="muted", size="footnotesize", gap=2)
    c.label((NMAX + 0.5, -1), "\\liminf a_n", pos="right", color="muted", size="footnotesize", gap=2)
    c.label((7.5, float(S(7))), "S_n", pos="above", color="accent", size="footnotesize", gap=2)
    c.label((8.5, float(I(8))), "I_n", pos="below", color="accent", size="footnotesize", gap=2)
