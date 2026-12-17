"""G4, front matter, fig:g4-chapter-graph. The twelve chapters of G4 as boxes colored by part, with an arrow from a
chapter to each chapter that uses it directly.

USES lists the chapters that each chapter uses (section 4 of docs/plan/32_g4.md). The figure draws only the arrows of
the transitive reduction: an arrow a -> b is left out when b reaches a through other arrows. The program computes the
reduction, checks it against the arrows that it draws, and checks that every arrow goes from a smaller chapter number
to a larger one, so the graph has no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = [("I", "Manifolds and maps", [1, 2, 3, 4]), ("II", "Fields and bundles", [5, 6, 7]),
         ("III", "Forms and integration", [8, 9, 10]), ("IV", "Integrability and symmetry", [11, 12])]
COLOR = {n: f"series{i + 1}" for i, (_, _, chs) in enumerate(PARTS) for n in chs}
TITLE = {1: ("Smooth", "manifolds"), 2: ("Tangent", "spaces"), 3: ("Submersions,", "immersions"),
         4: ("Sard and", "Whitney"), 5: ("Vector fields", "and flows"), 6: ("Vector", "bundles"),
         7: ("Tensors and", "metrics"), 8: ("Differential", "forms"), 9: ("Integration", "and Stokes"),
         10: ("De Rham", "cohomology"), 11: ("Frobenius", "theorem"), 12: ("Lie", "groups")}
USES = {1: [], 2: [1], 3: [2], 4: [3], 5: [3], 6: [4], 7: [4, 5, 6], 8: [7], 9: [8], 10: [9], 11: [5, 8],
        12: [5, 7]}


def reaches(a, b, skip):
    """True if chapter b uses chapter a through a chain of uses other than the direct use `skip`."""
    todo, seen = [b], set()
    while todo:
        x = todo.pop()
        for u in USES[x]:
            if (u, x) == skip or u in seen:
                continue
            if u == a:
                return True
            seen.add(u)
            todo.append(u)
    return False


EDGES = sorted((u, c) for c, us in USES.items() for u in us if not reaches(u, c, (u, c)))
assert EDGES == [(1, 2), (2, 3), (3, 4), (3, 5), (4, 6), (5, 7), (6, 7), (7, 8), (7, 12), (8, 9), (8, 11),
                 (9, 10)]
assert all(a < b for a, b in EDGES)   # no cycle

W, H, STEP = 3.35, 1.1, 3.75
ROW = (3.7, 1.85, 0.0)
AT = {1: (0, ROW[0]), 2: (STEP, ROW[0]), 3: (2 * STEP, ROW[0]), 5: (3 * STEP, ROW[0]), 12: (4 * STEP, ROW[0]),
      4: (2 * STEP, ROW[1]), 6: (3 * STEP, ROW[1]), 7: (4 * STEP, ROW[1]),
      10: (STEP, ROW[2]), 9: (2 * STEP, ROW[2]), 8: (3 * STEP, ROW[2]), 11: (4 * STEP, ROW[2])}
BOX = {n: (x, y, x + W, y + H) for n, (x, y) in AT.items()}
SMALL = "footnotesize"

ALT = ("Twelve boxes, one for each chapter of the book, colored by part, in three rows. The upper row holds "
       "Chapters 1, 2, 3, 5 and 12, joined left to right by arrows from 1 to 2, 2 to 3 and 3 to 5. Chapter 3 also "
       "leads down to Chapter 4, which starts the middle row of Chapters 4, 6 and 7, joined by arrows. Chapter 5 "
       "leads down to Chapter 7, and Chapter 7 leads up to Chapter 12. From Chapter 7 an arrow goes down to "
       "Chapter 8 in the lower row, and from Chapter 8 arrows go left to Chapter 9 and then to Chapter 10, and right "
       "to Chapter 11. A legend at the top names the four parts.")


def side(n, s, t=0.5):
    x0, y0, x1, y1 = BOX[n]
    return {"r": (x1, y0 + t * (y1 - y0)), "l": (x0, y0 + t * (y1 - y0)), "t": (x0 + t * (x1 - x0), y1),
            "b": (x0 + t * (x1 - x0), y0)}[s]


# the boxes do not overlap, and the empty places of the grid are where the drawing expects them
assert len(set(AT.values())) == 12
assert all(ROW[i] - ROW[i + 1] > H + 0.5 for i in range(2))


@figure("g4-front-chapter-graph", size=(FULL, 2.0), alt=ALT)
def chapter_graph(c):
    for n, (x0, y0, x1, y1) in BOX.items():
        col = COLOR[n]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=col, width=0.8, fill=tint(col, 0.88))
        top, bottom = TITLE[n]
        c.text((x0 + 0.15, y1 - 0.33), f"{n} {top}", pos="right", size=SMALL)
        c.text((x0 + 0.15 + 0.33 + 0.2 * (len(str(n)) - 1), y0 + 0.31), bottom, pos="right", size=SMALL)
    gap = 0.07
    # each arrow as (side of the first box, its place along the side, side of the second box, its place)
    route = {(1, 2): ("r", 0.5, "l", 0.5), (2, 3): ("r", 0.5, "l", 0.5), (3, 5): ("r", 0.5, "l", 0.5),
             (3, 4): ("b", 0.5, "t", 0.5), (4, 6): ("r", 0.5, "l", 0.5), (6, 7): ("r", 0.5, "l", 0.5),
             (5, 7): ("b", 0.8, "t", 0.2), (7, 12): ("t", 0.6, "b", 0.6), (7, 8): ("b", 0.2, "t", 0.8),
             (8, 9): ("l", 0.5, "r", 0.5), (9, 10): ("l", 0.5, "r", 0.5), (8, 11): ("r", 0.5, "l", 0.5)}
    assert sorted(route) == EDGES
    push = {"r": (gap, 0), "l": (-gap, 0), "t": (0, gap), "b": (0, -gap)}
    for a, b in EDGES:
        sa, ta, sb, tb = route[(a, b)]
        p, q = side(a, sa, ta), side(b, sb, tb)
        p = (p[0] + push[sa][0], p[1] + push[sa][1])
        q = (q[0] + push[sb][0], q[1] + push[sb][1])
        c.arrow(p, q, width=0.6)
    # the legend, in two rows above the boxes
    rows = [PARTS[:2], PARTS[2:]]
    for r, row in enumerate(rows):
        x, y = 0.0, 5.75 - 0.6 * r
        for roman, name, chs in row:
            col = COLOR[chs[0]]
            c.rounded_rect(x, y - 0.17, x + 0.34, y + 0.17, 0.05, color=col, width=0.6, fill=tint(col, 0.88))
            words = f"Part {roman}: {name}"
            c.text((x + 0.45, y), words, pos="right", size=SMALL)
            x += 1.0 + 0.2 * max(len(words), 26)   # room for a longer translation of a short name
