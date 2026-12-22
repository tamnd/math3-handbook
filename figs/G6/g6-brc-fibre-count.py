"""G6, Chapter 2, fig:brc-fibre-count. A map of degree 3 with one branch point, drawn with X above Y.

Y is the segment [0, 4] and q = 2.4 is the branch point. X is drawn as three sheets over Y: two sheets at heights
1.55 +- 0.3 sqrt|t - q| that meet at p over q, and a third sheet p' at height 2.45 that is unbranched. The program
counts the points of the drawn fibres: three over the generic point y = 0.9, and two over q, with e_p + e_p' = 2 + 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

Q, Y0 = 2.4, 0.9
T = np.linspace(0, 4, 241)


def lower(t):
    return 1.55 - 0.3 * math.sqrt(abs(t - Q))


def upper(t):
    return 1.55 + 0.3 * math.sqrt(abs(t - Q))


def top(t):
    return 2.45 + 0.08 * math.sin(1.3 * t)


def fibre(t):
    return sorted({round(f(t), 9) for f in (lower, upper, top)})


assert len(fibre(Y0)) == 3 and len(fibre(Q)) == 2
assert max(upper(t) for t in T) < min(top(t) for t in T)       # the third sheet stays apart
E = {"p": 2, "p'": 1}
assert sum(E.values()) == 3 == len(fibre(Y0))

ALT = ("Three curves drawn above a horizontal segment. The top curve runs across on its own. The two lower curves "
       "come together at one point p above the marked point q of the segment and separate again. Dashed vertical "
       "lines show three points above a point y, and two points p and p prime above q. An arrow labelled f points "
       "down from the curves to the segment.")


@figure("g6-brc-fibre-count", size=(FULL * 0.7, 1.9), alt=ALT)
def plot(ax):
    for f in (lower, upper, top):
        ax.curve([(t, f(t)) for t in T], width=1.0)
    ax.segment((0, 0), (4, 0), width=0.8)
    for t, lab in ((Y0, "y"), (Q, "q")):
        ax.helper((t, 0), (t, top(t)))
        ax.point((t, 0), r=1.8)
        ax.label((t, 0), lab, pos="below", size="footnotesize")
    for f in (lower, upper, top):
        ax.point((Y0, f(Y0)), r=1.8)
    ax.point((Q, lower(Q)), r=1.8)
    ax.label((Q, lower(Q)), "p", pos="right", size="footnotesize", gap=3)    # between the two sheets
    ax.point((Q, top(Q)), r=1.8)
    ax.label((Q, top(Q)), "p'", pos="above right", size="footnotesize")
    ax.label((4, 2.0), "X", pos="right")
    ax.label((4, 0), "Y", pos="right")
    ax.arrow((-0.3, 1.35), (-0.3, 0.25), width=0.7)
    ax.label((-0.3, 0.8), "f", pos="left", size="footnotesize")
