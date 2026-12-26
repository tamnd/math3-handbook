"""T8, Chapter 11, fig:dmet-union. The measure of the union of the intervals round the reduced fractions.

The intervals have the radius psi(q)/q for psi(q) = 1/(q log q) and psi(q) = 1/(q (log q)^2), and q goes from 10 to Q. The
program sorts the intervals and adds what each has to the right of all earlier ones. It checks the values of the table
of Section 11.1.
"""

from math import gcd, log, log10

import numpy as np

from mhb.figlib import figure

TOP = 1000
QS = sorted({10, 30, 100, 300, 1000} | {round(10 ** (1 + k / 24)) for k in range(49)})


def first(q):
    return 1 / (q * q * log(q))


def second(q):
    return 1 / (q * q * log(q) ** 2)


FRACS = [np.array([a for a in range(1, q) if gcd(a, q) == 1]) / q if q >= 10 else np.array([]) for q in range(TOP + 1)]


def sums(radius):
    """The sum of the lengths and the measure of the union, for each Q of QS."""
    total, out = {}, []
    s = 0.0
    for q in range(10, TOP + 1):
        s += 2 * radius(q) * len(FRACS[q])
        total[q] = s
    centers = np.concatenate(FRACS)
    dens = np.concatenate([np.full(len(v), q) for q, v in enumerate(FRACS)])
    rad = np.concatenate([np.full(len(v), radius(q)) if len(v) else v for q, v in enumerate(FRACS)])
    order = np.argsort(centers - rad)
    lo, hi, dens = (centers - rad)[order], (centers + rad)[order], dens[order]
    for big in QS:
        use = dens <= big
        a, b = lo[use], hi[use]
        before = np.concatenate([[-1.0], np.maximum.accumulate(b)[:-1]])
        out.append((big, total[big], float(np.maximum(0, b - np.maximum(a, before)).sum())))
    return out


FIRST, SECOND = sums(first), sums(second)
TABLE = {10: (0.0347, 0.0347, 0.0150, 0.0150), 30: (0.4989, 0.4864, 0.1808, 0.1808), 100: (0.8649, 0.7254, 0.2735, 0.2711),
         300: (1.1250, 0.8260, 0.3244, 0.3150), 1000: (1.3578, 0.8833, 0.3615, 0.3442)}
for (big, s1, u1), (_, s2, u2) in zip(FIRST, SECOND):
    assert u1 <= s1 + 1e-9 and u2 <= s2 + 1e-9 and u1 < 1
    if big in TABLE:
        assert all(abs(x - y - 0.00005) < 0.000051 for x, y in zip((s1, u1, s2, u2), TABLE[big]))

ALT = ("Four curves over Q from 10 to 1000 on a logarithmic scale. The solid upper curve rises from near 0 to 0.88, and its dashed "
       "partner rises above 1 and ends at 1.36. The solid lower curve rises to 0.34 and becomes almost flat, and its dashed "
       "partner ends close to it at 0.36.")


@figure("t8-dmet-union", size=(4.5, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(0.78, 3.62, -0.17, 1.62)
    c.axes(1, 3, 0, 1.4, xlabel="Q", ylabel="", xticks=[1, log10(30), 2, log10(300), 3],
           xticklabels=["10", "30", "100", "300", "1000"], yticks=[0.5, 1], yticklabels=["0.5", "1"], origin=(1, 0), over=0.1,
           zero="")
    c.segment((1, 1), (3, 1), color="light", width=0.4)
    for data, color in ((FIRST, "series1"), (SECOND, "series2")):
        c.path([(log10(q), s) for q, s, _ in data], color=color, width=0.8, dash="dashed")
        c.path([(log10(q), u) for q, _, u in data], color=color, width=1.2)
    c.label((3, FIRST[-1][1]), r"\text{sum, first}", pos="right", color="series1", size="footnotesize")
    c.label((3, FIRST[-1][2]), r"\text{union, first}", pos="right", color="series1", size="footnotesize")
    c.label((3, SECOND[-1][1] + 0.06), r"\text{sum, second}", pos="right", color="series2", size="footnotesize")
    c.label((3, SECOND[-1][2] - 0.06), r"\text{union, second}", pos="right", color="series2", size="footnotesize")
