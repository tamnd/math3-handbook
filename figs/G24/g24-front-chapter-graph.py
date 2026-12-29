"""G24, front matter, fig:g24-chapter-graph. The twelve chapters of G24 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program takes the uses of each
chapter from docs/plan/94_g24.md, draws only the arrows that do not follow from a chain of others, and checks that the
drawn arrows give back every use. It checks that no arrow runs through a box and that no two arrows cross. It also
checks the reading paths of the front matter: each path holds every chapter that its chapters use.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Directed angles", 2: "Angle chasing", 3: "Radical axis", 4: "Ceva, Menelaus", 5: "Triangle circles",
          6: "Homothety", 7: "Sines, lengths", 8: "Complex numbers", 9: "Barycentric", 10: "Inversion",
          11: "Poles, polars", 12: "Feuerbach"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6], "III": [7, 9, 8], "IV": [11, 12, 10]}
USES = {2: [1], 3: [1, 2], 4: [1, 3], 5: [2, 3, 4], 6: [2, 3, 5], 7: [2, 4], 8: [1, 5, 6], 9: [3, 4, 5, 7],
        10: [3, 5, 6], 11: [3, 4, 7, 10], 12: [5, 6, 9, 10, 11]}
assert all(u < c for c, us in USES.items() for u in us)   # no cycle: every use goes back


def reach(edges):
    """All pairs (a, b) with a path of the given edges from a to b."""
    out = set(edges)
    for _ in TITLES:
        out |= {(a, d) for a, b in out for c, d in out if b == c}
    return out


USED = {(u, c) for c, us in USES.items() for u in us}
ALL = reach(USED)
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in ALL and (m, b) in ALL for m in TITLES))
assert ARROWS == [(1, 2), (2, 3), (3, 4), (4, 5), (4, 7), (5, 6), (5, 9), (6, 8), (6, 10), (7, 9), (7, 11), (9, 12),
                  (10, 11), (11, 12)]
assert USED <= reach(ARROWS)

# The reading paths. Chapter 8 uses Chapter 6 only for its problems on spiral similarity, and the path of coordinates
# leaves them out. The last path takes from Chapter 12 only the proof by inversion, which uses Chapters 5, 6 and 10.
for path, free in (({1, 2, 3, 4, 5, 6, 7}, set()), ({1, 2, 3, 4, 5, 7, 8, 9}, {(6, 8)}),
                   ({1, 2, 3, 4, 5, 6, 10, 12}, {(9, 12), (11, 12)})):
    assert all(u in path or (u, c) in free for c in path for u in USES.get(c, []))

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are three columns and four rows.
W, H = 5.0, 0.95
XS, YS = [3.0, 9.4, 15.8], [9.6, 6.6, 3.6, 0.6]
AT = {n: (XS[i], YS[j]) for j, p in enumerate(PARTS.values()) for i, n in enumerate(p)}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
FRAME = {p: (0.1, YS[j] - 0.8, 18.7, YS[j] + 1.25) for j, p in enumerate(PARTS)}

g = 0.08
LOW, RIGHT, BETWEEN = -0.65, 19.3, (YS[0] - 0.8 + YS[1] + 1.25) / 2
ROUTE = {
    (3, 4): [(XS[2], BOX[3][1] - g), (XS[2], BETWEEN), (XS[0], BETWEEN), (XS[0], BOX[4][3] + g)],
    (6, 10): [(BOX[6][2] + g, YS[1]), (RIGHT, YS[1]), (RIGHT, YS[3]), (BOX[10][2] + g, YS[3])],
    (10, 11): [(XS[2], BOX[10][1] - g), (XS[2], LOW), (XS[0], LOW), (XS[0], BOX[11][1] - g)],
}
for a, b in ARROWS:
    if (a, b) in ROUTE:
        continue
    (ax, ay), (bx, by) = AT[a], AT[b]
    if ay == by:   # along a row
        d = 1 if ax < bx else -1
        ROUTE[a, b] = [(ax + d * (W / 2 + g), ay), (bx - d * (W / 2 + g), by)]
    else:          # along a column
        assert ax == bx, (a, b)
        d = 1 if ay < by else -1
        ROUTE[a, b] = [(ax, ay + d * (H / 2 + g)), (bx, by - d * (H / 2 + g))]


def meets(p, q, box):
    """Whether the segment from p to q, horizontal or vertical, meets the box."""
    (x0, y0), (x1, y1) = p, q
    return (min(x0, x1) <= box[2] and box[0] <= max(x0, x1) and min(y0, y1) <= box[3] and box[1] <= max(y0, y1))


def cross(p, q, r, s):
    """Whether a horizontal and a vertical segment cross."""
    if p[1] != q[1]:
        p, q, r, s = r, s, p, q
    return (p[1] == q[1] and r[0] == s[0] and min(p[0], q[0]) < r[0] < max(p[0], q[0])
            and min(r[1], s[1]) < p[1] < max(r[1], s[1]))


SEGS = {e: list(zip(pts, pts[1:])) for e, pts in ROUTE.items()}
assert all(p[0] == q[0] or p[1] == q[1] for segs in SEGS.values() for p, q in segs)
assert not any(meets(p, q, BOX[n]) for segs in SEGS.values() for p, q in segs for n in BOX)
assert not any(cross(*s, *t) for e in SEGS for f in SEGS if e < f for s in SEGS[e] for t in SEGS[f])

ALT = ("Twelve boxes, one for each chapter of the book, with its number and a short title, in four labeled frames, one "
       "below the other. From left to right, the frame of Part I has Chapters 1, 2 and 3, Part II has 4, 5 and 6, "
       "Part III has 7, 9 and 8, and Part IV has 11, 12 and 10. Arrows go right from 1 to 2, 2 to 3, 4 to 5, 5 to 6, "
       "7 to 9 and 11 to 12. Arrows go down from 4 to 7, 7 to 11, 5 to 9, 9 to 12 and 6 to 8. An arrow goes from 3 "
       "back to the left side and down to 4. An arrow from 6 runs along the right side down to 10, and an arrow "
       "from 10 runs along the bottom to 11.")


@figure("g24-front-chapter-graph", size=(FULL, 2.9), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.2, y1 - 0.35), f"Part {p}", pos="right", color="accent")
    for n, (x0, y0, x1, y1) in BOX.items():
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
        c.text(AT[n], f"{n} {TITLES[n]}", size="footnotesize")
    for a, b in ARROWS:
        pts = ROUTE[a, b]
        if len(pts) == 2:
            c.arrow(*pts, width=0.6)
        else:
            c.polyline(pts, width=0.6, arrow="->")
