"""C21, Chapter 6, fig:bayg-partitions. Two partitions of nine states and their meet.

The states 1, ..., 9 sit in a 3 x 3 grid, row by row from the top. Pi_1 has the rows as cells, Pi_2 the cells
{1, 2, 3, 4}, {5, 6}, {7, 8}, {9}. The program computes the meet as the connected classes of the graph in which two
states are joined when one cell of Pi_1 or of Pi_2 holds both, and checks that it has the two classes {1, ..., 6}
and {7, 8, 9}, as ex:bayg-nine-states says. The shaded states are the event {3, 4} of ex:bayg-dialogue.
"""

from mhb.figlib import FULL, figure

PI1 = [{1, 2, 3}, {4, 5, 6}, {7, 8, 9}]
PI2 = [{1, 2, 3, 4}, {5, 6}, {7, 8}, {9}]
EVENT = {3, 4}


def meet(*partitions):
    """The classes of the finest common coarsening: merge cells that share a state until nothing changes."""
    classes = [set(c) for c in partitions[0]]
    for part in partitions[1:]:
        for cell in part:
            hit = [c for c in classes if c & cell]
            merged = set(cell).union(*hit)
            classes = [c for c in classes if not (c & cell)] + [merged]
    changed = True
    while changed:
        changed = False
        for i in range(len(classes)):
            for j in range(i + 1, len(classes)):
                if classes[i] & classes[j]:
                    classes[i] |= classes.pop(j)
                    changed = True
                    break
            if changed:
                break
    return sorted(classes, key=min)


MEET = meet(PI1, PI2)
assert MEET == [{1, 2, 3, 4, 5, 6}, {7, 8, 9}]
for part in (PI1, PI2, MEET):
    assert sorted(s for c in part for s in c) == list(range(1, 10))


def square(s):
    """The unit square of the state s: column (s - 1) % 3 from the left, row (s - 1) // 3 from the top."""
    c, r = (s - 1) % 3, 2 - (s - 1) // 3
    return c, r


def outline(cell, d=0.1):
    """The boundary of the union of the squares of the cell, moved inward by d. The cells here are rectangles or
    the L of {1, 2, 3, 4}."""
    if cell == {1, 2, 3, 4}:
        return [(d, 1 + d), (1 - d, 1 + d), (1 - d, 2 + d), (3 - d, 2 + d), (3 - d, 3 - d), (d, 3 - d)]
    cs = [square(s) for s in cell]
    x0, x1 = min(c for c, _ in cs), max(c for c, _ in cs) + 1
    y0, y1 = min(r for _, r in cs), max(r for _, r in cs) + 1
    assert len(cell) == (x1 - x0) * (y1 - y0), cell
    return [(x0 + d, y0 + d), (x1 - d, y0 + d), (x1 - d, y1 - d), (x0 + d, y1 - d)]


ALT = ("Three copies of a 3 by 3 grid of the numbers 1 to 9, row by row from the top; the squares of 3 and 4 are "
       "shaded. In the first copy each row is framed: the cells of Pi_1. In the second the frames are an L around "
       "1, 2, 3 and 4, a frame around 5 and 6, one around 7 and 8, and one around 9: the cells of Pi_2. In the "
       "third one frame holds the top two rows and another the bottom row: the meet.")


@figure("c21-bayg-partitions", size=(FULL, 2.0), panels=3, alt=ALT)
def partitions(*panels):
    names = (r"$\Pi_1$", r"$\Pi_2$", "meet")
    for p, part, name in zip(panels, (PI1, PI2, MEET), names):
        p.view(-0.1, 3.1, -0.1, 3.1)
        for s in EVENT:
            c, r = square(s)
            p.region([(c + 0.18, r + 0.18), (c + 0.82, r + 0.18), (c + 0.82, r + 0.82), (c + 0.18, r + 0.82)])
        for cell in part:
            p.polygon(outline(cell), color="ink", width=0.8)
        for s in range(1, 10):
            c, r = square(s)
            p.label((c + 0.5, r + 0.5), str(s), pos="center", size="footnotesize")
        p.caption = name
