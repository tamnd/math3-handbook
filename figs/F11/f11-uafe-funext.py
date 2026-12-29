"""F11, Chapter 4, fig:uafe-funext. The retract in the proof of weak function extensionality.

On the left the base A is a line and the total space Sigma P is a row of columns P(x) over points of A, with the
projection pr_1 down to A. A dependent function f is a choice of one point in each column, and its graph
x -> (x, f(x)) runs through the columns. A point (g, p) of the fiber F gives at x a point pr_2(g(x)) in the column
over pr_1(g(x)), and a path happly(p)(x) from pr_1(g(x)) to x in A; transport along it moves the point into the
column over x. On the right, the maps phi and psi go from the product to F and back, and their composite is the
identity. The program checks that the graph meets each column once and that the moved point lands in its column.
"""

import numpy as np

from f11uafe import bezier, shorten
from mhb.figlib import figure

W, H = 5.3, 2.6
XS = [0.5, 1.0, 1.5, 2.0, 2.5]
Y0, Y1, BASE = 0.95, 2.25, 0.45
F = [1.55, 1.85, 1.7, 1.95, 1.6]
GRAPH = np.array(list(zip(XS, F)))
assert all(Y0 < y < Y1 for y in F) and len(GRAPH) == len(XS)
X, XP = XS[3], XS[4]
G = np.array([XP, 1.2])
MOVED = np.array([X, 1.3])
assert G[0] == XP and MOVED[0] == X and Y0 < G[1] < Y1 and Y0 < MOVED[1] < Y1
BASEPATH = bezier((XP, BASE), ((X + XP) / 2, BASE - 0.22), (X, BASE))
RIGHT = 4.3
NODES = {"top": (RIGHT, 2.15), "mid": (RIGHT, 1.35), "bot": (RIGHT, 0.55)}
ALT = ("Left: a horizontal line labelled A with five vertical columns above it, together labelled Sigma P, and an "
       "arrow pr 1 from the columns down to A. A curve through one point of each column is labelled x maps to x, "
       "f of x. In the column over a point labelled pr 1 of g of x lies a point labelled pr 2 of g of x. A short "
       "path in A, labelled happly of p at x, goes from that point to the point x, and a dashed arrow labelled "
       "transport moves the point into the column over x. Right: the product of P, an arrow phi down to F, an "
       "arrow psi down to the product again, and a curved arrow labelled id from the top to the bottom.")


@figure("f11-uafe-funext", size=(W, H), alt=ALT)
def funext(c):
    c.view(0, W, 0, H)
    c.segment((0.25, BASE), (2.85, BASE), color="ink", width=0.8)
    c.label((2.85, BASE), "A", pos="right", size="footnotesize")
    for x in XS:
        c.segment((x, Y0), (x, Y1), color="light", width=3.0)
    c.label((0.25, 2.45), r"\Sigma P", pos="center", size="footnotesize")
    c.label((XS[-1], Y1), "P(x)", pos="above right", size="scriptsize")
    c.arrow((3.3, 1.0), (3.3, BASE + 0.12), color="ink", width=0.7)
    c.label((3.3, 0.78), r"\mathrm{pr}_1", pos="right", size="scriptsize")
    c.curve(GRAPH, color="series1", width=0.9)
    for p in GRAPH:
        c.point(p, color="series1", r=1.5)
    c.label(GRAPH[-1], r"x \mapsto (x, f(x))", pos="right", color="series1", size="scriptsize", gap=3.5)
    c.point(G, color="series2", r=1.5)
    c.label(G, r"\mathrm{pr}_2(g(x))", pos="right", color="series2", size="scriptsize", gap=3.0)
    a, b = shorten(G, MOVED, 0.06)
    c.arrow(a, b, color="series2", width=0.7, dash="dashed")
    c.point(MOVED, color="series2", r=1.5)
    c.label((a + b) / 2, r"\mathrm{transport}", pos="below", color="series2", size="scriptsize", halo=True)
    c.curve(BASEPATH, color="series2", width=0.8)
    c.path([BASEPATH[-2], BASEPATH[-1]], color="series2", width=0.8, arrow="->")
    c.point((X, BASE), "x", pos="above left", size="scriptsize")
    c.point((XP, BASE), r"\mathrm{pr}_1(g(x))", pos="above right", size="scriptsize")
    c.label(BASEPATH[len(BASEPATH) // 2], r"\mathrm{happly}(p)(x)", pos="below", color="series2",
            size="scriptsize")
    c.label(NODES["top"], r"\textstyle\prod_{x : A} P(x)", pos="center", size="footnotesize")
    c.label(NODES["mid"], "F", pos="center", size="footnotesize")
    c.label(NODES["bot"], r"\textstyle\prod_{x : A} P(x)", pos="center", size="footnotesize")
    c.arrow((RIGHT, 1.98), (RIGHT, 1.52), color="ink", width=0.7)
    c.label((RIGHT, 1.75), r"\varphi", pos="left", size="scriptsize")
    c.arrow((RIGHT, 1.18), (RIGHT, 0.72), color="ink", width=0.7)
    c.label((RIGHT, 0.95), r"\psi", pos="left", size="scriptsize")
    arc = bezier((RIGHT + 0.55, 2.05), (RIGHT + 1.05, 1.35), (RIGHT + 0.55, 0.65))
    c.curve(arc[:-1], color="series1", width=0.8)
    c.path([arc[-2], arc[-1]], color="series1", width=0.8, arrow="->")
    c.label(arc[len(arc) // 2], r"\mathrm{id}", pos="right", color="series1", size="scriptsize")
