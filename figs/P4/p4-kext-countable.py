"""P4, Chapter 1, fig:kext-countable. Paths that agree on a countable set.

No random numbers. Panel (a) draws a continuous path w on [0, 1] and the path w' that differs from it only at the
time s = 0.62, where it is w(s) + 1. Panel (b) draws w and a path w'' that agrees with w at the first 16 points of
the sequence T_0 = (frac(k g)) with the golden ratio g, and that rises by 1.5 between each two neighbours. The
program checks that w'' = w at the 16 points and that max |w'' - w| >= 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def omega(t):
    return 0.8 + 0.5 * math.sin(5 * t) + 0.3 * t


S = 0.62
G = (1 + math.sqrt(5)) / 2
T0 = sorted((k * G) % 1 for k in range(1, 17))
KN = [0.0] + T0 + [1.0]
GRID = []
for u, v in zip(KN[:-1], KN[1:]):
    GRID += [u + (v - u) * j / 8 for j in range(8)]
GRID.append(1.0)


def bump(t):
    for u, v in zip(KN[:-1], KN[1:]):
        if u <= t <= v:
            if v - u < 1e-12:
                return 0.0
            return 1.5 * math.sin(math.pi * (t - u) / (v - u)) ** 2
    return 0.0


def omega2(t):
    return omega(t) + bump(t)


assert len(T0) == 16
assert all(abs(omega2(q) - omega(q)) < 1e-12 for q in T0)
assert max(abs(omega2(t) - omega(t)) for t in GRID) >= 1

ALT = ("Two panels over the times 0 to 1. (a) A smooth wavy path, with a hollow dot on it at one time s and a "
       "filled dot one unit above it. (b) The same path and a second path that touches it at sixteen marked "
       "points and makes arches above it in between.")


@figure("p4-kext-countable", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def countable(a, b):
    a.axes(0, 1.05, 0, 3.0, xlabel="t", ylabel="", xticks=[S], xticklabels=["s"], yticks=(), over=0.05,
           zero="")
    a.function(omega, 0, 1, color="accent", width=0.9)
    a.point((S, omega(S)), color="accent", hollow=True, r=1.8)
    a.point((S, omega(S) + 1), color="ink", r=1.8, label=r"\omega'(s)", pos="right", size="footnotesize")
    a.helper((S, 0), (S, omega(S) + 1))
    a.label((1.0, omega(1.0)), r"\omega", pos="right", size="footnotesize", color="accent")
    a.caption = r"$\omega$ and $\omega'$ differ only at $s$"
    b.axes(0, 1.05, 0, 3.0, xlabel="t", ylabel="", xticks=(), yticks=(), over=0.05, zero="")
    b.curve([(t, omega2(t)) for t in GRID], color="ink", width=0.6)
    b.function(omega, 0, 1, color="accent", width=0.9)
    for q in T0:
        b.point((q, omega(q)), color="ink", r=1.2)
    b.label((1.0, omega(1.0)), r"\omega", pos="right", size="footnotesize", color="accent")
    b.label((1.0, 2.0), r"\omega''", pos="right", size="footnotesize")
    b.caption = r"$\omega'' = \omega$ on $16$ points of $T_0$"
