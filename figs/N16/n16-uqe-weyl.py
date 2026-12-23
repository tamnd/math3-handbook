"""N16, Chapter 5, fig:uqe-weyl. The squares n^2 sqrt 2 modulo 1 on the circle, and their star discrepancy.

The points come from integer arithmetic with 128 binary places. The program asserts the discrepancies in the table of
the text for N = 100, 1000 and 10000.
"""

import math

from mhb.figlib import FULL, figure

M = 1 << 128
A = math.isqrt(2 * M * M) % M
TOP = 10 ** 4


def points(k):
    return [n ** k * A % M / M for n in range(1, TOP + 1)]


def star(u):
    v = sorted(u)
    n = len(v)
    return max(max((i + 1) / n - t, t - i / n) for i, t in enumerate(v))


SQUARES, LINE = points(2), points(1)
SIZES = sorted({round(10 ** (k / 24)) for k in range(24, 97)})
D2 = {n: star(SQUARES[:n]) for n in SIZES}
D1 = {n: star(LINE[:n]) for n in SIZES}
for n, a, b in ((100, 0.0748, 0.0147), (1000, 0.0195, 0.0017), (10000, 0.0064, 0.0003)):
    assert abs(D2[n] - a) < 5e-5 and abs(D1[n] - b) < 5e-5

ALT = ("Left: a circle with 60 points, joined in their order by chords that go in all directions. Right: two falling "
       "curves on logarithmic scales for N from 10 to 10000. The curve for the squares follows the dashed line one "
       "over the square root of N, and the curve for the multiples falls much faster.")


@figure("n16-uqe-weyl", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1.45), alt=ALT)
def weyl(left, right):
    left.circle((0, 0), 1, color="ink", width=0.8)
    at = [(math.cos(2 * math.pi * t), math.sin(2 * math.pi * t)) for t in SQUARES[:60]]
    left.polyline(at, color="accent", width=0.4)
    for p in at:
        left.point(p, color="accent", r=1.1)
    left.label((1, 0), "0", pos="right", size="scriptsize", gap=3)

    k = 1.7  # one power of ten is k units wide, since both axes have one scale
    right.axes(k, 4 * k, -4, -0.3, xlabel="N", ylabel="", xticks=[k, 2 * k, 3 * k, 4 * k],
               xticklabels=["10", "10^2", "10^3", "10^4"], yticks=[-4, -3, -2, -1],
               yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}"], origin=(k, -4), zero="", over=0.0)
    right.segment((k, -0.5), (4 * k, -2), color="muted", width=0.8, dash="dashed")
    right.polyline([(k * math.log10(n), math.log10(D2[n])) for n in SIZES], color="accent", width=1.0)
    right.polyline([(k * math.log10(n), math.log10(D1[n])) for n in SIZES], color="ink", width=1.0)
    right.label((3.35 * k, -2.2), r"n^2\sqrt2", pos="center", size="footnotesize")
    right.label((3.1 * k, -1.5), r"\tfrac{1}{\sqrt N}", pos="above right", size="footnotesize", gap=2)
    right.label((2.6 * k, -2.7), r"n\sqrt2", pos="below left", size="footnotesize", gap=3)
