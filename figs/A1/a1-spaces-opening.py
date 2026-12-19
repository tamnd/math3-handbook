"""A1, Chapter 4, fig:spaces-opening. One addition and one multiple, on three kinds of objects.

(a) Arrows in the plane: u = (2, 1), v = (-1, 1.5) and u + v by the parallelogram rule. (b) Functions on [-1.5, 1.5]:
f(x) = x, g(x) = 1 - x^2 and f + g, added at each point. (c) Sequences: a_k = k/2, b_k = (-1)^k and
a + b, added term by term. The method: the program computes each sum from its parts and checks it at the marked
points.
"""

import numpy as np

from mhb.figlib import FULL, figure, style
from mhb.figlib.linalg import parallelogram

U, V = np.array([2.0, 1.0]), np.array([-1.0, 1.5])
assert np.allclose(U + V, [1.0, 2.5])


def f(x):
    return x


def g(x):
    return 1 - x * x


def h(x):
    return f(x) + g(x)


assert all(abs(h(x) - (x + 1 - x * x)) < 1e-12 for x in np.linspace(-1.5, 1.5, 7))
K = range(6)
A = [k / 2 for k in K]
B = [(-1.0) ** k for k in K]
S = [a + b for a, b in zip(A, B)]
assert S == [1.0, -0.5, 2.0, 0.5, 3.0, 1.5]


ALT = ("Three panels. Two arrows in the plane and their sum; two functions and their sum; "
       "two sequences and their sum, term by term.")


@figure("a1-spaces-opening", size=(FULL, 2.0), panels=3, share=False, alt=ALT)
def opening(a, b, c):
    a.view(-1.6, 2.6, -0.4, 2.9)
    a.segment((-1.6, 0), (2.6, 0), color="muted", width=style.AXIS)
    a.segment((0, -0.4), (0, 2.9), color="muted", width=style.AXIS)
    parallelogram(a, U, V)
    a.caption = "arrows"

    b.view(-1.6, 1.6, -2.2, 1.6)
    b.segment((-1.6, 0), (1.6, 0), color="muted", width=style.AXIS)
    b.segment((0, -2.2), (0, 1.6), color="muted", width=style.AXIS)
    b.function(f, -1.5, 1.5, color="ink", width=style.VECTOR)
    b.function(g, -1.5, 1.5, color="ink", width=style.VECTOR, dash="dashed")
    b.function(h, -1.5, 1.5)
    b.label((1.5, f(1.5)), "f", pos="right")
    b.label((-1.2, g(-1.2)), "g", pos="left")
    b.label((1.5, h(1.5)), "f + g", pos="right", color="accent")
    b.caption = "functions"

    c.view(-0.6, 5.9, -1.6, 3.4)
    c.segment((-0.6, 0), (5.6, 0), color="muted", width=style.AXIS)
    for k in K:
        c.point((k - 0.18, A[k]), r=1.6)
        c.point((k, B[k]), r=1.6, hollow=True)
        c.point((k + 0.18, S[k]), color="accent", r=2.0)
        c.label((k, 0), str(k), pos="below left" if k == 1 else "below", size="footnotesize", math=True)
    c.label((5 - 0.18, A[5]), "a", pos="right")
    c.label((5, B[5]), "b", pos="right")
    c.label((4 + 0.18, S[4]), "a + b", pos="above", color="accent")
    c.caption = "sequences"
