"""D1, front matter, fig:d1-chapter-graph. The sixteen chapters of D1 as boxes colored by part, with an arrow from a
chapter to each chapter that uses it directly.

USES lists the chapters that each chapter uses (the "Prerequisites" of its index). The figure draws only the arrows
of the transitive reduction: an arrow a -> b is left out when b reaches a through other arrows. The program computes
the reduction, checks it against the arrows that it draws, and checks that every arrow goes from a smaller chapter
number to a larger one, so the graph has no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = [("I", "Counting", [1, 2, 3, 4, 5]), ("II", "Recurrences and generating functions", [6, 7, 8]),
         ("III", "Graphs", [9, 10, 11, 12, 13, 14]), ("IV", "Chance and cost", [15, 16])]
COLOR = {n: f"series{i + 1}" for i, (_, _, chs) in enumerate(PARTS) for n in chs}
TITLE = {1: ("Counting", "principles"), 2: ("Permutations", "combinations"), 3: ("Binomial", "coefficients"),
         4: ("Pigeonhole", "principle"), 5: ("Inclusion", "and exclusion"), 6: ("Recurrences", ""),
         7: ("Generating", "functions"), 8: ("Partitions", "and Stirling"), 9: ("Graphs", ""),
         10: ("Walks and", "connectivity"), 11: ("Trees", ""), 12: ("Matchings", ""), 13: ("Colorings", "and planarity"),
         14: ("Ramsey", "theory"), 15: ("Discrete", "probability"), 16: ("Asymptotics", "and algorithms")}
USES = {1: [], 2: [1], 3: [1, 2], 4: [1], 5: [1, 2], 6: [1, 2], 7: [2, 3, 5, 6], 8: [2, 5, 7], 9: [1, 2], 10: [9],
        11: [3, 7, 10], 12: [9, 10], 13: [9, 10, 11, 12], 14: [1, 3, 4, 9, 13], 15: [1, 2, 3, 5, 9, 14],
        16: [2, 3, 6, 10, 11, 15]}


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
assert EDGES == [(1, 2), (1, 4), (2, 3), (2, 5), (2, 6), (2, 9), (3, 7), (4, 14), (5, 7), (6, 7), (7, 8), (7, 11),
                 (9, 10), (10, 11), (10, 12), (11, 13), (12, 13), (13, 14), (14, 15), (15, 16)]
assert all(a < b for a, b in EDGES)   # no cycle

W, H, STEP, ROW = 3.35, 1.1, 3.75, 1.6
AT = {1: (0, 4), 3: (1, 4),
      2: (0, 3), 5: (1, 3), 7: (2, 3), 8: (3, 3), 16: (4, 3),
      6: (1, 2), 11: (2, 2), 15: (4, 2),
      9: (0, 1), 10: (1, 1), 12: (2, 1), 13: (3, 1), 14: (4, 1),
      4: (0, 0)}
WIDE = 0.3   # the last column is a little wider, for "and algorithms"
BOX = {n: (STEP * i, ROW * r, STEP * i + W + (WIDE if i == 4 else 0), ROW * r + H) for n, (i, r) in AT.items()}
SMALL = "footnotesize"

ALT = ("Sixteen boxes, one for each chapter of the book, colored by part, in five rows. At the top left, Chapter 1 "
       "leads down to Chapter 2, which has arrows to Chapters 3, 5 and 6 in the next column. These three lead to "
       "Chapter 7, which leads to Chapter 8 and down to Chapter 11. Chapter 2 also leads down to Chapter 9 at the "
       "left of the second row from the bottom. That row holds Chapters 9, 10, 12, 13 and 14, joined left to right; "
       "Chapter 10 also leads up to Chapter 11, and Chapter 11 leads down to Chapter 13. From Chapter 14 at the "
       "right, arrows go up to Chapter 15 and then to Chapter 16. A long arrow runs down the left side from Chapter "
       "1 to Chapter 4 at the bottom left, and another runs along the bottom from Chapter 4 to Chapter 14. A legend "
       "at the top names the four parts.")


def side(n, s, t=0.5):
    x0, y0, x1, y1 = BOX[n]
    return {"r": (x1, y0 + t * (y1 - y0)), "l": (x0, y0 + t * (y1 - y0)), "t": (x0 + t * (x1 - x0), y1),
            "b": (x0 + t * (x1 - x0), y0)}[s]


@figure("d1-front-chapter-graph", size=(FULL, 2.6), alt=ALT)
def chapter_graph(c):
    for n, (x0, y0, x1, y1) in BOX.items():
        col = COLOR[n]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=col, width=0.8, fill=tint(col, 0.88))
        top, bottom = TITLE[n]
        if bottom:
            c.text((x0 + 0.15, y1 - 0.33), f"{n} {top}", pos="right", size=SMALL)
            c.text((x0 + 0.15 + 0.33 + 0.2 * (len(str(n)) - 1), y0 + 0.31), bottom, pos="right", size=SMALL)
        else:
            c.text((x0 + 0.15, (y0 + y1) / 2), f"{n} {top}", pos="right", size=SMALL)
    gap = 0.07
    # (side of a, place on that side, side of b, place on that side) for the short arrows
    plain = {(1, 2): ("b", 0.5, "t", 0.5), (2, 3): ("r", 0.75, "l", 0.25), (2, 5): ("r", 0.5, "l", 0.5),
             (2, 6): ("r", 0.25, "l", 0.75), (2, 9): ("b", 0.5, "t", 0.5), (3, 7): ("r", 0.25, "l", 0.75),
             (5, 7): ("r", 0.5, "l", 0.5), (6, 7): ("r", 0.75, "l", 0.25), (7, 8): ("r", 0.5, "l", 0.5),
             (7, 11): ("b", 0.5, "t", 0.5), (9, 10): ("r", 0.5, "l", 0.5), (10, 11): ("r", 0.75, "l", 0.25),
             (10, 12): ("r", 0.5, "l", 0.5), (11, 13): ("r", 0.25, "l", 0.75), (12, 13): ("r", 0.5, "l", 0.5),
             (13, 14): ("r", 0.5, "l", 0.5), (14, 15): ("t", 0.5, "b", 0.5), (15, 16): ("t", 0.5, "b", 0.5)}
    push = {"r": (gap, 0), "l": (-gap, 0), "t": (0, gap), "b": (0, -gap)}
    for a, b in EDGES:
        if (a, b) == (1, 4):
            # down the left side of the first column
            p, q = side(1, "l"), side(4, "l")
            x = -0.45
            c.polyline([(p[0] - gap, p[1]), (x, p[1]), (x, q[1])], width=0.6, color="muted")
            c.arrow((x, q[1]), (q[0] - gap, q[1]), width=0.6, color="muted")
            continue
        if (a, b) == (4, 14):
            # along the empty bottom row, then up into Chapter 14
            p, q = side(4, "r"), side(14, "b")
            c.polyline([(p[0] + gap, p[1]), (q[0], p[1])], width=0.6, color="muted")
            c.arrow((q[0], p[1]), (q[0], q[1] - gap), width=0.6, color="muted")
            continue
        sa, ta, sb, tb = plain[(a, b)]
        p, q = side(a, sa, ta), side(b, sb, tb)
        p = (p[0] + push[sa][0], p[1] + push[sa][1])
        q = (q[0] + push[sb][0], q[1] + push[sb][1])
        c.arrow(p, q, width=0.6)
    # the legend, in two rows above the boxes
    top = max(y1 for _, _, _, y1 in BOX.values())
    rows = [PARTS[:2], PARTS[2:]]
    for r, row in enumerate(rows):
        x, y = 0.0, top + 0.95 - 0.6 * r
        for roman, name, chs in row:
            col = COLOR[chs[0]]
            c.rounded_rect(x, y - 0.17, x + 0.34, y + 0.17, 0.05, color=col, width=0.6, fill=tint(col, 0.88))
            words = f"Part {roman}: {name}"
            c.text((x + 0.45, y), words, pos="right", size=SMALL)
            x += 1.0 + 0.2 * len(words)
