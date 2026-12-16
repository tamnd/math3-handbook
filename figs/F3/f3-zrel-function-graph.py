"""F3, Chapter 2, fig:zrel-function-graph. The function f from A = {1, 2, 3} to B = {x, y} with f(1) = x, f(2) = y,
f(3) = x, as arrows and as the set of its pairs inside A x B.

The program checks that the set of pairs has exactly one pair with each first coordinate, which is the condition
of the definition of a function.
"""

from mhb.figlib import FULL, figure

A, B = [1, 2, 3], ["x", "y"]
F = {(1, "x"), (2, "y"), (3, "x")}
assert all(sum(1 for (u, _) in F if u == a) == 1 for a in A)
assert all(v in B for (_, v) in F)

ALT = ("Two panels. Left: three dots 1, 2, 3 in a column for A and two dots x, y in a column for B, with arrows from "
       "1 to x, from 2 to y and from 3 to x. Right: a grid of six dots for the pairs of A times B, with A along the "
       "horizontal axis and B along the vertical axis. The three dots (1, x), (2, y) and (3, x) are filled in the "
       "accent colour and the other three are hollow. Each column has exactly one filled dot.")


@figure("f3-zrel-function-graph", size=(FULL * 0.9, 1.7), panels=2, alt=ALT)
def function_graph(l, r):
    ya = {1: 0.8, 2: 0.0, 3: -0.8}
    yb = {"x": 0.4, "y": -0.4}
    for (u, v) in sorted(F):
        l.arrow((0.12, ya[u]), (1.88, yb[v]), width=0.6)
    for a in A:
        l.point((0, ya[a]), str(a), pos="left")
    for b in B:
        l.point((2, yb[b]), b, pos="right")
    l.label((0, 1.2), "A", pos="above")
    l.label((2, 1.2), "B", pos="above")
    l.caption = r"$f \colon A \to B$"
    xs = {1: 0.6, 2: 1.4, 3: 2.2}
    ys = {"x": -0.4, "y": 0.4}
    r.segment((0.1, -0.9), (2.7, -0.9), color="muted", width=0.5)
    r.segment((0.1, -0.9), (0.1, 0.9), color="muted", width=0.5)
    for a in A:
        r.label((xs[a], -0.9), str(a), pos="below", size="small")
        for b in B:
            on = (a, b) in F
            r.point((xs[a], ys[b]), color="accent" if on else "muted", hollow=not on)
    for b in B:
        r.label((0.1, ys[b]), b, pos="left", size="small")
    r.label((2.7, -0.9), "A", pos="right", size="small")
    r.label((0.1, 0.9), "B", pos="above", size="small")
    r.caption = r"$f \subseteq A \times B$"
