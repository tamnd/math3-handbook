"""D7, Chapter 11, fig:glim-dominating-vertex. The order of the random choices in the proof of the theorem of Conlon,
Fox and Sudakov: first the vertex a0 that is adjacent to all of B, then B, then the other vertices of A.
"""

from mhb.figlib import FULL, figure, style

A = {0: (0, 2.0), 1: (-1.35, 0), 2: (1.35, 0)}
B = {j: (1.1 * (j - 2.5), 1.0) for j in (1, 2, 3, 4)}
NEW = {1: (1, 2, 3), 2: (3, 4)}
assert all(set(n) <= set(B) for n in NEW.values()) and len(B) + sum(map(len, NEW.values())) == 9

ALT = ("Three pictures of the same seven dots: a0 at the top, b1 to b4 in a row below it, and a1 and a2 in a third "
       "row. Left: only a0 is black, the others are gray rings, and there are no lines. Middle: b1 to b4 are black too "
       "and joined to a0 by red lines. Right: all dots are black. a1 is joined to b1, b2 and b3, and a2 to b3 and b4 by "
       "red lines, and the lines from a0 are gray.")


@figure("d7-glim-dominating-vertex", size=(FULL, 2.0), panels=3, alt=ALT)
def draw(*panels):
    for s, c in enumerate(panels):
        if s:
            for p in B.values():
                c.segment(A[0], p, color="series5" if s == 1 else "muted", width=style.CURVE if s == 1 else style.AXIS)
        if s == 2:
            for i, near in NEW.items():
                for j in near:
                    c.segment(A[i], B[j], color="series5", width=style.CURVE)
        c.point(A[0], "a_0", pos="above", r=2.4)
        for j, p in B.items():
            c.point(p, f"b_{j}", pos="left" if j < 3 else "right", r=2.4, hollow=not s, color="ink" if s else "muted")
        for i in NEW:
            c.point(A[i], f"a_{i}", pos="below", r=2.4, hollow=s < 2, color="ink" if s == 2 else "muted")
