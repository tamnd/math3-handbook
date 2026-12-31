"""A17, Chapter 3, fig:majz-transfer. Two transfers from y = (7, 3, 2, 0) to x = (4, 4, 2, 2).

The three panels show y, the list (6, 4, 2, 0) after the first transfer, and x, each entry as a bar. The first
transfer moves 1 unit from bar 1 to bar 2, the second moves 2 units from bar 1 to bar 4. In a panel the part of a bar
that the last transfer added is shaded, and the part that it removed is a dashed outline. The method: the program
applies the matrices T_1 = 3/4 I + 1/4 P_12 and T_2 = 2/3 I + 1/3 P_14 of the text to y in exact fractions and checks
the three lists.
"""

from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure, tint


def perm(j, k):
    P = np.eye(4, dtype=object) * Fr(1)
    P[[j, k]] = P[[k, j]]
    return P


I4 = np.eye(4, dtype=object) * Fr(1)
T1 = Fr(3, 4) * I4 + Fr(1, 4) * perm(0, 1)
T2 = Fr(2, 3) * I4 + Fr(1, 3) * perm(0, 3)
Y = np.array([Fr(7), Fr(3), Fr(2), Fr(0)], dtype=object)
M = T1.dot(Y)
X = T2.dot(M)
assert list(M) == [6, 4, 2, 0] and list(X) == [4, 4, 2, 2]
LISTS = [[int(v) for v in L] for L in (Y, M, X)]
NAMES = [r"y", r"T_1 y", r"x = T_2 T_1 y"]

W, STEP, GAP = 0.62, 0.85, 1.5   # bar width, bar step, gap between panels
H = 0.32                        # the height on the page of one unit
PANEL = 4 * STEP + GAP

ALT = ("Three groups of four bars. The first group shows y with the heights 7, 3, 2 and 0. The second shows 6, 4, 2 "
       "and 0: the top unit of bar 1 is now a dashed outline and the top unit of bar 2 is shaded. The third shows "
       "4, 4, 2 and 2: two units at the top of bar 1 are a dashed outline and all of bar 4 is shaded. Arrows between "
       "the groups carry the words 1 unit and 2 units.")


@figure("a17-majz-transfer", size=(FULL, 2.2), alt=ALT)
def transfer(cv):
    for p, L in enumerate(LISTS):
        x0 = p * PANEL
        cv.segment((x0 - 0.2, 0), (x0 + 4 * STEP - 0.05, 0), color="muted")
        prev = LISTS[p - 1] if p else L
        for i, h in enumerate(L):
            a, b = x0 + i * STEP, x0 + i * STEP + W
            top = min(h, prev[i])   # the part of the bar that the last transfer did not add
            box = [(a, 0), (b, 0), (b, H * top), (a, H * top)]
            if top:
                cv.polygon(box, color="ink", fill="white")
            g = h - prev[i]
            if g > 0:
                cv.region([(a, H * prev[i]), (b, H * prev[i]), (b, H * h), (a, H * h)], color="accent", k=0.55,
                          edge="accent")
            if g < 0:
                cv.polygon([(a, H * h), (b, H * h), (b, H * prev[i]), (a, H * prev[i])], color="muted",
                           dash="dashed")
            cv.label(((a + b) / 2, 0), str(h), pos="above", size="footnotesize")
        cv.label((x0 + 2 * STEP - 0.15, -0.1), NAMES[p], pos="below", size="footnotesize")
    for p, words in ((1, "1 unit"), (2, "2 units")):
        xa = p * PANEL - GAP + 0.15
        cv.arrow((xa, 1.4), (xa + GAP - 0.5, 1.4), color="accent")
        cv.text((xa + (GAP - 0.5) / 2, 1.4), words, pos="above", size="footnotesize", color="accent")
