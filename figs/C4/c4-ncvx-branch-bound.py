"""C4, Chapter 12, fig:ncvx-branch-bound. Branch and bound on a small integer program.

The program is: maximize 5 x1 + 4 x2 subject to x1 + x2 <= 5, 10 x1 + 6 x2 <= 45, x >= 0 and x integer. The left panel
draws the polygon of the linear relaxation, its integer points, the optimum (15/4, 5/4) of the relaxation, and the
two parts x1 <= 3 and x1 >= 4 of the first branching. The right panel draws the tree of depth-first branch and bound,
as TestBranchBound in examples/C4/nonconvex finds it with the simplex method. The program solves each relaxation again
in exact arithmetic by its vertices and checks the five nodes: (15/4, 5/4) with 95/4, branch; (3, 2) with 23, an
integer point; (4, 5/6) with 70/3, branch; (9/2, 0) with 45/2, pruned by the bound 23; and an empty polygon. It also
checks that 23 is the best value of the integer points."""

from fractions import Fraction as F

from _c4ncvx import lp2
from mhb.figlib import FULL, figure

C = (5, 4)
ROWS = [(1, 1, 5), (10, 6, 45), (-1, 0, 0), (0, -1, 0)]
NODES = [
    ("root", [], (F(95, 4), (F(15, 4), F(5, 4)))),
    ("x1<=3", [(1, 0, 3)], (F(23), (F(3), F(2)))),
    ("x1>=4", [(-1, 0, -4)], (F(70, 3), (F(4), F(5, 6)))),
    ("x2<=0", [(-1, 0, -4), (0, 1, 0)], (F(45, 2), (F(9, 2), F(0)))),
    ("x2>=1", [(-1, 0, -4), (0, -1, -1)], None),
]
for _, extra, want in NODES:
    assert lp2(C, ROWS + extra) == want
BEST = max(5 * a + 4 * b for a in range(6) for b in range(8) if a + b <= 5 and 10 * a + 6 * b <= 45)
assert BEST == 23

INTS = [(a, b) for a in range(6) for b in range(6) if a + b <= 5 and 10 * a + 6 * b <= 45]

ALT = ("Left: the polygon with the vertices (0, 0), (4.5, 0), (3.75, 1.25) and (0, 5), with its integer points as "
       "dots. The optimum (15/4, 5/4) of the relaxation is a hollow dot. The strip 3 < x1 < 4, which the branching "
       "removes, is left white; the part with x1 <= 3 is shaded and has its best point at (3, 2); the part with "
       "x1 >= 4 is a thin triangle with the vertex (4, 5/6). Right: the tree. The root (value 95/4) branches on x1; "
       "the child x1 <= 3 gives the integer point (3, 2) of value 23; the child x1 >= 4 (value 70/3) branches on "
       "x2; its child x2 <= 0 has the value 45/2, below 23, and is pruned; its child x2 >= 1 is infeasible.")


@figure("c4-ncvx-branch-bound", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1.5), alt=ALT)
def tree(a, b):
    a.view(-0.6, 5.6, -0.7, 5.6)
    a.region([(0, 0), (3, 0), (3, 2), (0, 5)], color="series1", k=0.8)
    a.region([(4, 0), (4.5, 0), (4, F(5, 6))], color="series2", k=0.6)
    a.polygon([(0, 0), (4.5, 0), (3.75, 1.25), (0, 5)], color="ink", width=0.7)
    a.axes(0, 5, 0, 5, xlabel="x_1", ylabel="x_2", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 3, 4, 5], over=0.3)
    a.segment((3, 0), (3, 2.3), color="muted", width=0.5, dash="dashed")
    a.segment((4, 0), (4, 0.95), color="muted", width=0.5, dash="dashed")
    for p in INTS:
        a.point(p, color="muted", r=1.0)
    a.point((3.75, 1.25), color="ink", hollow=True, r=1.8)
    a.point((3, 2), color="series3", r=1.9)
    a.label((3, 2), "(3, 2)", pos="above right", size="footnotesize")
    a.label((3.75, 1.25), r"(\tfrac{15}{4}, \tfrac54)", pos="right", size="footnotesize")
    a.caption = "the relaxation and the first branching"
    b.view(-3.3, 3.5, -2.75, 0.45)
    pos = {0: (0, 0), 1: (-1.7, -1.2), 2: (1.3, -1.2), 3: (0.05, -2.4), 4: (2.55, -2.4)}
    edges = [(0, 1, r"x_1 \le 3"), (0, 2, r"x_1 \ge 4"), (2, 3, r"x_2 \le 0"), (2, 4, r"x_2 \ge 1")]
    for p, q, text in edges:
        (x0, y0), (x1, y1) = pos[p], pos[q]
        b.segment((x0, y0 - 0.22), (x1, y1 + 0.22), color="muted", width=0.6)
        b.label(((x0 + x1) / 2, (y0 + y1) / 2), text, pos="left" if x1 < x0 else "right", size="footnotesize",
                halo=True)
    boxes = {0: (r"95/4", "branch", "ink"), 1: (r"23", "integer", "series3"), 2: (r"70/3", "branch", "ink"),
             3: (r"45/2", "bound", "series2"), 4: (r"", "infeasible", "series2")}
    for i, (val, fate, col) in boxes.items():
        x, y = pos[i]
        b.rounded_rect(x - 0.78, y - 0.22, x + 0.78, y + 0.22, 0.08, color=col, width=0.7)
        b.text((x, y), (f"{val}, {fate}" if val else fate), size="footnotesize")
    b.caption = "the tree, explored depth first"
