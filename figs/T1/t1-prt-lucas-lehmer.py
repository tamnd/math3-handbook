"""T1, Chapter 11, fig:prt-lucas-lehmer. The Lucas-Lehmer sequence modulo M_7 = 127 and modulo M_11 = 2047.

s_0 = 4 and s_(k+1) = s_k^2 - 2. Modulo 127 the terms s_0, ..., s_5 are 4, 14, 67, 42, 111, 0, so s_(p-2) = s_5 = 0
and 127 is prime. Modulo 2047 = 23 · 89 the terms s_0, ..., s_9 are 4, 14, 194, 788, 701, 119, 1877, 240, 282, 1736,
and s_9 is not 0. The residues modulo 127 are drawn on a circle, as points at the angle 2 pi r / 127 joined in order; the
terms modulo 2047 are listed at the right. The program computes the terms.
"""

import math

from mhb.figlib import FULL, figure


def ll(p):
    m, s, out = 2 ** p - 1, 4, []
    for _ in range(p - 1):
        out.append(s)
        s = (s * s - 2) % m
    return out


S7, S11 = ll(7), ll(11)
assert S7 == [4, 14, 67, 42, 111, 0]
assert S11[-1] != 0 and len(S11) == 10

ALT = ("On the left a circle, modulo 127, with six points s_0 = 4, s_1 = 14, s_2 = 67, s_3 = 42, s_4 = 111 and "
       "s_5 = 0 joined in order by arrows; the last point 0 sits at the top. On the right a list of the ten terms "
       "modulo 2047, from s_0 = 4 to s_9 = 1736, which is not 0.")


@figure("t1-prt-lucas-lehmer", size=(FULL * 0.9, 2.3), alt=ALT)
def plot(c):
    r, m = 1.0, 127
    c.circle((0, 0), r, color="light", width=0.5)

    def at(v, rr=r):
        t = math.pi / 2 - 2 * math.pi * v / m
        return (rr * math.cos(t), rr * math.sin(t))
    for a, b in zip(S7, S7[1:]):
        c.arrow(at(a), at(b), color="muted", width=0.45)
    for k, v in enumerate(S7):
        hi = k == len(S7) - 1
        c.point(at(v), color="series1" if hi else "ink", r=1.6 if hi else 1.1)
        shift, rr = {0: (-8, 1.2), 4: (2, 0.8)}.get(v, (0, 1.2))  # keep the labels of 0, 4 and 14 apart
        c.label(at(v + shift, rr), f"s_{{{k}}} = {v}", pos="center", size="scriptsize", color="series1" if hi else "ink")
    c.label((0, -1.45), r"\text{mod } M_7 = 127", pos="center", size="footnotesize")
    x0 = 1.7
    c.label((x0 + 0.6, 1.1), r"\text{mod } M_{11} = 2047", pos="center", size="footnotesize")
    for k, v in enumerate(S11):
        hi = k == len(S11) - 1
        c.label((x0 + 0.6, 0.82 - 0.24 * k), f"s_{{{k}}} = {v}", pos="center", size="scriptsize",
                color="series2" if hi else "ink")
