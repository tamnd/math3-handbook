"""N16, Chapter 5, fig:uqe-perron. The letter counts of the Fibonacci substitution a -> ab, b -> a.

The program asserts that the count vectors are powers of the matrix Q, that the share of a for the two starting letters
lies on the two sides of 1/r for each n, and that both shares differ from 1/r by less than 0.0001 for n = 12.
"""

import math

from mhb.figlib import FULL, figure

R = (1 + math.sqrt(5)) / 2


def counts(letter):
    w, out = letter, []
    for _ in range(13):
        out.append((w.count("a"), w.count("b")))
        w = "".join({"a": "ab", "b": "a"}[c] for c in w)
    return out


FROM_A, FROM_B = counts("a"), counts("b")
for run in (FROM_A, FROM_B):
    for (p, q), (s, t) in zip(run, run[1:]):
        assert (s, t) == (p + q, p)
SHARE_A, SHARE_B = ([p / (p + q) for p, q in run] for run in (FROM_A, FROM_B))
for u, v in zip(SHARE_A, SHARE_B):
    assert (u - 1 / R) * (v - 1 / R) < 0
assert max(abs(SHARE_A[12] - 1 / R), abs(SHARE_B[12] - 1 / R)) < 1e-4

ALT = ("Left: arrows from the origin to the points (1, 0), (1, 1), (2, 1), (3, 2), (5, 3), (8, 5) and (13, 8), which "
       "come close to a dashed line. One more arrow goes from the origin to (0, 1). Right: two zigzag curves for n "
       "from 0 to 12 that approach the dashed level 0.618 from both sides.")


@figure("n16-uqe-perron", size=(FULL, 2.3), panels=2, share=False, ratios=(1.2, 1), aspect="auto", alt=ALT)
def perron(left, right):
    left.axes(0, 14, 0, 9, xlabel=r"\lvert w\rvert_a", ylabel=r"\lvert w\rvert_b", xticks=[1, 2, 3, 5, 8, 13],
              xticklabels=["1", "2", "3", "5", "8", "13"], yticks=[1, 2, 3, 5, 8],
              yticklabels=["1", "2", "3", "5", "8"], over=0.0)
    left.segment((0, 0), (14, 14 / R), color="muted", width=0.8, dash="dashed")
    for n, p in enumerate(FROM_A[:7]):
        left.arrow((0, 0), p, color="accent", width=0.7)
        if n >= 2:
            left.label(p, r"\zeta^{%d}(a)" % n, pos="below right", size="scriptsize", gap=1.5)
    left.arrow((0, 0), FROM_B[0], color="ink", width=0.9)
    left.label((0, 1), "b", pos="above right", size="scriptsize", gap=2)

    right.axes(0, 12.4, 0, 1.07, xlabel="n", ylabel="", xticks=[2, 4, 6, 8, 10, 12],
               xticklabels=["2", "4", "6", "8", "10", "12"], yticks=[0.5, 1 / R, 1],
               yticklabels=[r"\tfrac12", r"\tfrac1r", "1"], over=0.0)
    right.segment((0, 1 / R), (12.4, 1 / R), color="muted", width=0.8, dash="dashed")
    for run, color in ((SHARE_A, "accent"), (SHARE_B, "ink")):
        right.polyline(list(enumerate(run)), color=color, width=0.9)
        for q in enumerate(run):
            right.point(q, color=color, r=1.3)
    right.label((1.6, 0.5), r"\zeta^n(a)", pos="below", size="scriptsize", gap=5)
    right.label((1, 1), r"\zeta^n(b)", pos="right", size="scriptsize", gap=5)
