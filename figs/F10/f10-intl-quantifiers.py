"""F10, Chapter 6, fig:intl-quantifiers. A subset R of A x B, its image under the projection, and the set of columns
that lie in R.

A = [0, 4] and B = [0, 2]. R is the set of the points (a, b) with b <= h(a), where h(a) = 2.8 sin(pi (a - 0.5) / 3)
for 0.5 < a < 3.5, and R has no point above the other a. On a grid the program computes the image of R (some point
of the column lies in R) and the set of the columns that lie in R, and checks that the second set is contained in the
first and that each of its columns is full.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A0, A1, B1 = 0.0, 4.0, 2.0


def h(a):
    return 2.8 * math.sin(math.pi * (a - 0.5) / 3) if 0.5 < a < 3.5 else -1.0


GA = np.linspace(A0, A1, 401)
GB = np.linspace(0.0, B1, 81)
R = {(i, j) for i, a in enumerate(GA) for j, b in enumerate(GB) if b <= h(a)}
EXISTS = [i for i in range(len(GA)) if any((i, j) in R for j in range(len(GB)))]
FORALL = [i for i in range(len(GA)) if all((i, j) in R for j in range(len(GB)))]
assert set(FORALL) <= set(EXISTS) and len(FORALL) < len(EXISTS)
assert all((i, j) in R for i in FORALL for j in range(len(GB)))
E = (GA[EXISTS[0]], GA[EXISTS[-1]])
F = (GA[FORALL[0]], GA[FORALL[-1]])
assert FORALL == list(range(FORALL[0], FORALL[-1] + 1))   # one interval
assert abs(E[0] - 0.5) < 0.02 and abs(E[1] - 3.5) < 0.02

ALT = ("A rectangle A times B with a shaded region R, a hump that touches the top edge in its middle part. Below "
       "the rectangle, a line A with a thick part under the whole hump, labeled exists pi R. Below it, a second "
       "line A with a shorter thick part under the middle, where the hump fills the whole height, labeled for all "
       "pi R.")


@figure("f10-intl-quantifiers", size=(FULL * 0.85, 2.6), alt=ALT)
def quantifiers(c):
    c.view(-0.9, 5.3, -1.9, 2.5)
    xs = np.linspace(0.5, 3.5, 121)
    top = [min(max(h(a), 0.0), B1) for a in xs]
    c.region([(0.5, 0.0)] + list(zip(xs, top)) + [(3.5, 0.0)])
    c.curve(np.array(list(zip(xs, top))))
    c.polygon([(A0, 0), (A1, 0), (A1, B1), (A0, B1)], color="muted", width=0.6)
    c.label((2.0, 0.8), "R", pos="center")
    c.label((A1, B1), "A \\times B", pos="right")
    for y, (x0, x1), name in ((-0.7, E, "\\exists_\\pi R"), (-1.4, F, "\\forall_\\pi R")):
        c.segment((A0, y), (A1, y), color="muted", width=0.6)
        c.segment((x0, y), (x1, y), color="accent", width=2.2)
        c.label((A1, y), name, pos="right")
    for x in (F[0], F[1]):
        c.helper((x, B1), (x, -1.4))
