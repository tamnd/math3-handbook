"""C21, Chapter 6, fig:bayg-global-games. The investment game with normal noise, sigma = 0.1.

The gain of investing at the signal x against the threshold k is h(x, k) = x - Phi((k - x) / (sigma sqrt 2)), and
b(k) is the zero of h(., k). The program finds b(k) by bisection to 1e-13, checks the mirror symmetry
b(1 - k) = 1 - b(k) and the fixed point b(1/2) = 1/2, and iterates b from 1 and from 0. It checks the upper sequence
of the text to four decimals (1, 0.8521, 0.7547, 0.6861, 0.6367, 0.6006) and that the first term within 1e-9 of 1/2
is the 66th application of b.
"""

import math

from mhb.figlib import FULL, figure

SIGMA = 0.1


def phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def h(x, k, s=SIGMA):
    return x - phi((k - x) / (s * math.sqrt(2)))


def b(k, s=SIGMA):
    lo, hi = 0.0, 1.0
    while hi - lo > 1e-13:
        mid = (lo + hi) / 2
        if h(mid, k, s) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def orbit(k, s=SIGMA, tol=1e-9):
    seq = [k]
    while abs(seq[-1] - 0.5) >= tol:
        seq.append(b(seq[-1], s))
    return seq


UP, DOWN = orbit(1.0), orbit(0.0)
assert [round(t, 4) for t in UP[:6]] == [1, 0.8521, 0.7547, 0.6861, 0.6367, 0.6006]
assert len(UP) - 1 == 66 and len(DOWN) - 1 == 66
assert abs(b(0.5) - 0.5) < 1e-12
for j in range(11):
    assert abs(b(1 - j / 10) - (1 - b(j / 10))) < 1e-11
KS = (0.0, 0.5, 1.0)

ALT = ("Two graphs. Left, the signal x across from 0 to 1 and the gain up from -1 to 1, with a thin zero line: three increasing curves "
       "h(x, k) for k = 0, 1/2 and 1, from left to right; each crosses the zero line at a dot, at about 0.15, 0.5 "
       "and 0.85. Right, the unit square with k across: the increasing ink curve b(k), which starts at about "
       "0.15 and ends at about 0.85, the dashed diagonal, and two staircases between the curve and the diagonal, "
       "one from the corner (1, 1) down and one from the corner (0, 0) up, both closing in on the point (1/2, 1/2).")


@figure("c21-bayg-global-games", size=(FULL, 2.6), panels=2, aspect="auto", share=False, alt=ALT)
def global_games(left, right):
    left.view(-0.08, 1.22, -1.25, 1.25)
    left.axes(0, 1, -1.15, 1, xlabel="x", ylabel="", xticks=(0.5, 1), yticks=(-1, 0, 1), origin=(0, -1.15),
              zero="", over=0.08)
    left.segment((0, 0), (1, 0), color="muted", width=0.5)
    names = ("k = 0", r"k = \tfrac12", "k = 1")
    spots = ((0.3, "above left"), (0.66, "below right"), (1.0, "right"))
    for k, name, color, (x, pos) in zip(KS, names, ("series1", "series2", "series3"), spots):
        left.curve([(i / 300, h(i / 300, k)) for i in range(301)], color=color, width=1.1)
        left.point((b(k), 0), r=1.7)
        left.label((x, h(x, k)), name, pos=pos, gap=3, size="footnotesize", color=color)
    left.label((0, 1.08), r"h(x, k)", pos="right", gap=3, size="footnotesize")

    right.view(-0.08, 1.18, -0.08, 1.18)
    right.axes(0, 1, 0, 1, xlabel="k", ylabel="", xticks=(0.5, 1), yticks=(0.5, 1), over=0.08)
    right.segment((0, 0), (1, 1), color="muted", width=0.6, dash="dashed")
    right.curve([(i / 300, b(i / 300)) for i in range(301)], color="ink", width=1.2)
    for seq in (UP, DOWN):
        steps = []
        for t, u in zip(seq[:10], seq[1:11]):
            steps += [(t, t), (t, u)]
        steps.append((seq[10], seq[10]))
        right.path(steps, color="series1", width=0.6)
    right.point((0.5, 0.5), r=1.7)
    right.label((1, b(1.0)), "b(k)", pos="right", gap=3, size="footnotesize")
