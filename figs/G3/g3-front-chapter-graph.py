"""G3, front matter, fig:g3-chapter-graph. The twelve chapters of G3 as boxes colored by part, with an arrow from a
chapter to each chapter that uses it directly.

USES lists the chapters that each chapter uses (section 4 of docs/plan/28_g3.md). The figure draws only the arrows of
the transitive reduction: an arrow a -> b is left out when b reaches a through other arrows. The program computes the
reduction, checks it against the arrows that it draws, and checks that every arrow goes from a smaller chapter number
to a larger one, so the graph has no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = [("I", "Curves", [1, 2]), ("II", "Surfaces and their forms", [3, 4, 5, 6]),
         ("III", "Intrinsic geometry", [7, 8, 9, 10]), ("IV", "Special surfaces", [11, 12])]
COLOR = {n: f"series{i + 1}" for i, (_, _, chs) in enumerate(PARTS) for n in chs}
TITLE = {1: ("Space", "curves"), 2: ("Plane", "curves"), 3: ("Regular", "surfaces"), 4: ("First", "form"),
         5: ("Gauss", "map"), 6: ("Curvature", ""), 7: ("Theorema", "Egregium"), 8: ("Geodesics", ""),
         9: ("Local", "Gauss-Bonnet"), 10: ("Global", "Gauss-Bonnet"), 11: ("Minimal", "surfaces"),
         12: ("Constant", "curvature")}
USES = {1: [], 2: [1], 3: [], 4: [3], 5: [1, 4], 6: [5], 7: [6], 8: [1, 7], 9: [2, 8], 10: [9], 11: [4, 6],
        12: [8, 10]}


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
assert EDGES == [(1, 2), (1, 5), (2, 9), (3, 4), (4, 5), (5, 6), (6, 7), (6, 11), (7, 8), (8, 9), (9, 10),
                 (10, 12)]
assert all(a < b for a, b in EDGES)   # no cycle

W, H, STEP = 3.35, 1.1, 3.75
GAP56 = 2 * STEP + W + (STEP - W) / 2          # the x of the gap between the boxes of Chapters 5 and 6
AT = {1: (0, 3.7), 2: (GAP56 - W / 2, 3.7),
      3: (0, 2.2), 4: (STEP, 2.2), 5: (2 * STEP, 2.2), 6: (3 * STEP, 2.2), 11: (4 * STEP, 2.2),
      12: (0, 0), 10: (STEP, 0), 9: (2 * STEP, 0), 8: (3 * STEP, 0), 7: (4 * STEP, 0)}
BOX = {n: (x, y, x + W, y + H) for n, (x, y) in AT.items()}
SMALL = "footnotesize"

ALT = ("Twelve boxes, one for each chapter of the book, colored by part, in three rows. The upper row holds "
       "Chapters 1 and 2 on curves, with an arrow from 1 to 2. The middle row holds Chapters 3, 4, 5, 6 and 11, joined "
       "left to right by arrows; Chapter 1 also leads down to Chapter 5. From Chapter 6 an arrow goes down to "
       "Chapter 7 at the lower right, and the lower row runs right to left through Chapters 7, 8, 9, 10 and 12. "
       "Chapter 2 leads down to Chapter 9 through the gap between Chapters 5 and 6. A legend at the top names the "
       "four parts.")


def side(n, s, t=0.5):
    x0, y0, x1, y1 = BOX[n]
    return {"r": (x1, y0 + t * (y1 - y0)), "l": (x0, y0 + t * (y1 - y0)), "t": (x0 + t * (x1 - x0), y1),
            "b": (x0 + t * (x1 - x0), y0)}[s]


# the arrows of the two long routes must stay in the gaps between boxes
assert BOX[5][2] < GAP56 < BOX[6][0]
assert BOX[9][0] < BOX[9][2] - 0.4 < BOX[9][2] < GAP56


@figure("g3-front-chapter-graph", size=(FULL, 2.0), alt=ALT)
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
    plain = {(1, 2): ("r", "l"), (3, 4): ("r", "l"), (4, 5): ("r", "l"), (5, 6): ("r", "l"), (6, 11): ("r", "l"),
             (7, 8): ("l", "r"), (8, 9): ("l", "r"), (9, 10): ("l", "r"), (10, 12): ("l", "r")}
    for a, b in EDGES:
        if (a, b) == (1, 5):
            # through the gap between the upper and the middle row
            p, q = side(1, "b", 0.8), side(5, "t", 0.3)
            y = 3.45
            c.polyline([(p[0], p[1] - gap), (p[0], y), (q[0], y)], width=0.6, color="muted")
            c.arrow((q[0], y), (q[0], q[1] + gap), width=0.6, color="muted")
            continue
        if (a, b) == (2, 9):
            # down through the gap between Chapters 5 and 6, then into the top of Chapter 9
            p, q = side(2, "b"), side(9, "t", 0.85)
            y = 1.65
            c.polyline([(GAP56, p[1] - gap), (GAP56, y), (q[0], y)], width=0.6, color="muted")
            c.arrow((q[0], y), (q[0], q[1] + gap), width=0.6, color="muted")
            continue
        if (a, b) == (6, 7):
            p, q = side(6, "b", 0.8), side(7, "t", 0.3)
            c.arrow((p[0], p[1] - gap), (q[0], q[1] + gap), width=0.6)
            continue
        sa, sb = plain[(a, b)]
        p, q = side(a, sa), side(b, sb)
        p = (p[0] + (gap if sa == "r" else -gap), p[1])
        q = (q[0] - (gap if sb == "l" else -gap), q[1])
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
            x += 1.0 + 0.2 * max(len(words), 20)   # room for a longer translation of a short name
