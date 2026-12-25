"""A10, Chapter 4, fig:drvf-circle. Two closed arcs that cover the circle and meet in the points p and q.

Constants x and y on the arcs differ by x - y at both points. The program checks over Z/5 that the differences are the
diagonal, that the cokernel has as many elements as Z/5, and that v - u is one to one on it.
"""

from mhb.figlib import FULL, figure

N = 5
image = {((x - y) % N, (x - y) % N) for x in range(N) for y in range(N)}
assert image == {(a, a) for a in range(N)}
classes = {}
for u in range(N):
    for v in range(N):
        classes.setdefault((v - u) % N, set()).add(frozenset(((u + a) % N, (v + a) % N) for a, _ in image))
assert len(classes) == N and all(len(s) == 1 for s in classes.values())

ALT = ("Left: a circle made of a colored left arc Z1 and a black right arc Z2. They meet at the top in p and at the "
       "bottom in q. Right: the two arcs drawn apart, with the constant x at the left arc and the constant y at the "
       "right arc, with dashed lines between their ends at p and at q, and x minus y written at both lines.")


@figure("a10-drvf-circle", size=(FULL, 2.4), alt=ALT)
def circle(c):
    c.arc((0, 0), 1.0, 90, 270, color="accent", width=1.2)
    c.arc((0, 0), 1.0, -90, 90, color="ink", width=1.2)
    c.point((0, 1.0), "p", pos="above", r=2.0)
    c.point((0, -1.0), "q", pos="below", r=2.0)
    c.label((-1.0, 0), "Z_1", pos="left", color="accent")
    c.label((1.0, 0), "Z_2", pos="right")
    a, b = 3.6, 5.0
    c.arc((a, 0), 1.0, 90, 270, color="accent", width=1.2)
    c.arc((b, 0), 1.0, -90, 90, color="ink", width=1.2)
    c.label((a - 0.75, 0), "x", pos="center", color="accent")
    c.label((b + 0.75, 0), "y", pos="center")
    for y, n, pos in ((1.0, "p", "above"), (-1.0, "q", "below")):
        c.segment((a, y), (b, y), color="muted", width=0.6, dash="dashed")
        c.point((a, y), n, pos=pos, color="accent", r=2.0, lcolor="ink")
        c.point((b, y), n, pos=pos, color="ink", r=2.0)
        c.label(((a + b) / 2, y), "x-y", pos="below" if y > 0 else "above", size="footnotesize")
