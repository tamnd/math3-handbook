"""A15, Chapter 3, fig:schz-induction. The two cases in the proof of the Schur-Zassenhaus theorem as diagrams of subgroups."""

from mhb.figlib import FULL, figure

LEFT = {"G": (0, 3.4), "N": (-1.5, 2.3), "M": (1.5, 2.3), r"N \cap M": (0, 1.2), "H": (2.4, 1.0), "1": (0.9, -0.1)}
LEFT_LINES = [("N", "G", "m"), ("M", "G", ""), (r"N \cap M", "N", ""), (r"N \cap M", "M", "m"), ("H", "M", ""),
              ("1", r"N \cap M", ""), ("1", "H", "m")]
RIGHT = {"G": (0, 3.4), "N": (-1.5, 2.3), "K": (1.5, 2.3), "Z": (0, 1.2), "H": (2.4, 1.0), "1": (0.9, -0.1)}
RIGHT_LINES = [("N", "G", "m"), ("K", "G", ""), ("Z", "N", ""), ("Z", "K", "m"), ("H", "K", ""), ("1", "Z", ""), ("1", "H", "m")]
# The indices agree for a sample: |N| = 12, m = 5, |N : N cap M| = 4 on the left and |Z| = 2 on the right.
for lines, order in ((LEFT_LINES, {"G": 60, "N": 12, "M": 15, r"N \cap M": 3, "H": 5, "1": 1}),
                     (RIGHT_LINES, {"G": 60, "N": 12, "K": 10, "Z": 2, "H": 5, "1": 1})):
    assert all((order[b] // order[a] == 5) == (t == "m") for a, b, t in lines)
ALT = ("Two diagrams of six subgroups with lines from a subgroup to a larger one. Left: G at the top, below it N and M, below both the "
       "intersection of N and M, then H below M, and 1 at the bottom. Right: the same with K in place of M and Z in place of the "
       "intersection. In both diagrams three lines are thick and have the index m: from N to G, from the lower middle group up to M or K, "
       "and from 1 to H.")


@figure("a15-schz-induction", size=(FULL, 2.6), alt=ALT)
def induction(c):
    for x0, nodes, lines in ((0, LEFT, LEFT_LINES), (6.2, RIGHT, RIGHT_LINES)):
        for a, b, t in lines:
            (x1, y1), (x2, y2) = nodes[a], nodes[b]
            dx, dy = x2 - x1, y2 - y1
            s = 0.26 / abs(dy)
            p, q = (x0 + x1 + s * dx, y1 + s * dy), (x0 + x2 - s * dx, y2 - s * dy)
            c.segment(p, q, color="accent" if t else "muted", width=2.2 if t else 0.8)
            if t:
                pos = "above left" if (a, b) == ("N", "G") else "below right"
                c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), t, pos=pos, size="small")
        for k, (x, y) in nodes.items():
            c.label((x0 + x, y), k, pos="center")
