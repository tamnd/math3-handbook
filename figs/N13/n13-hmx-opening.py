"""N13, Chapter 1, fig:hmx-opening. The largest centred and uncentred means of the block 1_[0,1].

For f = 1_[0,1] the centred maximal function is Mf(x) = 1/(2x) for x > 1, 1 for 0 < x < 1 and 1/(2(1 - x)) for x < 0.
The uncentred one is 1/x for x > 1, 1 on [0, 1] and 1/(1 - x) for x < 0. At the height 1/4 the sets where they are
above the height are (-1, 2) and (-3, 4), of the lengths 3 and 7. The program checks both formulas against the
supremum over many intervals.
"""

from mhb.figlib import FULL, figure

ALPHA = 0.25


def centred(x):
    d = max(x, 1 - x)
    return 1.0 if 0 < x < 1 else 1 / (2 * d)


def uncentred(x):
    d = max(x, 1 - x)
    return 1.0 if 0 <= x <= 1 else 1 / d


def mean(a, b):
    return max(0.0, min(b, 1) - max(a, 0)) / (b - a)


for x in (-2.6, -0.7, 0.3, 1.4, 2.0, 3.7):
    num = max(mean(x - r / 1000, x + r / 1000) for r in range(1, 8000))
    assert abs(num - centred(x)) < 1e-3
    ends = [k / 100 for k in range(-500, 600)]
    num = max(mean(a, b) for a in ends if a < x for b in (x + 1e-6, 1.0) if b > x)
    num = max([num] + [mean(x - 1e-6, b) for b in ends if b > x])
    assert abs(num - uncentred(x)) < 1e-3

SETS = ((1 - 1 / (2 * ALPHA), 1 / (2 * ALPHA)), (1 - 1 / ALPHA, 1 / ALPHA))
assert SETS == ((-1.0, 2.0), (-3.0, 4.0))
for g, (a, b) in zip((centred, uncentred), SETS):
    assert abs(g(a) - ALPHA) < 1e-12 and abs(g(b) - ALPHA) < 1e-12
    assert g(a + 0.01) > ALPHA > g(a - 0.01) and g(b - 0.01) > ALPHA > g(b + 0.01)

ALT = ("Two panels with the block of height 1 over the interval from 0 to 1. Left: the largest mean over intervals "
       "with center x, which is 1 on the block, jumps to 1/2 at its ends and falls on both sides; it is above 1/4 "
       "between -1 and 2. Right: the largest mean over all intervals that hold x, which falls from 1 without a jump; "
       "it is above 1/4 between -3 and 4.")


@figure("n13-hmx-opening", size=(FULL * 0.95, 1.65), panels=2, share=True, aspect="auto", alt=ALT)
def opening(left, right):
    for c, g, (a, b), tex, cap in (
            (left, centred, SETS[0], "Mf", r"intervals with center $x$"),
            (right, uncentred, SETS[1], r"\widetilde{M}f", r"all intervals that hold $x$")):
        c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", k=0.3)
        c.axes(-4.2, 5.2, 0, 1.15, xlabel="x", ylabel="", xticks=[a, b], yticks=[], over=0.2, zero="",
               origin=(-4.2, 0))
        c.segment((-4.2, ALPHA), (5.2, ALPHA), color="muted", width=0.6, dash="dashed")
        c.label((-4.2, ALPHA), r"\tfrac14", pos="left", size="scriptsize", gap=3)
        c.label((-4.2, 1), "1", pos="left", size="scriptsize", gap=3)
        c.function(g, -4.2, -1e-6, color="accent")
        c.segment((0, 1), (1, 1), color="accent", width=1.2)
        c.function(g, 1 + 1e-6, 5.2, color="accent")
        c.segment((a, 0), (b, 0), color="accent", width=2.4)
        c.label((1.9, g(1.9)), tex, pos="above right", size="scriptsize", color="accent", gap=3)
        c.caption = cap
