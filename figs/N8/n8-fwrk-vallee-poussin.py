"""N8, Chapter 4, fig:fwrk-vallee-poussin. The de la Vallee Poussin kernel T_5 with F_5 and D_5.

T_N = 2 F_{2N+1} - F_N. With the closed forms D_N(t) = sin((N + 1/2) t)/sin(t/2) and
F_N(t) = sin^2((N + 1) t/2)/((N + 1) sin^2(t/2)), the program checks on a grid that T_5, F_5 and D_5 agree with the sums
of their coefficients: by eq:fwrk-vallee-poussin those of T_5 are 1 for |n| <= 6, 2 - |n|/6 for 6 <= |n| <= 12 and 0
beyond, those of F_5 are 1 - |n|/6 for |n| <= 5, and those of D_5 are 1 for |n| <= 5. The peaks are T_5(0) = 18,
F_5(0) = 6 and D_5(0) = 11.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PI = math.pi


def D(N, t):
    return 2 * N + 1 if abs(t) < 1e-12 else math.sin((N + 0.5) * t) / math.sin(t / 2)


def F(N, t):
    return N + 1 if abs(t) < 1e-12 else math.sin((N + 1) * t / 2) ** 2 / ((N + 1) * math.sin(t / 2) ** 2)


def T(N, t):
    return 2 * F(2 * N + 1, t) - F(N, t)


def cT(n):
    n = abs(n)
    return 1.0 if n <= 6 else max(0.0, 2 - n / 6)


def cF(n):
    return max(0.0, 1 - abs(n) / 6)


def cD(n):
    return 1.0 if abs(n) <= 5 else 0.0


for t in np.linspace(-PI, PI, 201):
    for kernel, coef in ((lambda x: T(5, x), cT), (lambda x: F(5, x), cF), (lambda x: D(5, x), cD)):
        assert abs(kernel(t) - sum(coef(n) * math.cos(n * t) for n in range(-13, 14))) < 1e-9
assert (T(5, 0), F(5, 0), D(5, 0)) == (18, 6, 11)
assert cT(12) == 0 and cT(6) == 1 and abs(cT(9) - 0.5) < 1e-12

KS = ((lambda x: T(5, x), cT, "series1", "solid"), (lambda x: F(5, x), cF, "series2", "dashed"),
      (lambda x: D(5, x), cD, "series3", "dotted"))

ALT = ("Two panels. Left: on the interval from -pi to pi, three kernels peaked at 0: T_5 with peak 18, which dips "
       "below 0 near its peak and then flattens; the positive F_5 with peak 6; and D_5 with peak 11, which "
       "oscillates. Right: their coefficients for n from -13 to 13: those of T_5 form a flat top at height 1 for "
       "|n| up to 6 with straight sides down to 0 at |n| = 12; those of F_5 a tent down to 0 at |n| = 6; those of D_5 "
       "a box of height 1 for |n| up to 5.")


@figure("n8-fwrk-vallee-poussin", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def vallee_poussin(left, right):
    left.axes(-PI - 0.1, PI + 0.4, -3.5, 19, xlabel="t", ylabel="", xticks=[-PI, 0, PI],
              xticklabels=[r"-\pi", "0", r"\pi"], yticks=[0, 6, 11, 18], over=0.3, zero="", origin=(-PI - 0.1, -3.5))
    left.path([(-PI - 0.1, 0), (PI + 0.4, 0)], color="muted", width=0.35)
    for y in (6, 11, 18):                       # from the axis to the three peaks
        left.path([(-PI - 0.1, y), (0, y)], color="muted", width=0.35)
    for k, _, col, dash in KS:
        left.function(k, -PI, PI, n=1200, color=col, width=0.9 if dash == "solid" else 0.8, dash=dash)
    left.label((0.18, 15), "T_5", pos="right", size="scriptsize", color="series1", gap=3)
    left.label((0.5, F(5, 0.5)), "F_5", pos="right", size="scriptsize", color="series2", gap=4)
    left.label((-0.32, D(5, -0.32)), "D_5", pos="left", size="scriptsize", color="series3", gap=4)
    left.caption = r"$T_5$, $F_5$ and $D_5$"
    right.axes(-13.5, 13.5, 0, 1.2, xlabel="n", ylabel="", xticks=[-12, -6, 0, 6, 12], yticks=[1], over=0.8,
               zero="", origin=(-13.5, 0))
    for _, coef, col, dash in KS:
        right.polyline([(n, coef(n)) for n in range(-13, 14)], color=col, width=0.6, dash=dash)
        for n in range(-13, 14):
            right.point((n, coef(n)), r=1.0, color=col)
    right.caption = r"$\hat T_5(n)$, $\hat F_5(n)$ and $\hat D_5(n)$"
