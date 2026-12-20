"""G1, Chapter 11, fig:cplt-opening. The tree of finite sequences of natural numbers, and one infinite branch.

The root () has the children 0, 1, 2, 3 and a gap for the rest. The node 1 has the children 10, 11, 12, and the
node 10 has the children 100, 101, 102. The path () -> 1 -> 10 -> 102 is bold and ends in an arrow, the start of
the point x = (1, 0, 2, ...) of N^N. A shaded triangle under the node s = 10 stands for the cylinder N_s. The
program checks that each drawn child lies one level below its parent.
"""

from mhb.figlib import FULL, figure

LEVEL = {0: 3.0, 1: 2.0, 2: 1.0, 3: 0.0}
NODES = {
    "": (0.0, 3.0),
    "0": (-3.3, 2.0), "1": (-1.5, 2.0), "2": (0.6, 2.0), "3": (2.4, 2.0),
    "10": (-2.6, 1.0), "11": (-1.5, 1.0), "12": (-0.4, 1.0),
    "100": (-3.4, 0.0), "101": (-2.6, 0.0), "102": (-1.8, 0.0),
}
PATH = ["", "1", "10", "102"]
for s, (x, y) in NODES.items():
    assert y == LEVEL[len(s)]
    if s:
        assert s[:-1] in NODES
ALT = ("A tree drawn from a root at the top. The root has children labelled 0, 1, 2 and 3, followed by dots. The "
       "child 1 has children 10, 11 and 12, and the child 10 has children 100, 101 and 102, each followed by dots. "
       "A bold path runs from the root through 1 and 10 to 102 and continues downward as an arrow labelled x. A "
       "shaded triangle below the node 10 is labelled N_s.")


@figure("g1-cplt-opening", size=(FULL * 0.9, 2.3), aspect="auto", alt=ALT)
def opening(c):
    sx, sy = NODES["10"]
    c.region([(sx, sy - 0.15), (sx - 1.35, -0.75), (sx + 1.5, -0.75)], color="accent", k=0.85, edge="accent",
             width=0.4)
    c.label((sx - 0.75, -0.5), "N_s", pos="center", size="footnotesize", color="accent")
    for s, p in NODES.items():
        if s:
            q = NODES[s[:-1]]
            bold = s in PATH
            c.segment(q, p, color="accent" if bold else "muted", width=1.6 if bold else 0.6)
    c.arrow(NODES["102"], (-1.65, -0.65), color="accent", width=1.6)
    c.label((-1.65, -0.6), "x", pos="right", size="footnotesize", color="accent")
    for s, p in NODES.items():
        c.point(p, r=1.6, color="ink")
        # 1, 10 and 100 sit where a branch leaves up and to the right, so their labels go above left
        pos = "above" if not s else "above left" if s in ("1", "10", "100") else "above right"
        c.label(p, "()" if s == "" else s, pos=pos, size="scriptsize")
    c.text((3.4, 2.0), "...", pos="center", size="footnotesize")
    c.text((0.5, 1.0), "...", pos="center", size="footnotesize")
    c.text((-1.0, 0.0), "...", pos="center", size="footnotesize")
    c.label((sx, sy), "s", pos="left", size="scriptsize", color="accent")
    c.view(-4.0, 4.0, -0.95, 3.4)
