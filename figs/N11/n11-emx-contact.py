"""N11, Chapter 5, fig:emx-contact. A function u below the smallest multiple Mw of a positive function that lies above it.

w = cos(2.6 (x - 1/2)) and u = 4x(1 - x)(1/2 + x) on (0, 1). The program finds M = 1.179 and the point 0.763.
"""

import math

from mhb.figlib import FULL, figure


def w(x):
    return math.cos(2.6 * (x - 0.5))


def u(x):
    return 4 * x * (1 - x) * (0.5 + x)


M, X = max((u(i / 10000) / w(i / 10000), i / 10000) for i in range(10001))
assert abs(M - 1.179) < 5e-4 and abs(X - 0.763) < 5e-4 and w(0) > 0.26
assert all(u(i / 1000) <= M * w(i / 1000) + 1e-12 for i in range(1001))

ALT = ("(a) Over the interval from 0 to 1 a solid arch that is 0 at both ends lies below a dashed arch that is "
       "positive at both ends. They touch at one point to the right of the middle. (b) The quotient of the two starts"
       " at 0, has its maximum 1.179 at the same point, and returns to 0.")


@figure("n11-emx-contact", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    xs = [i / 120 for i in range(121)]
    one.axes(0, 1, 0, 1.3, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.06)
    one.path([(x, M * w(x)) for x in xs], color="muted", width=1.3, dash="dashed")
    one.path([(x, u(x)) for x in xs], color="accent", width=1.5)
    one.segment((X, 0), (X, u(X)), color="muted", width=0.5, dash="dotted")
    one.point((X, u(X)), color="ink", r=2)
    one.label((0.22, M * w(0.22)), "Mw", pos="above left", size="footnotesize", gap=2)
    one.label((0.3, u(0.3)), "u", pos="below right", size="footnotesize", gap=3)
    two.axes(0, 1, 0, 1.3, xlabel="x", ylabel=r"\tfrac uw", xticks=[0.5, 1], yticks=[M], yticklabels=["M"], over=0.06)
    two.segment((0, M), (X, M), color="muted", width=0.5, dash="dotted")
    two.segment((X, 0), (X, M), color="muted", width=0.5, dash="dotted")
    two.path([(x, u(x) / w(x)) for x in xs], color="accent", width=1.5)
    two.point((X, M), color="ink", r=2)
