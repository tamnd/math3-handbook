"""F9, Chapter 3, fig:gchl-line-tree. Intervals of a line as a tree, and branches of a tree as points of a line."""

from mhb.figlib import FULL, figure, tint

# Closed intervals in the order in which they are chosen: (left, right).
I = [(0.2, 2.6), (3.0, 4.4), (0.5, 1.3), (1.6, 2.3), (3.3, 4.0), (0.75, 1.05)]


def inside(j, i):                              # is I[j] contained in the interior of I[i]?
    return I[i][0] < I[j][0] and I[j][1] < I[i][1]


def apart(j, i):
    return I[j][1] < I[i][0] or I[i][1] < I[j][0]


assert all(inside(j, i) or apart(j, i) for j in range(len(I)) for i in range(j))
LOWER = [[i for i in range(len(I)) if inside(j, i)] for j in range(len(I))]
assert [len(s) for s in LOWER] == [0, 0, 1, 1, 1, 2]
STEP = 0.75

ALT = ("Left, a horizontal line K at the bottom. Above it are six bars for closed intervals: two in the lowest row, three "
       "in the next row, each inside one of the two, and one in the third row, inside one of the three. Lines join each "
       "bar to the next larger one. Right, a tree with a node x that has two successors y and y'. Two thick paths go "
       "through them, up to the points b and b' of a horizontal line at the top, with b on the left.")


@figure("f9-gchl-line-tree", size=(FULL * 0.95, 2.05), alt=ALT)
def line_tree(c):
    c.segment((0, 0), (4.6, 0), width=0.8)
    c.label((0, 0), "K", pos="left", size="footnotesize", gap=4)
    for j, (a, b) in enumerate(I):
        y = STEP * (len(LOWER[j]) + 1)
        for u in (a, b):
            c.segment((u, 0), (u, y), color="light", width=0.4)
        if LOWER[j]:
            i = max(LOWER[j], key=lambda k: len(LOWER[k]))
            c.segment(((a + b) / 2, y), ((a + b) / 2, y - STEP), color="ink", width=0.6, dash="dashed")
            assert I[i][0] < (a + b) / 2 < I[i][1]
        c.segment((a, y), (b, y), color="accent", width=2.8)
        c.label(((a + b) / 2, y), "I_%d" % j, pos="above right" if j in (0, 1, 2) else "above", size="scriptsize", gap=3)
    # Right: two branches that separate above x.
    top = 2.75
    c.segment((5.8, top), (10.0, top), width=0.8)
    c.label((10.0, top), "K", pos="right", size="footnotesize", gap=4)
    root, x, y0, y1 = (7.8, 0.0), (7.8, 0.75), (7.0, 1.35), (8.7, 1.35)
    b0, b1 = [root, x, y0, (6.8, 1.9), (7.0, 2.3), (6.9, top)], [root, x, y1, (8.6, 1.9), (9.0, 2.3), (8.9, top)]
    for path in (b0, b1):
        c.polyline(path, color="accent", width=1.8)
    for p, q in (((7.8, 0), (6.7, 0.75)), ((7.8, 0), (9.0, 0.75)), ((7.8, 0.75), (7.6, 1.35)), ((7.8, 0.75), (8.1, 1.35)),
                 ((6.7, 0.75), (6.2, 1.35)), ((9.0, 0.75), (9.5, 1.35))):
        c.segment(p, q, color="muted", width=0.6)
        c.point(q, r=1.4, color="muted")
    for p, name, pos in ((x, "x", "below right"), (y0, "y", "left"), (y1, "y'", "right")):
        c.point(p, r=2.0)
        c.label(p, name, pos=pos, size="footnotesize", gap=4)
    c.point(root, r=2.0)
    for p, name in ((b0[-1], "b"), (b1[-1], "b'")):
        c.point(p, r=2.2, color="accent")
        c.label(p, name, pos="above", size="footnotesize", gap=5)
