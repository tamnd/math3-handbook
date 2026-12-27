"""N23, Chapter 4, fig:taub-kernel. The kernel K(v) = 2 k(v) - k(v - 1) - k(v - sqrt 2) with k(v) = floor(e^v) e^(-v).

K jumps upward by 2/n at v = ln n, and downward by 1/n at v = 1 + ln n and at v = sqrt 2 + ln n. Between two jumps it is
a constant times e^(-v). The program draws each piece alone, without a line at a jump, checks the sizes of the jumps,
and checks the bound |K(v)| <= (e + e^sqrt2) e^(-v) for v >= sqrt 2.
"""

import math

from mhb.figlib import FULL, figure

R2 = math.sqrt(2)
END = 6.0
BOUND = math.e + math.exp(R2)


def level(v):
    """e^v K(v) at a point v that is not a jump."""
    s = 2 * math.floor(math.exp(v))
    for a in (1, R2):
        if v >= a:
            s -= math.exp(a) * math.floor(math.exp(v - a))
    return s


JUMPS = sorted({a + math.log(n) for a in (0.0, 1.0, R2) for n in range(1, 404) if a + math.log(n) < END} | {END})
PIECES = [(p, q, level((p + q) / 2)) for p, q in zip(JUMPS, JUMPS[1:])]

for _n in range(1, 60):
    for _a, _size in ((0.0, 2 / _n), (1.0, -1 / _n), (R2, -1 / _n)):
        _v = _a + math.log(_n)
        assert abs((level(_v + 1e-9) - level(_v - 1e-9)) * math.exp(-_v) - _size) < 1e-6
assert all(abs(k) <= BOUND for p, q, k in PIECES if p >= R2 - 1e-12) and BOUND < 7

ALT = ("The graph has jumps that come closer together as v grows. It begins at 2, falls to 1, jumps to 2 at ln 2, and "
       "after v = 1.4 it stays between two dashed curves that tend to 0. Most of its values are above 0, and the others are "
       "only a little below 0. At v = 6 its size is below 0.02.")


@figure("n23-taub-kernel", size=(FULL * 0.85, 2.7), aspect="auto", alt=ALT)
def kernel(c):
    c.axes(0, 6.1, -1.75, 2.1, xlabel="v", ylabel="K", xticks=[1, 2, 3, 4, 5, 6], yticks=[-1, 1, 2], over=0.15,
           zero="", origin=(0, 0))
    for s in (1, -1):
        c.function(lambda v, s=s: s * BOUND * math.exp(-v), R2, END, color="series2", width=0.9, dash="dashed")
    for i, (p, q, k) in enumerate(PIECES):
        n = max(1, math.ceil((q - p) / 0.05))
        c.polyline([(p + (q - p) * j / n, k * math.exp(-p - (q - p) * j / n)) for j in range(n + 1)],
                   color="series1", width=1.1 if p < 3 else 0.8)
        if i and p < 2.2:
            c.segment((p, PIECES[i - 1][2] * math.exp(-p)), (p, k * math.exp(-p)), color="muted", width=0.4,
                      dash="dotted")
    c.label((2.0, BOUND * math.exp(-2.0)), r"(e + e^{\sqrt2}) e^{-v}", pos="above right", size="scriptsize",
            color="series2", gap=3)
