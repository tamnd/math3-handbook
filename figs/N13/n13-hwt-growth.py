"""N13, Chapter 9, fig:hwt-growth. The norm of M_d on L^2(|x|^a) for functions that are constant on [2^(-j-1), 2^(-j)).

The unknown is g(j) = f(j) sqrt(w(I_j)) for 0 <= j < 1500. M_d f is replaced by the linear operator of the best dyadic intervals, and
one step of the power method follows, so the quotient grows from step to step. The program checks that the result is at most
four times the dyadic characteristic 1/(1 - a^2), and for a > 0 that it is close to 1/(2 - 2^((a+1)/2)).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

J = 1500


def norm(a, steps=60):
    q, u, best = 2 ** ((a - 1) / 2), 2 ** (-(1 + a) / 2), 0.0
    for start in (np.sin(np.pi * (np.arange(J) + 1) / (J + 1)), np.eye(1, J)[0]):
        g = start
        for _ in range(steps):
            g = (g / np.linalg.norm(g)).tolist()
            mean, m = [0.0] * J, 0.0
            for j in range(J - 1, -1, -1):
                m = g[j] / 2 + q * m
                mean[j] = m
            out, new, load, run, at, fac = [0.0] * J, [0.0] * J, [0.0] * J, 0.0, -1, 1.0
            for j in range(J):
                run, fac = run * u, fac * u
                if mean[j] >= run:
                    run, at, fac = mean[j], j, 1.0
                if g[j] > run:
                    out[j] = g[j]
                    new[j] += g[j]
                else:
                    out[j] = run
                    load[at] += run * fac
            best, s = max(best, math.sqrt(sum(x * x for x in out))), 0.0
            for j in range(J):
                s = s * q + load[j]
                new[j] += s / 2
            g = np.array(new)
    return best


A = (0.2, 0.5, 0.7, 0.8, 0.9, 0.95)
CHAR = [1 / (1 - a * a) for a in A]
UP, DOWN = [norm(a) for a in A], [norm(-a) for a in A]
print(" ".join(f"{x:.3f}" for x in UP + DOWN))
for a, c, x, y in zip(A, CHAR, UP, DOWN):
    assert max(x, y) <= 4 * c and abs(x * (2 - 2 ** ((a + 1) / 2)) - 1) < 0.01
    # the product of the means over [r, 1] is at most that over [0, 1]
    for r in np.linspace(0.5, 0.999, 200):
        p = (1 - r ** (1 + a)) * (1 - r ** (1 - a)) / ((1 - a * a) * (1 - r) ** 2)
        assert p <= c

ALT = ("A plane with logarithmic axes. The characteristic runs from 1 to 12 and the norm from 1 to 50. Full points "
       "for a from 0.2 to 0.95 rise along a line of slope 1, below the dashed line of the upper bound. Hollow points "
       "for a from -0.2 to -0.95 first fall a little and then rise with about half of this slope.")


@figure("n13-hwt-growth", size=(FULL * 0.78, 2.6), aspect="auto", alt=ALT)
def growth(c):
    L = math.log10
    c.axes(0, L(12), 0, L(50), xlabel=r"[w]_{A_2}", ylabel="", xticks=[L(x) for x in (2, 5, 10)], xticklabels=["2", "5", "10"],
           yticks=[L(x) for x in (2, 5, 10, 20, 50)], yticklabels=["2", "5", "10", "20", "50"], origin=(0, 0), zero="1", over=0.06)
    c.path([(0, L(4)), (L(12), L(48))], color="muted", width=0.9, dash="dashed")
    c.label((L(4), L(16)), r"4 [w]_{A_2}", pos="above left", size="scriptsize", gap=3)
    c.path([(L(x), L(y)) for x, y in zip(CHAR, UP)], color="accent", width=1.0)
    c.path([(L(x), L(y)) for x, y in zip(CHAR, DOWN)], color="ink", width=0.8)
    for x, y, z in zip(CHAR, UP, DOWN):
        c.point((L(x), L(y)), color="accent")
        c.point((L(x), L(z)), hollow=True)
    c.label((L(CHAR[3]), L(UP[3])), "a > 0", pos="below right", size="scriptsize", gap=4)
    c.label((L(CHAR[3]), L(DOWN[3])), "a < 0", pos="below right", size="scriptsize", gap=4)
