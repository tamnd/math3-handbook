"""D15, Chapter 9, fig:mcmc-ising. One step of the heat bath on P_6 with r = 2, applied to two ordered states.

With r = 2 the chance of the spin +1 at a vertex whose neighbours have the spin sum s is r^s/(r^s + 1); on a path
s is in {-2, ..., 2}, and 30 times these chances are 6, 10, 15, 20, 24. The program checks this in exact fractions.
It takes sigma with +1 at the vertices 1 and 4 and tau with +1 at 1, 2, 4 and 6 (the run TestNumbersIsingFigure),
checks sigma <= tau, applies the input (vertex 3, K = 20), and checks that sigma keeps -1 at 3 (K >= 15), that tau
gets +1 at 3 (K < 24), and that the order holds after the step.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

R, N, D = 2, 6, 30
CUT = {s: D * F(R) ** s / (F(R) ** s + 1) for s in range(-2, 3)}
assert [CUT[s] for s in range(-2, 3)] == [6, 10, 15, 20, 24]


def step(x, v, k):
    """The heat bath move (v, K) on a spin vector x of the path 1, ..., N (a dict)."""
    s = sum(x[w] for w in (v - 1, v + 1) if w in x)
    y = dict(x)
    y[v] = 1 if k < CUT[s] else -1
    return y


SIGMA = {v: (1 if v in (1, 4) else -1) for v in range(1, N + 1)}
TAU = {v: (1 if v in (1, 2, 4, 6) else -1) for v in range(1, N + 1)}
assert all(SIGMA[v] <= TAU[v] for v in SIGMA)
S2, T2 = step(SIGMA, 3, 20), step(TAU, 3, 20)
assert S2 == SIGMA and T2[3] == 1 and all(T2[v] == TAU[v] for v in TAU if v != 3)
assert all(S2[v] <= T2[v] for v in S2)

ALT = ("Two copies of the path with six vertices, before the step on the left and after it on the right, with an "
       "arrow between them labelled v = 3, K = 20. The upper path is tau, with the spins + + - + - + before the step "
       "and + + + + - + after it: the vertex 3 turns to +, and it is marked in colour. The text K < 24 stands near "
       "the arrow on the level of tau. The lower path is sigma, with the spins + - - + - - both before and after the "
       "step, and the text K < 15 stands near the arrow on its level. The vertices are numbered 1 to 6 under the "
       "paths.")


def row(c, x0, y, spins, mark=None):
    for v in range(1, N):
        c.segment((x0 + v - 1, y), (x0 + v, y), color="muted", width=style.CTRL)
    for v in range(1, N + 1):
        hot = v == mark
        c.point((x0 + v - 1, y), r=2.4 if hot else 2.0, color="series1" if hot else "ink")
        c.label((x0 + v - 1, y), "+" if spins[v] > 0 else "-", pos="above", size="footnotesize", gap=4.0,
                color="series1" if hot else "ink")


@figure("d15-mcmc-ising", size=(0.85 * FULL, 1.5), aspect="auto", alt=ALT)
def draw(c):
    up, lo, right = 1.0, 0.0, 8.0
    row(c, 0.0, up, TAU)
    row(c, 0.0, lo, SIGMA)
    row(c, right, up, T2, mark=3)
    row(c, right, lo, S2)
    c.label((-0.7, up), r"\tau", pos="left", size="footnotesize")
    c.label((-0.7, lo), r"\sigma", pos="left", size="footnotesize")
    for x0 in (0.0, right):
        for v in range(1, N + 1):
            c.label((x0 + v - 1, lo), str(v), pos="below", size="footnotesize", gap=4.0, color="muted")
    c.arrow((5.6, 0.5), (7.4, 0.5), color="ink", width=style.CURVE)
    c.label((6.5, 0.5), r"v = 3,\ K = 20", pos="above", size="footnotesize", gap=3.0)
    c.label((6.5, up), r"K < 24", pos="above", size="footnotesize", gap=3.0)
    c.label((6.5, lo), r"K < 15", pos="below", size="footnotesize", gap=3.0)
