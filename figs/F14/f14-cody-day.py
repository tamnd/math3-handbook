"""F14, Chapter 8, fig:cody-day. An element [h; x, y] of a Day convolution, for trees on finite sets.

The program carries the edges of both trees along the bijection h and checks that the result is a pair of trees on a
partition of the target.
"""

from mhb.figlib import FULL, figure, tint

X = {"1": (0.0, 0.0), "2": (-0.6, 1.0), "3": (0.6, 1.0)}
XE = [("1", "2"), ("1", "3")]
Y = {"1": (0.0, 0.0), "2": (0.0, 1.0)}
YE = [("1", "2")]
H = {("x", "1"): "q", ("x", "2"): "p", ("x", "3"): "s", ("y", "1"): "t", ("y", "2"): "r"}
assert sorted(H.values()) == list("pqrst") and len(XE) == len(X) - 1 and len(YE) == len(Y) - 1

ALT = ("Left: two trees in two boxes. The tree x has the vertices 1, 2, 3, with edges from 1 to 2 and from 1 to 3. The "
       "tree y has the vertices 1 and 2 and one edge. An arrow with the name h goes to the right. Right: the same two "
       "trees in one box, with new labels. The first one has the edges from q to p and from q to s, and the second "
       "one has the edge from t to r.")


def tree(c, places, edges, x0, name, color):
    at = {k: (x0 + p[0], p[1]) for k, p in places.items()}
    for u, v in edges:
        c.segment(at[u], at[v], color=color, width=1.3)
    for k, p in at.items():
        c.point(p, color=color, r=2.4)
        c.label(p, name(k), pos="below" if p[1] == 0 else "above", size="small", color=color)


@figure("f14-cody-day", size=(FULL, 2.1), alt=ALT)
def day(c):
    for x0, x1 in ((-1.0, 1.0), (1.3, 2.5), (5.0, 8.4)):
        c.rounded_rect(x0, -0.5, x1, 1.5, 0.2, color=None, fill=tint("accent"))
    tree(c, X, XE, 0.0, lambda k: k, "ink")
    tree(c, Y, YE, 1.9, lambda k: k, "accent")
    tree(c, X, XE, 6.0, lambda k: H["x", k], "ink")
    tree(c, Y, YE, 7.7, lambda k: H["y", k], "accent")
    c.arrow((2.9, 0.5), (4.6, 0.5))
    c.label((3.75, 0.5), r"h \colon a \otimes b \to c", pos="above", size="footnotesize")
    c.label((0.0, -0.6), r"x \in F(a)", pos="below", size="small")
    c.label((1.9, -0.6), r"y \in G(b)", pos="below", size="small", color="accent")
    c.label((6.7, -0.6), r"[h; x, y] \in (F * G)(c)", pos="below", size="small")
