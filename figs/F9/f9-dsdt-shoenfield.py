"""F9, Chapter 11, fig:dsdt-shoenfield. A well-founded tree and the ordinals of its nodes."""

from mhb.figlib import FULL, figure

NODES = {0: (), 1: (0,), 2: (1,), 3: (0, 0), 4: (0, 1), 5: (0, 0, 0)}
assert all(len(t) <= i for i, t in NODES.items())
# The ordinals h(i), as pairs (a, b) for omega times a plus b.
H = {0: (1, 1), 1: (1, 0), 2: (0, 1), 3: (0, 2), 4: (0, 0), 5: (0, 1)}
EDGES = [(i, j) for i, s in NODES.items() for j, t in NODES.items() if len(t) == len(s) + 1 and t[:len(s)] == s]
assert len(EDGES) == 5 and all(H[j] < H[i] for i, j in EDGES)
HEIGHT = {(0, 0): 0.0, (0, 1): 0.7, (0, 2): 1.4, (1, 0): 3.0, (1, 1): 3.7}
NAME = {(0, 0): "0", (0, 1): "1", (0, 2): "2", (1, 0): r"\omega", (1, 1): r"\omega + 1"}
PLACE = {0: (1.9, 3.7), 1: (0.9, 2.5), 2: (3.0, 2.5), 3: (0.2, 1.3), 4: (1.7, 1.3), 5: (0.2, 0.1)}
SIDE = {0: "right", 1: "left", 2: "right", 3: "left", 4: "right", 5: "left"}
SHIFT = 7.2

ALT = ("Left: a tree with the root t0 at the top. Below t0 are t1 and t2, below t1 are t3 and t4, and below t3 is t5. "
       "Right: an axis with the marks 0, 1, 2, omega and omega plus 1. The same six nodes are drawn at the height of "
       "their ordinals: t0 at omega plus 1, t1 at omega, t3 at 2, t2 and t5 at 1, and t4 at 0.")


@figure("f9-dsdt-shoenfield", size=(FULL * 0.95, 2.5), alt=ALT)
def shoenfield(c):
    c.label((1.6, 4.35), r"T_{x, y}", pos="center", size="footnotesize")
    c.label((SHIFT + 1.6, 4.35), r"h(i)", pos="center", size="footnotesize")
    right = {i: (SHIFT + PLACE[i][0], HEIGHT[H[i]]) for i in NODES}
    c.arrow((SHIFT - 1.4, -0.2), (SHIFT - 1.4, 4.4), color="ink", width=0.8)
    for h, y in HEIGHT.items():
        c.segment((SHIFT - 1.4, y), (SHIFT + 3.6, y), color="light", width=0.6)
        c.segment((SHIFT - 1.5, y), (SHIFT - 1.3, y), color="ink", width=0.8)
        c.label((SHIFT - 1.5, y), NAME[h], pos="left", size="footnotesize", gap=3)
    c.label((SHIFT - 1.5, 2.2), r"\vdots", pos="left", size="footnotesize", gap=5)
    for at in (PLACE, right):
        for i, j in EDGES:
            c.segment(at[i], at[j], color="accent", width=1.1)
        for i in NODES:
            c.point(at[i], color="ink", r=2.1)
            c.label(at[i], "t_%d" % i, pos=SIDE[i], size="footnotesize", gap=4)
    c.arrow((3.7, 1.9), (4.7, 1.9), color="muted", width=0.9)
