"""F10, Chapter 5, fig:etop-opening. What a topos is made from.

Two boxes hold the axioms of a topos, finite limits and power objects. Seven boxes hold constructions, and an arrow
goes from a box to a construction that is made from it, with the number of the section that does it. The program
checks that the graph of the arrows has no cycle and that each box can be reached from the two axioms.
"""

from mhb.figlib import FULL, figure, tint

BOXES = {
    "lim": ((1.7, 3.0), "finite limits"),
    "pow": ((4.7, 3.0), "power objects"),
    "omega": ((0.4, 1.8), "classifier"),
    "exp": ((3.2, 1.8), "exponentials"),
    "col": ((6.0, 1.8), "colimits"),
    "nno": ((0.4, 0.6), "numbers"),
    "slice": ((3.2, 0.6), "slices"),
    "img": ((6.0, 0.6), "images"),
    "heyt": ((6.0, -0.6), "Heyting algebra"),
}
AXIOMS = ("lim", "pow")
EDGES = [("lim", "omega", "5.2"), ("pow", "omega", "5.2"), ("lim", "exp", "5.3"), ("pow", "exp", "5.3"),
         ("pow", "col", "5.4"), ("exp", "slice", "5.5"), ("col", "img", "5.6"), ("img", "heyt", "5.7"),
         ("exp", "nno", "5.8")]


def reachable(start):
    seen, todo = set(start), list(start)
    while todo:
        u = todo.pop()
        for a, b, _ in EDGES:
            if a == u and b not in seen:
                seen.add(b)
                todo.append(b)
    return seen


def acyclic():
    indeg = {k: 0 for k in BOXES}
    for _, b, _ in EDGES:
        indeg[b] += 1
    order, todo = [], [k for k, d in indeg.items() if d == 0]
    while todo:
        u = todo.pop()
        order.append(u)
        for a, b, _ in EDGES:
            if a == u:
                indeg[b] -= 1
                if indeg[b] == 0:
                    todo.append(b)
    return len(order) == len(BOXES)


assert acyclic()
assert reachable(AXIOMS) == set(BOXES)
assert all(a in BOXES and b in BOXES for a, b, _ in EDGES)

W, H = 0.8, 0.24

ALT = ("Nine rounded boxes joined by arrows. At the top, two shaded boxes: finite limits and power objects. Below "
       "them a row of three boxes: classifier, exponentials and colimits. Below that, numbers, slices and images, "
       "and under images the Heyting algebra. Arrows go downward, each with a section number from 5.2 to 5.8: both "
       "axioms point to the classifier and to exponentials, power objects to colimits, exponentials to numbers and "
       "to slices, colimits to images, and images to the Heyting algebra.")


def edge_end(p, q):
    """The point where the segment from the center p toward q leaves the box around p."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    t = min(W / abs(dx) if dx else 9.0, H / abs(dy) if dy else 9.0) * 1.08
    return (p[0] + t * dx, p[1] + t * dy)


@figure("f10-etop-opening", size=(FULL * 0.95, 2.5), alt=ALT)
def opening(c):
    c.view(-0.6, 7.0, -1.0, 3.4)
    for key, ((x, y), name) in BOXES.items():
        ax = key in AXIOMS
        c.rounded_rect(x - W, y - H, x + W, y + H, 0.08, color="accent" if ax else "ink", width=0.8,
                       fill=tint("accent", 0.85) if ax else None)
        c.text((x, y), name, size="footnotesize")
    for a, b, sec in EDGES:
        p, q = BOXES[a][0], BOXES[b][0]
        c.arrow(edge_end(p, q), edge_end(q, p), color="muted", width=0.6)
        m = (0.65 * p[0] + 0.35 * q[0], 0.65 * p[1] + 0.35 * q[1]) if a in AXIOMS else ((p[0] + q[0]) / 2,
                                                                                    (p[1] + q[1]) / 2)
        c.text(m, sec, size="scriptsize", color="accent", halo=True)
