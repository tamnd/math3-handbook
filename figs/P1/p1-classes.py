"""P1, Chapter 12, fig:classes. A chain on five states with one transient class and two closed classes.

The chain of ex:markov-classes: from 1 to 2 or 3 with probability 1/2 each; from 2 to 1, 2 or 5 with probability 1/3
each; from 3 to 4; from 4 to 3 or 4 with probability 1/2 each; 5 stays at 5. The boxes are the communicating classes
{1, 2}, {3, 4} and {5}; the closed ones are shaded. The method: the program finds the classes from the arrows (i and
j are in one class when each can reach the other), checks that they are the three boxes, and checks which are
closed. It also solves the first step equations of ex:markov-hitting for the probability h_i of reaching 5 from i,
and checks h_1 = 1/3 and h_2 = 2/3.
"""

from fractions import Fraction as F

import numpy as np

from c12kit import chain

from mhb.figlib import figure, style

h, t = F(1, 2), F(1, 3)
P = [[0, h, h, 0, 0], [t, t, 0, 0, t], [0, 0, 0, 1, 0], [0, 0, h, h, 0], [0, 0, 0, 0, 1]]
N = len(P)
R = [[P[i][j] > 0 or i == j for j in range(N)] for i in range(N)]
for k in range(N):
    for i in range(N):
        for j in range(N):
            R[i][j] = R[i][j] or (R[i][k] and R[k][j])
CLASSES = sorted({frozenset(j for j in range(N) if R[i][j] and R[j][i]) for i in range(N)}, key=min)
assert [sorted(c) for c in CLASSES] == [[0, 1], [2, 3], [4]]
CLOSED = [all(P[i][j] == 0 for i in c for j in range(N) if j not in c) for c in CLASSES]
assert CLOSED == [False, True, True]
# first step analysis for reaching 5: h3 = h4 = 0, h5 = 1, h1 = h2/2, h2 = h1/3 + h2/3 + 1/3
A = np.array([[1, -0.5], [-1 / 3, 2 / 3]])
H = np.linalg.solve(A, [0, 1 / 3])
assert np.allclose(H, [1 / 3, 2 / 3])
POS = [(0.0, 1.0), (0.0, -1.0), (2.6, 1.0), (4.6, 1.0), (2.6, -1.0)]
ALT = ("Five circles numbered 1 to 5 in three boxes. The box of 1 and 2 is white; arrows leave it to 3 and to 5. The "
       "box of 3 and 4 and the box of 5 are shaded, and no arrow leaves them.")


def frac(x):
    f = F(x).limit_denominator(12)
    return str(f.numerator) if f.denominator == 1 else rf"{f.numerator}/{f.denominator}"


@figure("p1-classes", size=(4.2, 2.3), aspect="equal", alt=ALT)
def classes(c):
    boxes = [(-1.4, -1.65, 0.75, 1.75), (1.95, 0.35, 5.75, 1.75), (1.95, -1.65, 3.55, -0.35)]
    for (x0, y0, x1, y1), closed in zip(boxes, CLOSED, strict=True):
        if closed:
            c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=0.88)
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="muted", width=style.CONSTR, dash="dashed")
    chain(c, [[float(x) for x in r] for r in P], POS, ["1", "2", "3", "4", "5"], [0, 180, 0, 0, 0], rad=0.3,
          fmt=frac)
    c.text((-0.3, -1.95), "transient", pos="center", size="footnotesize", color="muted")
    c.text((3.85, 2.0), "closed", pos="center", size="footnotesize", color="muted")
    c.text((3.0, -1.95), "closed", pos="center", size="footnotesize", color="muted")
