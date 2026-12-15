"""N2, Chapter 5, fig:chain-tree.

The tree of the variables for z = f(x, y) with x = x(s, t) and y = y(s, t): z on top, x and y below it, and s and t
below each of x and y. Each edge carries a partial derivative. The two paths from z to s are in the accent colour.

The method: the program lists the paths from z to s and checks that there are two, one through x and one through y,
which are the two terms of dz/ds.
"""

from mhb.figlib import figure

NODES = {"z": (0, 2), "x": (-1.3, 1), "y": (1.3, 1), "xs": (-1.9, 0), "xt": (-0.7, 0), "ys": (0.7, 0),
         "yt": (1.9, 0)}
EDGES = [("z", "x", r"\frac{\partial z}{\partial x}"), ("z", "y", r"\frac{\partial z}{\partial y}"),
         ("x", "xs", r"\frac{\partial x}{\partial s}"), ("x", "xt", r"\frac{\partial x}{\partial t}"),
         ("y", "ys", r"\frac{\partial y}{\partial s}"), ("y", "yt", r"\frac{\partial y}{\partial t}")]
PATHS = [("z", m, m[0] + "s") for m in ("x", "y")]
assert len(PATHS) == 2 and all((a, b) in [(e[0], e[1]) for e in EDGES] for p in PATHS for a, b in zip(p, p[1:]))
ON = {(a, b) for p in PATHS for a, b in zip(p, p[1:])}
ALT = ("A tree. The top node z has two branches to x and y. Each of x and y has two branches to s and t. Each "
       "branch is labelled with a partial derivative, such as dz/dx or dx/ds. The two paths from z down to s, one "
       "through x and one through y, are drawn in colour.")


@figure("n2-chain-tree", size=(3.0, 2.1), alt=ALT)
def chain_tree(c):
    for a, b, lab in EDGES:
        on = (a, b) in ON
        pa, pb = NODES[a], NODES[b]
        c.segment((pa[0], pa[1] - 0.17), (pb[0], pb[1] + 0.17), color="accent" if on else "muted",
                  width=1.2 if on else 0.6)
        mid = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2)
        c.label(mid, lab, pos="above left" if pb[0] < pa[0] else "above right", size="footnotesize", gap=4,
                color="accent" if on else "muted")
    for k, p in NODES.items():
        c.label(p, k[-1], pos="center")
