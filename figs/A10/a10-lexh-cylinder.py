"""A10, Chapter 2, fig:lexh-cylinder. The cylinder of a morphism between two segments, and the cone.

A has the vertices a0, a1 and the edge between them, and so has B, with f(a_k) = b_k. The terms of cyl(f) are the cells
of A, the cells of A times an interval, and the cells of B. The program checks the ranks: 2 + 2 vertices, 1 + 2 + 1
edges and 1 face for the cylinder, and that the quotient by A has the ranks of the cone.
"""

from mhb.figlib import FULL, figure

A = B = {0: 2, 1: 1}
cyl = {n: A.get(n, 0) + A.get(n - 1, 0) + B.get(n, 0) for n in range(3)}
cone = {n: A.get(n - 1, 0) + B.get(n, 0) for n in range(3)}
assert cyl == {0: 4, 1: 4, 2: 1} and cone == {0: 2, 1: 3, 2: 1}
assert {n: cyl[n] - A.get(n, 0) for n in range(3)} == cone
assert sum((-1) ** n * v for n, v in cone.items()) == 0          # the cone point is the zero of the reduced complex

ALT = ("On the left a square with a colored upper side A and a lower side B, joined by two vertical sides: the "
       "cylinder of f. An arrow leads to the right, to a triangle with the lower side B whose upper corner is the "
       "point to which A shrinks: the cone of f.")


@figure("a10-lexh-cylinder", size=(FULL, 2.5), alt=ALT)
def cylinder(c):
    w, h = 1.6, 1.25
    c.region([(0, 0), (w, 0), (w, h), (0, h)], color="muted")
    c.segment((0, 0), (0, h), color="muted", width=0.8)
    c.segment((w, 0), (w, h), color="muted", width=0.8)
    for y, col, name, pos in ((h, "accent", "A", "above"), (0, "ink", "B", "below")):
        c.segment((0, y), (w, y), color=col, width=1.6)
        c.point((0, y), color=col, r=2.4)
        c.point((w, y), color=col, r=2.4)
        c.label((w / 2, y), name, pos=pos, color=col)
    c.label((w / 2, h / 2), r"\operatorname{cyl}(f)", pos="center")
    c.arrow((w + 0.35, h / 2), (w + 1.2, h / 2), label="A \\to 0", pos="above", at=0.45)
    x = w + 1.55
    c.region([(x, 0), (x + w, 0), (x + w / 2, h)], color="muted")
    c.segment((x, 0), (x + w / 2, h), color="muted", width=0.8)
    c.segment((x + w, 0), (x + w / 2, h), color="muted", width=0.8)
    c.segment((x, 0), (x + w, 0), width=1.6)
    c.point((x, 0), r=2.4)
    c.point((x + w, 0), r=2.4)
    c.point((x + w / 2, h), color="accent", r=2.4, hollow=True)
    c.label((x + w / 2, 0), "B", pos="below")
    c.label((x + w / 2, 0.38 * h), r"\operatorname{cone}(f)", pos="center")
