"""D7, Chapter 9, fig:capm-growth. On a logarithmic scale for n = 1 to 10: the number 3^n of points, the bound 3M(n), the bound
2^n from below, and the known largest sizes for n up to 6. Checked: 3M(n) with integers, and 3M(n) < 3^n exactly from 4 on in
this range."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

KNOWN = {1: 2, 2: 4, 3: 9, 4: 20, 5: 45, 6: 112}


def m(n):
    c = [1]
    for _ in range(n):
        c = [sum(c[i - j] for j in range(3) if 0 <= i - j < len(c)) for i in range(len(c) + 2)]
    return sum(c[: 2 * n // 3 + 1])


BOUND = {n: 3 * m(n) for n in range(1, 11)}
assert list(BOUND.values()) == [3, 9, 30, 45, 153, 504, 822, 2781, 9183, 15579]
assert [n for n in BOUND if BOUND[n] < 3**n] == list(range(4, 11))
assert all(2**n <= v <= min(BOUND[n], 3**n) for n, v in KNOWN.items())

ALT = ("Two straight lines and two rows of points over n from 1 to 10 on a logarithmic scale. The upper line is 3 to "
       "the n. The bound 3M(n) goes up in uneven steps and falls below the line from 4 on. The known sizes 2, 4, 9, "
       "20, 45, 112 start on the straight line of 2 to the n and are above it from n equal to 3 on.")


@figure("d7-capm-growth", size=(FULL, 2.8), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0.5, 10.6, 0, 5, xlabel="n", ylabel="", xticks=list(range(1, 11)), yticks=[0, 1, 2, 3, 4, 5],
           yticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5"], origin=(0.5, 0), over=0)
    lg = math.log10
    c.segment((1, lg(3)), (10, 10 * lg(3)), color="ink", width=style.CTRL)
    c.segment((1, lg(2)), (10, 10 * lg(2)), color="muted", width=style.CTRL, dash="dashed")
    c.polyline([(n, lg(v)) for n, v in BOUND.items()], color="accent", width=style.VECTOR)
    for n, v in BOUND.items():
        c.point((n, lg(v)), color="accent", hollow=True, r=2.4)
    for n, v in KNOWN.items():
        c.point((n, lg(v)), color="ink", r=2.4)
    c.label((8, 8 * lg(3)), "3^n", pos="above left", size="footnotesize")
    c.label((9.95, lg(BOUND[10])), "3M(n)", pos="below", color="accent", size="footnotesize", gap=6)
    c.label((9, 9 * lg(2)), "2^n", pos="below right", color="muted", size="footnotesize")
    c.label((6, lg(112)), "112", pos="above", size="footnotesize")
