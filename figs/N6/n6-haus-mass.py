"""N6, Chapter 13, fig:haus-mass. The Cantor measure of small sets, against the mass distribution bound.

The Cantor function c is computed at the points i/3^12 from the ternary digits of i: the digits are read until the
first digit 1, a digit 2 gives a binary digit 1, and a 1 ends the expansion with a binary 1. The Cantor measure mu_c
of an interval [x, x + h] is c(x + h) - c(x). Left: the graph of c, an interval U = [0.6, 0.8] on the x-axis, and
its measure c(0.8) - c(0.6) = 3/4 - 1/2 = 1/4 on the y-axis. Right: for h = 10^(-e/8), e = 0, ..., 32 (each h
rounded to the grid), and for h = 3^(-k), k = 0, ..., 8, the largest measure M(h) of an interval of length h, on
logarithmic axes, with the lines h^s and 2 h^s for s = log 2/log 3. The proof of prop:haus-cantor gives mu_c(U) <= 2
(diam U)^s; the points lie below h^s, and the points at h = 3^(-k), drawn larger, lie on it, since M(3^(-k)) =
2^(-k) = (3^(-k))^s.

The program checks c(1/3) = c(2/3) = 1/2 and c(1/9) = 1/4, the measure of U, and that M(h) <= h^s for every h (to
1e-12), with equality at h = 3^(-k) for k = 0, ..., 8.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

K = 12
N = 3 ** K
S = math.log(2) / math.log(3)
rem = np.arange(N + 1)
F = np.zeros(N + 1)
done = np.zeros(N + 1, dtype=bool)
for k in range(1, K + 1):
    p = 3 ** (K - k)
    dgt = np.minimum(rem // p, 2)
    rem = rem - dgt * p
    F[(dgt > 0) & ~done] += 2.0 ** -k
    done |= dgt == 1
F[N] = 1.0
assert F[N // 3] == 0.5 and F[2 * N // 3] == 0.5 and F[N // 9] == 0.25


def at(x):
    return F[round(x * N)]


U = (0.6, 0.8)
assert abs(at(U[1]) - at(U[0]) - 0.25) < 1e-3


def M(n):
    return float((F[n:] - F[:-n]).max())


POW3 = {3 ** (K - k) for k in range(9)}
DS = sorted({max(1, round(N * 10 ** (-e / 8))) for e in range(33)} | POW3)
PTS = [(n / N, M(n)) for n in DS]
assert all(m <= h ** S + 1e-12 for h, m in PTS)
assert all(abs(M(3 ** (K - k)) - 2.0 ** -k) < 1e-12 for k in range(9))

ALT = ("Two panels. Left: the Cantor function, a staircase that rises from 0 to 1 with flat steps. An interval U"
       " is marked on the x-axis, and its measure by a bar on the y-axis. Right: on logarithmic axes, dots show "
       "the largest measure of an interval of length h. They lie below a solid line for h to the power s and a "
       "dashed line for twice that. Larger dots, at h equal to a power of 1/3, lie on the solid line.")


@figure("n6-haus-mass", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def mass(a, b):
    a.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[1], yticks=[0.5, 1], yticklabels=[r"\tfrac12", "1"],
           over=0.08)
    xs = np.linspace(0, 1, 1459)
    a.path([(x, at(x)) for x in xs], color="ink", width=0.8)
    lo, hi = at(U[0]), at(U[1])
    a.region([(U[0], 0), (U[1], 0), (U[1], hi), (U[0], hi)], color="accent")
    a.segment((U[0], 0), (U[1], 0), color="accent", width=2.0)
    a.label((sum(U) / 2, 0), "U", pos="below", size="footnotesize")
    a.helper((0, lo), (U[0], lo))
    a.helper((0, hi), (U[1], hi))
    a.segment((0, lo), (0, hi), color="accent", width=2.0)
    a.label((0, (lo + hi) / 2), r"\mu_c(U)", pos="right", size="footnotesize")
    a.caption = r"the Cantor function $c$"
    b.axes(-4, 0, -3, 0.5, xlabel=r"h", ylabel="", xticks=[-4, -3, -2, -1, 0],
           xticklabels=[r"10^{-4}", r"10^{-3}", r"10^{-2}", r"10^{-1}", "1"], yticks=[-3, -2, -1, 0],
           yticklabels=[r"10^{-3}", r"10^{-2}", r"10^{-1}", "1"], origin=(-4, -3), over=0.2, zero="")
    b.segment((-4, -4 * S), (0, 0), color="ink", width=0.7)
    b.label((0, 0), r"h^{\,s}", pos="right", size="footnotesize")
    top = (-0.8, math.log10(2) - 0.8 * S)
    b.segment((-4, -4 * S + math.log10(2)), top, color="ink", width=0.7, dash="dashed")
    b.label(top, r"2h^{\,s}", pos="above left", size="footnotesize")
    for n, (h, m) in zip(DS, PTS):
        on = n in POW3
        b.point((math.log10(h), math.log10(m)), color="accent", r=2.1 if on else 1.2)
    b.caption = r"largest $\mu_c([x, x + h])$"
