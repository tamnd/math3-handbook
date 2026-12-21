"""C4, Chapter 10, fig:prox-soft. Soft thresholding against hard thresholding.

Panel (a) draws the soft thresholding map S_1(v) = sign(v) max(|v| - 1, 0), the proximal operator of |x| with
lambda = 1 (prop:prox-soft-thresholding). Panel (b) draws the hard thresholding map H_1(v), which is v when |v| > 1 and
0 otherwise. The program checks S_1(3) = 2, S_1(0.5) = 0 and S_1(-2) = -1 as TestSoft does, checks on a grid that S_1(v)
minimizes |x| + (x - v)^2/2, and checks that S_1 moves no point by more than 1 and is 1-Lipschitz, while H_1 jumps by 1
at v = 1."""

import numpy as np

from mhb.figlib import FULL, figure


def soft(v, lam=1.0):
    return float(np.sign(v) * max(abs(v) - lam, 0.0))


def hard(v, lam=1.0):
    return v if abs(v) > lam else 0.0


assert (soft(3), soft(0.5), soft(-2)) == (2.0, 0.0, -1.0)
GRID = np.linspace(-6, 6, 120001)
for v in np.linspace(-3, 3, 61):
    j = GRID[np.argmin(np.abs(GRID) + (GRID - v) ** 2 / 2)]
    assert abs(j - soft(v)) < 2e-4
    assert abs(soft(v) - v) <= 1 + 1e-12
    for w in np.linspace(-3, 3, 13):
        assert abs(soft(v) - soft(w)) <= abs(v - w) + 1e-12
assert hard(1.0001) - hard(0.9999) > 1

ALT = ("Two panels with v across from -3 to 3 and the output up, and the diagonal line y = v dotted in each. (a) Soft "
       "thresholding: the graph is 0 on [-1, 1] and then rises with slope 1, one unit below the diagonal on the right "
       "and one unit above it on the left. It passes through (3, 2) and (-2, -1). (b) Hard thresholding: the graph is "
       "0 on [-1, 1] and jumps to the diagonal at v = 1 and v = -1, with hollow and filled dots at the jumps.")


def frame(c):
    c.view(-3.5, 3.7, -3.4, 3.6)
    c.axes(-3.2, 3.2, -3.2, 3.2, xlabel="v", ylabel="", xticks=[-3, -2, -1, 1, 2, 3], yticks=[-3, -2, -1, 1, 2, 3],
           over=0.25)
    c.segment((-3.2, -3.2), (3.2, 3.2), color="muted", width=0.5, dash="dotted")


@figure("c4-prox-soft", size=(FULL, 2.5), panels=2, alt=ALT)
def thresholds(a, b):
    frame(a)
    a.curve([(-3.2, soft(-3.2)), (-1, 0), (1, 0), (3.2, soft(3.2))], color="accent")
    a.point((3, 2), color="accent", r=1.5)
    a.point((-2, -1), color="accent", r=1.5)
    a.label((3, 2), r"(3, 2)", pos="below right", size="footnotesize", halo=True)
    a.label((-2, -1), r"(-2, -1)", pos="above left", size="footnotesize", halo=True)
    a.caption = r"soft thresholding $S_1(v)$"
    frame(b)
    b.curve([(-1, 0), (1, 0)], color="accent")
    b.curve([(1, 1), (3.2, 3.2)], color="accent")
    b.curve([(-3.2, -3.2), (-1, -1)], color="accent")
    for p, q in (((1, 1), (1, 0)), ((-1, -1), (-1, 0))):
        b.point(p, color="accent", hollow=True, r=1.6)
        b.point(q, color="accent", r=1.6)
    b.caption = r"hard thresholding $H_1(v)$"
