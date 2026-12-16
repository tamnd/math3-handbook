"""S20, Chapter 11, fig:igs-map (05-igs-money.md).

The eleven chapters of S20 as boxes in two rows, with arrows for the main uses of one chapter in a later one, taken
from the "What you need" parts of the chapters. Each arrow is cut at the edges of the two boxes. The asserts check
that every arrow goes forward, from a lower chapter number to a higher one, and that every chapter after the
first has an arrow into it.
"""
from mhb.figlib import FULL, figure

W, H = 2.0, 0.72
DX = 2.55
POS = {1: (0, 1), 2: (DX, 1), 3: (2 * DX, 1.9), 4: (2 * DX, 0.1), 6: (3 * DX, 1.9), 5: (3 * DX, 0.1),
       7: (4 * DX, 1.9), 8: (5 * DX, 1.9), 9: (6 * DX, 1.9), 10: (4.5 * DX, 0.1), 11: (6 * DX, 0.1)}
NAMES = {1: "Patterns", 2: "Arithmetic", 3: "Gauss's sum", 4: "Geometric", 5: "Savings, loans", 6: "Sigma",
         7: "Recursion", 8: "Induction", 9: "Squares, cubes", 10: "Infinite sums", 11: "This chapter"}
EDGES = [(1, 2), (2, 3), (2, 4), (3, 5), (4, 5), (3, 6), (6, 7), (7, 8), (8, 9), (5, 10), (10, 11), (7, 11)]
assert all(a < b for a, b in EDGES)
assert {b for _, b in EDGES} == set(range(2, 12))


def clip(p, q):
    """The point where the segment from the centre p towards q leaves the box around p."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    t = min(W / 2 / abs(dx) if dx else 9e9, H / 2 / abs(dy) if dy else 9e9)
    return (p[0] + t * dx, p[1] + t * dy)


@figure("s20-igs-map", size=(FULL, 1.55), aspect="auto", alt="Eleven boxes in two rows, one for each chapter of the book, joined by arrows. From Patterns an arrow goes to Arithmetic, which leads to Gauss's sum and to Geometric. These lead to Sigma, Recursion, Induction and Squares and cubes along the top, and to Savings and loans and Infinite sums along the bottom. Arrows from Infinite sums and from Recursion end at the last box, this chapter.")
def chapter_map(c):
    for k, (x, y) in POS.items():
        c.region([(x - W / 2, y - H / 2), (x + W / 2, y - H / 2), (x + W / 2, y + H / 2), (x - W / 2, y + H / 2)],
                 color="accent", k=0.55 if k == 11 else 0.88, edge="ink", width=0.5)
        c.text((x, y + 0.14), f"Chapter {k}", pos="center", size="scriptsize")
        c.text((x, y - 0.14), NAMES[k], pos="center", size="scriptsize")
    for a, b in EDGES:
        p, q = POS[a], POS[b]
        c.arrow(clip(p, q), clip(q, p), color="muted", width=0.6)
