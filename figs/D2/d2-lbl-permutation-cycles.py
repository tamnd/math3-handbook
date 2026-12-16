"""D2, Chapter 8, fig:lbl-permutation-cycles. A permutation of [9] and its cycles.

The method: the program follows i, sigma(i), sigma(sigma(i)), ... from the smallest label not yet seen, for the
permutation 4 7 1 3 9 6 2 5 8 in one-line notation, and checks that the cycles are (1 4 3), (2 7), (5 9 8) and (6).
Each cycle is drawn as a ring of arrows from i to sigma(i), in its own series colour.
"""

import math

from mhb.figlib import FULL, figure, style

WORD = [4, 7, 1, 3, 9, 6, 2, 5, 8]
SIGMA = {i + 1: w for i, w in enumerate(WORD)}


def cycles():
    seen, out = set(), []
    for i in range(1, 10):
        if i in seen:
            continue
        cyc, j = [], i
        while j not in seen:
            seen.add(j)
            cyc.append(j)
            j = SIGMA[j]
        out.append(cyc)
    return out


CYCLES = cycles()
assert CYCLES == [[1, 4, 3], [2, 7], [5, 9, 8], [6]]

ALT = ("At the top, a table of two rows: the labels 1 to 9, and under them the values 4 7 1 3 9 6 2 5 8. Below, "
       "four rings of arrows, each in its own colour: 1 to 4 to 3 and back to 1; 2 to 7 and back; 5 to 9 to 8 and "
       "back to 5; and a loop at 6.")

R = 0.2
RING = 0.6


def ring(c, centre, cyc, col):
    k = len(cyc)
    if k == 1:
        p = centre
        c.arc((p[0], p[1] + 0.36), 0.2, -50, 230, color=col, width=style.VECTOR, arrow="->")
        c.circle(p, R, color=col, width=style.VECTOR, fill=f"{col}!15")
        c.label(p, str(cyc[0]), pos="center", size="footnotesize")
        return
    ang = [90 - 360 * i / k for i in range(k)]
    gap = 24
    for i in range(k):
        a0, a1 = ang[(i + 1) % k] + gap, ang[i] - gap
        # arrows run clockwise, from cyc[i] to cyc[i + 1]
        c.arc(centre, RING, a0, a1, color=col, width=style.VECTOR, arrow="<-")
    for i, v in enumerate(cyc):
        p = (centre[0] + RING * math.cos(math.radians(ang[i])), centre[1] + RING * math.sin(math.radians(ang[i])))
        c.circle(p, R, color=col, width=style.VECTOR, fill=f"{col}!15")
        c.label(p, str(v), pos="center", size="footnotesize")


@figure("d2-lbl-permutation-cycles", size=(FULL * 0.9, 1.65), alt=ALT)
def perm(c):
    x0 = 0.9
    for i in range(1, 10):
        x = x0 + 0.62 * i
        c.label((x, 1.75), str(i), pos="center", size="footnotesize", color="muted")
        col = next(f"series{k + 1}" for k, cy in enumerate(CYCLES) if i in cy)
        c.label((x, 1.3), str(SIGMA[i]), pos="center", size="footnotesize", color=col)
    c.label((x0, 1.75), "i", pos="center", size="footnotesize", color="muted")
    c.label((x0, 1.3), r"\sigma(i)", pos="center", size="footnotesize")
    c.segment((x0 + 0.3, 1.53), (x0 + 0.62 * 9 + 0.3, 1.53), color="muted", width=style.CTRL)
    for k, (cyc, cx) in enumerate(zip(CYCLES, [0.9, 2.8, 4.7, 6.2])):
        ring(c, (cx, 0), cyc, f"series{k + 1}")
