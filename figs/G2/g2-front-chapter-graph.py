"""G2, front matter, fig:g2-chapter-graph. The twelve chapters of G2 as boxes colored by part, with an arrow from a
chapter to each chapter that uses it directly.

USES lists the chapters that each chapter uses (section 4 of docs/plan/29_g2.md). The figure draws only the arrows of
the transitive reduction: an arrow a -> b is left out when b reaches a through other arrows. The program computes the
reduction, checks it against the arrows that it draws, and checks that every arrow goes from a smaller chapter number
to a larger one, so the graph has no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = [("I", "Euclidean geometry and its groups", [1, 2, 3, 4]), ("II", "Affine geometry and quadrics", [5, 6]),
         ("III", "The sphere and the projective plane", [7, 8, 9]), ("IV", "Hyperbolic geometry and Klein", [10, 11, 12])]
COLOR = {n: f"series{i + 1}" for i, (_, _, chs) in enumerate(PARTS) for n in chs}
TITLE = {1: ("Axioms", ""), 2: ("Plane", "isometries"), 3: ("Space", "isometries"), 4: ("Wallpaper", "groups"),
         5: ("Affine", "geometry"), 6: ("Conics and", "quadrics"), 7: ("Spherical", "geometry"),
         8: ("Projective", "plane"), 9: ("Projective", "maps"), 10: ("Hyperboloid", ""), 11: ("Disc and", "half-plane"),
         12: ("Erlangen", "program")}
USES = {1: [], 2: [1], 3: [2], 4: [2], 5: [2], 6: [5], 7: [3], 8: [5], 9: [8], 10: [6, 7], 11: [10],
        12: [2, 7, 9, 10, 11]}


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
assert EDGES == [(1, 2), (2, 3), (2, 4), (2, 5), (3, 7), (5, 6), (5, 8), (6, 10), (7, 10), (8, 9), (9, 12),
                 (10, 11), (11, 12)]
assert all(a < b for a, b in EDGES)   # no cycle

W, H, STEP = 3.35, 1.1, 3.75
ROW = {"top": 3.7, "mid": 1.85, "low": 0.0}
AT = {1: (0, ROW["top"]), 2: (STEP, ROW["top"]), 3: (2 * STEP, ROW["top"]), 7: (3 * STEP, ROW["top"]),
      10: (4 * STEP, ROW["top"]),
      4: (STEP, ROW["mid"]), 5: (2 * STEP, ROW["mid"]), 6: (3 * STEP, ROW["mid"]), 11: (4 * STEP, ROW["mid"]),
      8: (2 * STEP, ROW["low"]), 9: (3 * STEP, ROW["low"]), 12: (4 * STEP, ROW["low"])}
BOX = {n: (x, y, x + W, y + H) for n, (x, y) in AT.items()}
SMALL = "footnotesize"

ALT = ("Twelve boxes, one for each chapter of the book, colored by part, in three rows. The upper row runs left to "
       "right through Chapters 1, 2, 3, 7 and 10 with arrows. Chapter 2 also leads down to Chapter 4 and down to the "
       "right to Chapter 5. The middle row holds Chapters 4, 5, 6 and 11; Chapter 5 leads to Chapter 6, and Chapter 6 "
       "leads up to Chapter 10. Chapter 10 leads down to Chapter 11. The lower row holds Chapters 8, 9 and 12: "
       "Chapter 5 leads down to Chapter 8, then 8 to 9 and 9 to 12, and Chapter 11 leads down to Chapter 12. A legend "
       "at the top names the four parts.")


def side(n, s, t=0.5):
    x0, y0, x1, y1 = BOX[n]
    return {"r": (x1, y0 + t * (y1 - y0)), "l": (x0, y0 + t * (y1 - y0)), "t": (x0 + t * (x1 - x0), y1),
            "b": (x0 + t * (x1 - x0), y0)}[s]


def segment_misses(p, q, n):
    """True if the segment from p to q stays outside the box of chapter n (checked at 200 points)."""
    x0, y0, x1, y1 = BOX[n]
    for k in range(201):
        x = p[0] + (q[0] - p[0]) * k / 200
        y = p[1] + (q[1] - p[1]) * k / 200
        if x0 < x < x1 and y0 < y < y1:
            return False
    return True


# the two diagonal arrows: their ends on the boxes, and the boxes they must not cross
DIAG = {(2, 5): (("b", 0.85), ("t", 0.15)), (6, 10): (("t", 0.85), ("b", 0.15))}
for (a, b), ((sa, ta), (sb, tb)) in DIAG.items():
    p, q = side(a, sa, ta), side(b, sb, tb)
    assert all(segment_misses(p, q, n) for n in BOX if n not in (a, b)), (a, b)


@figure("g2-front-chapter-graph", size=(FULL, 2.0), alt=ALT)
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
    plain = {(1, 2): ("r", "l"), (2, 3): ("r", "l"), (3, 7): ("r", "l"), (7, 10): ("r", "l"), (5, 6): ("r", "l"),
             (8, 9): ("r", "l"), (9, 12): ("r", "l"), (2, 4): ("b", "t"), (5, 8): ("b", "t"), (10, 11): ("b", "t"),
             (11, 12): ("b", "t")}
    assert set(plain) | set(DIAG) == set(EDGES)
    for a, b in EDGES:
        if (a, b) in DIAG:
            (sa, ta), (sb, tb) = DIAG[(a, b)]
            p, q = side(a, sa, ta), side(b, sb, tb)
            dy = gap if q[1] > p[1] else -gap
            c.arrow((p[0], p[1] + dy), (q[0], q[1] - dy), width=0.6)
            continue
        sa, sb = plain[(a, b)]
        p, q = side(a, sa), side(b, sb)
        if sa == "r":
            p, q = (p[0] + gap, p[1]), (q[0] - gap, q[1])
        else:
            p, q = (p[0], p[1] - gap), (q[0], q[1] + gap)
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
