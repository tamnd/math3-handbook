"""C24, Chapter 3, fig:obsv-four-parts. The four parts of a system and the only path from u to y.

The arrows are read off the zero pattern of the block form (eq:obsv-four-parts): box j acts on box i (i != j) when the
block A_ij can be nonzero, the control enters box i when B_i can be nonzero, and box j acts on y when C_j can be
nonzero. The program builds the arrows from that pattern, checks that the boxes 2 and 4 are the only boxes that the
output reads, and checks by a search in the graph that every path from u to y passes through box 2 and never through
the boxes 1 or 3.
"""

from mhb.figlib import figure

# zero pattern of S^-1 A S (1 = may be nonzero), of S^-1 B and of C S
APAT = [[1, 1, 1, 1], [0, 1, 0, 1], [0, 0, 1, 1], [0, 0, 0, 1]]
BPAT = [1, 1, 0, 0]
CPAT = [0, 1, 0, 1]
EDGES = {("u", i + 1) for i in range(4) if BPAT[i]}
EDGES |= {(j + 1, i + 1) for i in range(4) for j in range(4) if i != j and APAT[i][j]}
EDGES |= {(j + 1, "y") for j in range(4) if CPAT[j]}
assert EDGES == {("u", 1), ("u", 2), (2, 1), (3, 1), (4, 1), (4, 2), (4, 3), (2, "y"), (4, "y")}


def paths(a, b, seen=()):
    if a == b:
        return [[b]]
    out = []
    for (p, q) in EDGES:
        if p == a and q not in seen:
            out += [[a] + rest for rest in paths(q, b, seen + (a,))]
    return out


PATHS = paths("u", "y")
assert PATHS == [["u", 2, "y"]]

CENTRE = {1: (2.0, 0.0), 2: (2.0, 1.5), 3: (4.0, 0.0), 4: (4.0, 1.5)}
W, H = 0.5, 0.35

ALT = ("Four boxes in two rows. The top row has box 2 on the left and box 4 on the right; the bottom row has box 1 "
       "below box 2 and box 3 below box 4. The control u on the left has arrows into box 2 and box 1. Arrows go from "
       "box 2 down to box 1, from box 3 left to box 1, from box 4 left to box 2, from box 4 down to box 3, and from "
       "box 4 to box 1. Box 4 has an arrow to the output y on the right, and a line from the top of box 2 joins it. "
       "The path from u through box 2 to y is in colour.")


@figure("c24-obsv-four-parts", size=(4.0, 2.2), aspect="equal", alt=ALT)
def four_parts(a):
    a.view(-0.1, 6.3, -0.55, 2.75)
    for k, (x, y) in CENTRE.items():
        a.rounded_rect(x - W, y - H, x + W, y + H, 0.08, color="accent" if k == 2 else "ink",
                       width=1.2 if k == 2 else 0.8)
        a.label((x, y), str(k), pos="center", color="accent" if k == 2 else "ink")
    a.point((0.5, 0.75), r=1.2)
    a.label((0.5, 0.75), "u", pos="left", gap=4)
    a.arrow((0.5, 0.75), (2.0 - W, 1.5), color="accent", width=1.2)
    a.arrow((0.5, 0.75), (2.0 - W, 0.0))
    a.arrow((2.0, 1.5 - H), (2.0, H))
    a.arrow((4.0 - W, 0.0), (2.0 + W, 0.0))
    a.arrow((4.0 - W, 1.5), (2.0 + W, 1.5))
    a.arrow((4.0, 1.5 - H), (4.0, H))
    a.arrow((4.0 - W, 1.5 - H), (2.0 + W, H))
    a.segment((4.0 + W, 1.5), (5.2, 1.5))
    a.path([(2.0, 1.5 + H), (2.0, 2.45), (5.2, 2.45), (5.2, 1.5)], color="accent", width=1.2)
    a.point((5.2, 1.5), r=1.6, color="accent")
    a.arrow((5.2, 1.5), (5.9, 1.5), color="accent", width=1.2)
    a.label((5.9, 1.5), "y", pos="right", gap=3)
