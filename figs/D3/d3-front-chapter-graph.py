"""D3, front matter, fig:d3-chapter-graph. The twelve chapters of D3 as boxes colored by part, with an arrow from a
chapter to each chapter that uses it directly.

USES lists the chapters that each chapter uses (the "Prerequisites" of its index, as in section 4 of
docs/plan/13_d3.md). The figure draws only the arrows of the transitive reduction: an arrow a -> b is left out when b
reaches a through other arrows. The program computes the reduction, checks it against the arrows that it draws, and
checks that every arrow goes from a smaller chapter number to a larger one, so the graph has no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = [("I", "Connectivity and matchings", [1, 2, 3]), ("II", "Cycles and colorings", [4, 5, 6, 7]),
         ("III", "Extremal and directed", [8, 9]), ("IV", "Linear algebra", [10, 11]),
         ("V", "Planarity", [12])]
COLOR = {n: f"series{i + 1}" for i, (_, _, chs) in enumerate(PARTS) for n in chs}
TITLE = {1: ("Connectivity", ""), 2: ("General", "matchings"), 3: ("Factors", ""), 4: ("Hamiltonian", "cycles"),
         5: ("Vertex", "coloring"), 6: ("Edge", "coloring"), 7: ("List", "coloring"), 8: ("Mantel", "and Turán"),
         9: ("Directed", "graphs"), 10: ("Graphs and", "matrices"), 11: ("Strongly", "regular"),
         12: ("Kuratowski", "")}
USES = {1: [], 2: [1], 3: [2], 4: [1], 5: [1], 6: [3, 5], 7: [5, 6], 8: [5], 9: [1, 4], 10: [2, 9], 11: [10],
        12: [1, 6, 7]}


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
assert EDGES == [(1, 2), (1, 4), (1, 5), (2, 3), (2, 10), (3, 6), (4, 9), (5, 6), (5, 8), (6, 7), (7, 12),
                 (9, 10), (10, 11)]
assert all(a < b for a, b in EDGES)   # no cycle

W, H, STEP = 3.35, 1.1, 3.75
AT = {4: (1, 3.7), 9: (2, 3.7), 10: (3, 3.7), 11: (4, 3.7),
      1: (0, 2.2), 2: (1, 2.2), 3: (2, 2.2), 6: (3, 2.2), 7: (4, 2.2),
      5: (1, 0), 8: (2, 0), 12: (4, 0)}
BOX = {n: (STEP * i, y, STEP * i + W, y + H) for n, (i, y) in AT.items()}
SMALL = "footnotesize"

ALT = ("Twelve boxes, one for each chapter of the book, colored by part, in three rows. The middle row holds "
       "Chapters 1, 2, 3, 6 and 7, joined left to right by arrows. Chapter 1 also has arrows up to Chapter 4 and "
       "down to Chapter 5. The upper row holds Chapters 4, 9, 10 and 11, joined left to right; Chapter 2 also leads "
       "to Chapter 10. The lower row holds Chapters 5 and 8; Chapter 5 leads to Chapter 8 and up to Chapter 6, and "
       "Chapter 7 leads down to Chapter 12 at the lower right. A legend at the top names the five parts.")


def side(n, s, t=0.5):
    x0, y0, x1, y1 = BOX[n]
    return {"r": (x1, y0 + t * (y1 - y0)), "l": (x0, y0 + t * (y1 - y0)), "t": (x0 + t * (x1 - x0), y1),
            "b": (x0 + t * (x1 - x0), y0)}[s]


@figure("d3-front-chapter-graph", size=(FULL, 2.0), alt=ALT)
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
    plain = {(1, 2): ("r", "l"), (2, 3): ("r", "l"), (3, 6): ("r", "l"), (6, 7): ("r", "l"), (4, 9): ("r", "l"),
             (9, 10): ("r", "l"), (10, 11): ("r", "l"), (5, 8): ("r", "l"), (7, 12): ("b", "t")}
    for a, b in EDGES:
        if (a, b) == (1, 4):
            p, q = side(1, "t", 0.8), side(4, "l")
            c.arrow((p[0], p[1] + gap), (q[0] - gap, q[1]), width=0.6)
            continue
        if (a, b) == (1, 5):
            p, q = side(1, "b", 0.8), side(5, "l")
            c.arrow((p[0], p[1] - gap), (q[0] - gap, q[1]), width=0.6)
            continue
        if (a, b) == (2, 10):
            # through the gap between the upper and the middle row
            p, q = side(2, "t", 0.8), side(10, "b", 0.3)
            y = 3.45
            c.polyline([(p[0], p[1] + gap), (p[0], y), (q[0], y)], width=0.6, color="muted")
            c.arrow((q[0], y), (q[0], q[1] - gap), width=0.6, color="muted")
            continue
        if (a, b) == (5, 6):
            # through the gap between the middle and the lower row
            p, q = side(5, "t", 0.8), side(6, "b", 0.3)
            y = 1.65
            c.polyline([(p[0], p[1] + gap), (p[0], y), (q[0], y)], width=0.6, color="muted")
            c.arrow((q[0], y), (q[0], q[1] - gap), width=0.6, color="muted")
            continue
        sa, sb = plain[(a, b)]
        p, q = side(a, sa), side(b, sb)
        p = (p[0] + (gap if sa == "r" else 0), p[1] - (gap if sa == "b" else 0))
        q = (q[0] - (gap if sb == "l" else 0), q[1] + (gap if sb == "t" else 0))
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
            x += 1.0 + 0.2 * len(words)
