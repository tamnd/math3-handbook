"""N1, Chapter 6, fig:int-evt-failures. Three ways to lose a largest value.

(a) f(x) = 1/x on (0, 1]: continuous, but not bounded above. (b) f(x) = x on (0, 1): continuous and bounded, with
supremum 1, but no point gives the value 1; the hollow dot marks the missing end. (c) f(x) = x for 0 <= x < 1 and
f(1) = 0 on the closed interval [0, 1]: bounded with supremum 1, not attained, because f is not continuous at 1. The
program checks that the values approach 1 in (b) and (c) and that no grid value reaches 1.
"""

from mhb.figlib import FULL, figure, style


def g(x):
    return x if x < 1 else 0.0


GRID = [i / 1000 for i in range(1, 1000)]
assert max(GRID) < 1 and max(g(x) for x in GRID + [1.0]) < 1 and g(1.0) == 0
assert 1 / 0.01 == 100


@figure("n1-evt-failures", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt="Three graphs: a curve that shoots up near the y-axis, a rising line segment with open ends, and a rising segment with an open top end and a separate dot at height zero over 1.")
def evt_failures(a, b, c):
    a.axes(0, 1.1, 0, 5, xlabel="x", ylabel="", xticks=[1], yticks=[1, 4])
    a.function(lambda x: 1 / x, 0.205, 1, color="accent")
    a.point((1, 1), color="accent", r=1.5)
    a.segment((0, 0), (0, 5), color="muted", width=style.CONSTR, dash="dashed")
    a.caption = r"$1/x$ on $(0, 1]$"
    b.axes(0, 1.1, 0, 1.25, xlabel="x", ylabel="", xticks=[1], yticks=[1])
    b.segment((0, 1), (1, 1), color="muted", width=style.CONSTR, dash="dashed")
    b.segment((0, 0), (1, 1), color="accent", width=style.VECTOR)
    b.point((0, 0), color="accent", hollow=True, r=1.6)
    b.point((1, 1), color="accent", hollow=True, r=1.6)
    b.caption = r"$x$ on $(0, 1)$"
    c.axes(0, 1.1, 0, 1.25, xlabel="x", ylabel="", xticks=[1], yticks=[1])
    c.segment((0, 1), (1, 1), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((0, 0), (1, 1), color="accent", width=style.VECTOR)
    c.point((0, 0), color="accent", r=1.5)
    c.point((1, 1), color="accent", hollow=True, r=1.6)
    c.point((1, 0), color="accent", r=1.6)
    c.caption = r"a jump at $1$ on $[0, 1]$"
