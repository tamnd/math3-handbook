"""A1, Chapter 4, fig:function-space. Functions are vectors.

(a) A function on the set S = {1, 2, 3} is a list of three numbers: f = (2, -1, 1.5) drawn as its values. (b) A
function on the interval [0, 1], f(x) = sin(2 pi x) + x, and its multiple 2f, taken at each point. The method: the
values are computed from the formulas, and the program checks that (2f)(x) = 2 f(x) at the marked point.
"""

import math

from mhb.figlib import FULL, figure, style

F3 = {1: 2.0, 2: -1.0, 3: 1.5}


def f(x):
    return math.sin(2 * math.pi * x) + x


def twof(x):
    return 2 * f(x)


X0 = 0.3
assert abs(twof(X0) - 2 * f(X0)) < 1e-12


ALT = ("Left: three dots above the points 1, 2, 3 at heights 2, -1 and 1.5. "
       "Right: a wave on the interval from 0 to 1 and the wave twice as high.")


@figure("a1-function-space", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def functions(a, b):
    a.view(0.2, 3.8, -1.6, 2.6)
    a.segment((0.2, 0), (3.8, 0), color="muted", width=style.AXIS)
    for s, v in F3.items():
        a.segment((s, 0), (s, v), color="accent", width=style.CONSTR, dash="dashed")
        a.point((s, v), f"f({s}) = {v:g}", pos="right", color="accent", r=2.2, lcolor="ink")
        a.label((s, 0), str(s), pos="below" if v > 0 else "above", size="footnotesize")
    a.caption = "a function on three points"

    b.view(-0.1, 1.15, -2.4, 4.6)
    b.segment((-0.1, 0), (1.15, 0), color="muted", width=style.AXIS)
    b.segment((0, -2.4), (0, 4.6), color="muted", width=style.AXIS)
    b.function(f, 0, 1, color="ink", width=style.VECTOR)
    b.function(twof, 0, 1)
    b.segment((X0, f(X0)), (X0, twof(X0)), color="muted", width=style.CONSTR, dash="dashed")
    b.point((X0, f(X0)), r=1.6)
    b.point((X0, twof(X0)), color="accent", r=1.9)
    b.label((0.62, f(0.62)), "f", pos="below left")
    b.label((0.45, twof(0.45)), "2f", pos="above right", color="accent")
    b.label((1, 0), "1", pos="below", size="footnotesize")
    b.caption = "a function on [0, 1]"
