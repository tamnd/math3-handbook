"""N9, Chapter 9, fig:phj-duality. The graph of H(p) = p^2/2 + p^4/8 and L(q) for q = 3/2.

The program checks H'(1) = 3/2 and that the largest value of pq - H(p) is 7/8, at p = 1.
"""

from mhb.figlib import FULL, figure


def h(p):
    return p * p / 2 + p**4 / 8


Q, L = 1.5, 7 / 8
assert abs(1 + 1**3 / 2 - Q) < 1e-12 and abs(Q - h(1) - L) < 1e-12
assert max(range(-300, 301), key=lambda k: Q * k / 100 - h(k / 100)) == 100

ALT = ("The convex graph of H over a p axis. A line of slope q goes through the origin and rises above the graph. At one "
       "value of p a thick vertical segment joins the graph and the line. A dashed parallel line touches the graph there "
       "and meets the vertical axis below the origin.")


@figure("n9-phj-duality", size=(FULL * 0.65, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-1.7, 2.2, -1.5, 3.0, xlabel="p", ylabel="", xticks=[1], yticks=[], over=0.2)
    c.function(h, -1.7, 1.79, n=160, color="accent", width=1.6)
    c.segment((-0.8, -0.8 * Q), (1.95, 1.95 * Q), color="series1", width=1.0)
    c.segment((-0.35, -0.35 * Q - L), (2.1, 2.1 * Q - L), color="series1", width=1.0, dash="dashed")
    c.segment((1, h(1)), (1, Q), color="ink", width=1.8)
    c.point((1, h(1)), color="ink", r=1.4)
    c.point((1, Q), color="ink", r=1.4)
    c.point((0, -L), color="ink", r=1.4)
    c.label((1, (h(1) + Q) / 2 - 0.1), "L(q)", pos="right", gap=3, halo=True)
    c.label((0, -L), "-L(q)", pos="left", gap=4)
    c.label((-1.6, h(-1.6)), "H", pos="left", color="accent", gap=3)
    c.label((1.95, 1.95 * Q), "pq", pos="right", color="series1", gap=3)
