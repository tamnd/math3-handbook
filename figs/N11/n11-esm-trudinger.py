"""N11, Chapter 2, fig:esm-trudinger. The part of the unit disc where u > t, for functions with the energy 2 pi.

For u = log log(e/|x|) the part is exp(2 - 2 e^t). For w = min(log(1/|x|), L)/sqrt(L) with L = log k it is
exp(-2 t sqrt(L)) for 0 <= t < sqrt(L) and 0 from there on. The program checks both energies, that the end points of the
second kind lie on exp(-2 t^2), and that all curves lie below the bound 5 exp(-t^2/(2e)).
"""

import math

from mhb.figlib import WIDE, figure

LEVELS = [1.0, 4.0, 9.0]


def loglog(t):
    return 2 - 2 * math.exp(t)


def cut(level, t):
    return -2 * t * math.sqrt(level)


def bound(t):
    return math.log(5) - t * t / (2 * math.e)


# the energy of loglog: 2 pi times the integral of ds/(1 + s)^2 over s = log(1/r) > 0, here with 1 + s = e^v
n = 4000
assert abs(sum(math.exp(-(i + 0.5) * 30 / n) for i in range(n)) * 30 / n - 1) < 1e-4
for level in LEVELS:
    root = math.sqrt(level)
    assert abs(level * (1 / root) ** 2 - 1) < 1e-12
    assert abs(cut(level, root) + 2 * root ** 2) < 1e-12
    assert all(cut(level, root * i / 100) < bound(root * i / 100) for i in range(101))
assert all(loglog(i / 100) < bound(i / 100) for i in range(400))

TEN = math.log(10)
LOW = -8.0
ALT = ("A plot with a logarithmic vertical scale from 10 to the power -8 up to 1 and above. Three straight lines fall from "
       "(0, 1), each steeper than the one before, and stop at points with t = 1, 2 and 3. A dashed parabola passes through "
       "these points. A curve for log log falls faster and faster and leaves the picture near t = 2.3. The curve of the bound "
       "lies above all of them.")


@figure("n11-esm-trudinger", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 3.4, LOW, 1.0, xlabel="t", ylabel="", xticks=[1, 2, 3], yticks=[0, -2, -4, -6, -8],
           yticklabels=["1", "10^{-2}", "10^{-4}", "10^{-6}", "10^{-8}"], xticklabels=["1", "2", "3"], over=0.12, origin=(0, LOW),
           zero="0")
    ts = [3.4 * i / 340 for i in range(341)]
    c.path([(t, bound(t) / TEN) for t in ts], color="ink", width=1.4)
    c.path([(t, -2 * t * t / TEN) for t in ts if -2 * t * t / TEN >= LOW], color="muted", width=0.7, dash="dashed")
    for level in LEVELS:
        root = math.sqrt(level)
        c.segment((0, 0), (root, cut(level, root) / TEN), color="muted", width=1.0)
        c.point((root, cut(level, root) / TEN), color="ink", r=1.8)
    c.path([(t, loglog(t) / TEN) for t in ts if loglog(t) / TEN >= LOW], color="accent", width=1.4)
    c.label((2.6, bound(2.6) / TEN), r"5 e^{-t^2/(2e)}", pos="above right", size="footnotesize", gap=2)
    c.label((1.75, loglog(1.75) / TEN), r"\log\log \frac{e}{|x|}", pos="below left", size="footnotesize", color="accent", gap=3)
    c.label((1, cut(1, 1) / TEN), "w_k", pos="above right", size="footnotesize", gap=3)
    c.label((2.75, -2 * 2.75 ** 2 / TEN), "e^{-2t^2}", pos="above right", size="footnotesize", gap=2)
