"""N1, Chapter 5, fig:cont-failures. Three ways for a function to fail to be continuous at a point.

(a) A jump: f(x) = x/2 for x < 1 and f(x) = x/2 + 1 for x >= 1; the one-sided limits at 1 are 1/2 and 3/2, and the
brace marks the jump of size 1. (b) A removable gap: f(x) = x^2 for x != 1 and f(1) = 2; the limit at 1 is 1, but the
value is 2. (c) An oscillation: sin(1/x) for x > 0 (Chapter 16 defines sin), which has no limit at 0. The program
checks the one-sided limits of (a) and the limit of (b) on points near 1.
"""

import math

from mhb.figlib import FULL, figure, style


def jump(x):
    return x / 2 if x < 1 else x / 2 + 1


def gap(x):
    return 2.0 if x == 1 else x * x


assert abs(jump(1 - 1e-9) - 0.5) < 1e-8 and abs(jump(1 + 1e-9) - 1.5) < 1e-8
assert abs(gap(1 + 1e-9) - 1) < 1e-8 and gap(1) == 2


@figure("n1-continuity-failures", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt="Three graphs: a line that jumps up by one at x = 1, a parabola with a hole at x = 1 and the value drawn above it, and a curve that oscillates faster and faster near 0.")
def failures(a, b, c):
    a.axes(0, 2, 0, 2.2, xlabel="x", ylabel="", xticks=[1], yticks=[0.5, 1.5], yticklabels=[r"$\tfrac12$", r"$\tfrac32$"])
    a.function(jump, 0, 0.999, color="accent")
    a.function(jump, 1, 2, color="accent")
    a.point((1, 0.5), color="accent", hollow=True, r=1.6)
    a.point((1, 1.5), color="accent", r=1.6)
    a.brace((1.08, 1.5), (1.08, 0.5), r"\text{jump}", size="footnotesize")
    a.caption = "a jump"
    b.axes(0, 2, 0, 3, xlabel="x", ylabel="", xticks=[1], yticks=[1, 2])
    b.function(lambda x: x * x, 0, 1.7, color="accent")
    b.point((1, 1), color="accent", hollow=True, r=1.6)
    b.point((1, 2), color="accent", r=1.6)
    b.segment((1, 0), (1, 2), color="muted", width=style.CONSTR, dash="dashed")
    b.caption = "a removable gap"
    c.axes(0, 0.5, -1.2, 1.2, xlabel="x", ylabel="", xticks=[0.25, 0.5], yticks=[-1, 1], origin=(0, -1.2))
    c.function(lambda x: math.sin(1 / x), 0.012, 0.5, n=4000, color="accent", width=style.VECTOR)
    c.caption = r"$\sin(1/x)$"
