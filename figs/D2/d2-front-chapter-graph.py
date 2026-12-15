"""D2, front matter, fig:d2-chapter-graph. The twelve chapters of D2 as boxes coloured by part, with an arrow from a
chapter to each chapter that uses it directly.

USES lists the chapters that each chapter uses (the "Prerequisites" of its index, as in section 4 of
docs/plan/18_d2.md). The figure draws only the arrows of the transitive reduction: an arrow a -> b is left out when b
reaches a through other arrows. The program computes the reduction, checks it against the arrows that it draws, and
checks that every arrow goes from a smaller chapter number to a larger one, so the graph has no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = [("I", "Bijective methods", [1, 2]), ("II", "Permutations and partitions", [3, 4, 5]),
         ("III", "Generating functions", [6, 7, 8]), ("IV", "Order and symmetry", [9, 10]),
         ("V", "Asymptotics and inversion", [11, 12])]
COLOUR = {n: f"series{i + 1}" for i, (_, _, chs) in enumerate(PARTS) for n in chs}
TITLE = {1: ("Involutions", ""), 2: ("Non-crossing", "paths"), 3: ("Permutation", "statistics"),
         4: ("q-analogues", ""), 5: ("Partition", "identities"), 6: ("Transfer", "matrices"),
         7: ("Symbolic", "method"), 8: ("Labelled", "structures"), 9: ("Möbius", "inversion"),
         10: ("Burnside", "and Pólya"), 11: ("Asymptotics", ""), 12: ("Lagrange", "inversion")}
USES = {1: [], 2: [1], 3: [1], 4: [3], 5: [1, 4], 6: [], 7: [6], 8: [7], 9: [1, 4], 10: [8, 9], 11: [6, 7, 8],
        12: [1, 7, 8, 11]}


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
assert EDGES == [(1, 2), (1, 3), (1, 12), (3, 4), (4, 5), (4, 9), (6, 7), (7, 8), (8, 10), (8, 11), (9, 10),
                 (11, 12)]
assert all(a < b for a, b in EDGES)   # no cycle

W, H, STEP = 3.35, 1.1, 3.75
AT = {1: (0, 2.2), 2: (1, 3.7), 3: (1, 2.2), 4: (2, 2.2), 5: (3, 3.7), 9: (3, 2.2), 10: (4, 2.2),
      6: (0, 0), 7: (1, 0), 8: (2, 0), 11: (3, 0), 12: (4, 0)}
BOX = {n: (STEP * i, y, STEP * i + W, y + H) for n, (i, y) in AT.items()}
SMALL = "footnotesize"

ALT = ("Twelve boxes, one for each chapter of the book, coloured by part. The bottom row holds Chapters 6, 7, 8, 11 "
       "and 12, joined left to right by arrows. Above it, Chapter 1 on the left has arrows to Chapters 2 and 3; "
       "Chapter 3 leads to Chapter 4, which leads to Chapters 5 and 9; Chapter 9 leads to Chapter 10. Chapter 8 also "
       "leads to Chapter 10, and a long arrow runs under the upper row from Chapter 1 to Chapter 12. A legend at the "
       "top names the five parts.")


def side(n, s, t=0.5):
    x0, y0, x1, y1 = BOX[n]
    return {"r": (x1, y0 + t * (y1 - y0)), "l": (x0, y0 + t * (y1 - y0)), "t": (x0 + t * (x1 - x0), y1),
            "b": (x0 + t * (x1 - x0), y0)}[s]


@figure("d2-front-chapter-graph", size=(FULL, 2.0), alt=ALT)
def chapter_graph(c):
    for n, (x0, y0, x1, y1) in BOX.items():
        col = COLOUR[n]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=col, width=0.8, fill=tint(col, 0.88))
        top, bottom = TITLE[n]
        if bottom:
            c.text((x0 + 0.15, y1 - 0.33), f"{n} {top}", pos="right", size=SMALL)
            c.text((x0 + 0.15 + 0.33 + 0.2 * (len(str(n)) - 1), y0 + 0.31), bottom, pos="right", size=SMALL)
        else:
            c.text((x0 + 0.15, (y0 + y1) / 2), f"{n} {top}", pos="right", size=SMALL)
    gap = 0.07
    plain = {(1, 2): ("r", "l"), (1, 3): ("r", "l"), (3, 4): ("r", "l"), (4, 5): ("r", "l"), (4, 9): ("r", "l"),
             (6, 7): ("r", "l"), (7, 8): ("r", "l"), (8, 10): ("t", "b"), (8, 11): ("r", "l"), (9, 10): ("r", "l"),
             (11, 12): ("r", "l")}
    for a, b in EDGES:
        if (a, b) == (1, 12):
            # under the upper row: down from Chapter 1, along the gap between the rows, down into Chapter 12
            p, q = side(1, "b", 0.8), side(12, "t", 0.3)
            y = 1.6
            c.polyline([(p[0], p[1] - gap), (p[0], y), (q[0], y)], width=0.6, color="muted")
            c.arrow((q[0], y), (q[0], q[1] + gap), width=0.6, color="muted")
            continue
        sa, sb = plain[(a, b)]
        p, q = side(a, sa, 0.75 if sa == "t" else 0.5), side(b, sb, 0.25 if sb == "b" else 0.5)
        p = (p[0] + (gap if sa == "r" else 0), p[1] + (gap if sa == "t" else 0))
        q = (q[0] - (gap if sb == "l" else 0), q[1] - (gap if sb == "b" else 0))
        c.arrow(p, q, width=0.6)
    # the legend, in two rows above the boxes
    rows = [PARTS[:3], PARTS[3:]]
    for r, row in enumerate(rows):
        x, y = 0.0, 5.75 - 0.6 * r
        for roman, name, chs in row:
            col = COLOUR[chs[0]]
            c.rounded_rect(x, y - 0.17, x + 0.34, y + 0.17, 0.05, color=col, width=0.6, fill=tint(col, 0.88))
            words = f"Part {roman}: {name}"
            c.text((x + 0.45, y), words, pos="right", size=SMALL)
            x += 1.0 + 0.2 * len(words)
