"""P3, Chapter 8, fig:ldev-types. Types of length n = 20 on three letters, with mu = (0.5, 0.3, 0.2).

Panel (a) draws the 231 types as points of the triangle, with the point nu at nu_1 V_1 + nu_2 V_2 + nu_3 V_3 for the
corners V_1 = (0, 0), V_2 = (1, 0) and V_3 = (1/2, sqrt(3)/2), and the curves H(nu | mu) = 0.05, 0.2 and 0.5. Each
curve is found by bisection along 360 rays from mu; a ray contributes a point only if H reaches the level inside the
triangle. Panel (b) draws (1/n) log P(L_n = nu), from the multinomial law, against -H(nu | mu), with the lines
y = -H and y = -H - 3 log(21)/20 of the bounds of the method of types; the program checks that all points lie between.
"""

import math

from mhb.figlib import FULL, figure

N = 20
MU = (0.5, 0.3, 0.2)
S3 = math.sqrt(3) / 2


def xy(nu):
    return (nu[1] + nu[2] / 2, nu[2] * S3)


def rel(nu):
    return sum(v * math.log(v / m) for v, m in zip(nu, MU) if v > 0)


TYPES = [(i / N, j / N, (N - i - j) / N) for i in range(N + 1) for j in range(N + 1 - i)]
assert len(TYPES) == 231


def logprob(nu):
    ks = [round(v * N) for v in nu]
    return (math.lgamma(N + 1) - sum(math.lgamma(k + 1) for k in ks)
            + sum(k * math.log(m) for k, m in zip(ks, MU))) / N


GAP = 3 * math.log(N + 1) / N
PTS = [(-rel(nu), logprob(nu)) for nu in TYPES]
assert all(-h - GAP - 1e-12 <= y <= -h + 1e-12 for h, y in ((-x, y) for x, y in PTS))
assert abs(GAP - 0.45668) < 1e-5


def contour(c):
    runs, run = [], []
    for i in range(361):
        phi = 2 * math.pi * i / 360
        d = (math.cos(phi), math.sin(phi))
        # direction in the plane of the triangle, turned into a change of nu with sum 0
        dnu = (-d[0] - d[1] / (2 * S3), d[0] - d[1] / (2 * S3), d[1] / S3)
        tmax = min((-m / v for m, v in zip(MU, dnu) if v < 0), default=10)
        edge = [m + tmax * v for m, v in zip(MU, dnu)]
        if rel([max(e, 0) for e in edge]) < c:
            if run:
                runs.append(run)
            run = []
            continue
        lo, hi = 0.0, tmax
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if rel([m + mid * v for m, v in zip(MU, dnu)]) < c else (lo, mid)
        run.append(xy([m + lo * v for m, v in zip(MU, dnu)]))
    runs.append(run)
    if len(runs) > 1 and runs[0] and runs[-1] and runs[0][0] == runs[-1][-1]:
        runs[0] = runs.pop() + runs[0]
    return [r for r in runs if len(r) > 1]


LEVELS = ((0.05, "series1"), (0.2, "series2"), (0.5, "series3"))
CURVES = {c: contour(c) for c, _ in LEVELS}
assert len(CURVES[0.05]) == 1 and len(CURVES[0.2]) == 1 and len(CURVES[0.5]) >= 1

ALT = ("Two panels. (a) A triangle filled with a regular grid of 231 dots, with three nested curves around a cross "
       "at mu; the outer curve meets the lower edge of the triangle, and a short piece of it cuts off the corner 1. "
       "(b) The 231 points lie in a band between two parallel lines of slope 1; the band is about 0.46 high.")


@figure("p3-ldev-types", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def types(a, b):
    a.view(-0.38, 1.38, -0.12, 0.98)
    a.path([(0, 0), (1, 0), (0.5, S3)], color="muted", width=0.6, closed=True)
    for nu in TYPES:
        a.point(xy(nu), color="ink", r=0.8)
    for c, col in LEVELS:
        for run in CURVES[c]:
            a.curve(run, color=col, width=0.9)
    m = xy(MU)
    a.segment((m[0] - 0.03, m[1] - 0.03), (m[0] + 0.03, m[1] + 0.03), color="ink", width=1.0)
    a.segment((m[0] - 0.03, m[1] + 0.03), (m[0] + 0.03, m[1] - 0.03), color="ink", width=1.0)
    a.label((0, 0), "1", pos="below left", size="footnotesize")
    a.label((1, 0), "2", pos="below right", size="footnotesize")
    a.label((0.5, S3), "3", pos="above", size="footnotesize")
    for (c, col), y in zip(LEVELS, (0.75, 0.65, 0.55)):
        a.label((1.05, y), f"{c}", pos="right", size="footnotesize", color=col)
    a.caption = r"the types in the triangle"
    b.axes(-1.7, 0.05, -2.15, 0.05, xlabel=r"-H", ylabel="", xticks=[-1.5, -1, -0.5], yticks=[-2, -1.5, -1, -0.5],
           origin=(-1.7, -2.15), over=0.0)
    b.function(lambda x: x, -1.65, 0, n=2, color="series1", width=0.8)
    b.function(lambda x: x - GAP, -1.65 + GAP, 0, n=2, color="series2", width=0.8)
    for p in PTS:
        b.point(p, color="ink", r=0.9)
    b.label((-0.2, -0.2), r"y = -H", pos="above left", size="footnotesize", color="series1")
    b.label((-0.2, -0.2 - GAP), r"y = -H - \tfrac{3\log 21}{20}", pos="below right", size="footnotesize",
            color="series2")
    b.caption = r"$\frac1n \log \mathbb{P}(L_n = \nu)$ against $-H$"
