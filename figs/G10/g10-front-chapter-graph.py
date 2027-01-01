"""G10, front matter, fig:g10-chapter-graph. The eleven chapters of G10 in their four parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program takes the chapter uses
of the plan (docs/plan/112_g10.md, Section 4), checks that they form no cycle, and draws only the arrows that do not
follow from a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also
checks the reading paths of the front matter with the table of section uses of the plan: each path contains every
section that its sections use, once the opening section x.1 of each chapter on the path is added.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Homotopy groups", 2: "Fibrations", 3: "Whitehead-Hurewicz", 4: "Eilenberg-MacLane",
          5: "Postnikov towers", 6: "Serre sequence", 7: "Steenrod squares", 8: "Spheres", 9: "Simplicial sets",
          10: "Spectra", 11: "Adams sequence"}
PARTS = {"I": [1, 2, 3], "II": [4, 5], "III": [6, 7, 8], "IV": [9, 10, 11]}
MILESTONE = {1, 2, 3, 4, 5, 6, 8}   # the chapters on the path to Serre's theorem
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3, 4], 6: [1, 2, 3, 4, 5], 7: [1, 2, 3, 4, 6],
        8: [1, 2, 3, 4, 5, 6, 7], 9: [1, 2, 3], 10: [1, 2, 3, 4, 7], 11: [7, 8, 10]}
assert all(u < c for c, us in USES.items() for u in us)   # no cycle: every use goes back


def reach(edges):
    out = set(edges)
    for _ in TITLES:
        out |= {(a, d) for a, b in out for c, d in out if b == c}
    return out


USED = {(u, c) for c, us in USES.items() for u in us}
FULL_REACH = reach(USED)
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in FULL_REACH and (m, b) in FULL_REACH for m in TITLES))
assert ARROWS == [(1, 2), (2, 3), (3, 4), (3, 9), (4, 5), (5, 6), (6, 7), (7, 8), (7, 10), (8, 11), (10, 11)], ARROWS
assert USED <= reach(ARROWS)

# The table of section uses of the plan, with the rows of Chapter 1 as the chapter has them. A section that the
# table does not name uses no section.
SEC_USES = {
    "1.3": "1.2", "1.4": "1.2 1.3", "1.5": "1.2 1.3", "1.6": "1.2", "1.7": "1.2 1.3 1.6", "1.8": "1.2 1.3 1.6",
    "2.3": "1.2 1.5 2.2", "2.4": "1.2 1.4 2.2 2.3", "2.5": "1.5 1.6 2.2 2.3", "2.6": "1.3 2.2 2.5", "2.7": "1.6",
    "2.8": "1.6 2.3 2.5",
    "3.2": "1.2 1.3 1.5", "3.3": "1.5 3.2", "3.4": "1.5 3.2", "3.5": "1.2 1.6 2.3 3.2 3.4",
    "3.6": "1.2 1.5 3.2 3.3 3.4 3.5", "3.7": "1.5 3.2 3.3 3.4 3.6", "3.8": "3.2 3.5 3.6 3.7",
    "4.2": "1.4 2.3 2.4 3.2 3.5", "4.3": "1.6 2.3 2.5 3.2 3.5 4.2", "4.4": "1.6 2.7 3.3 4.3",
    "4.5": "1.3 3.2 3.6 4.2 4.3 4.4", "4.6": "1.6 2.7 3.2 3.3 4.4", "4.7": "3.6 4.2", "4.8": "1.4 1.7 4.3 4.5",
    "5.2": "2.3 2.5 3.2 4.2", "5.3": "2.2 2.3 5.2", "5.4": "1.3 2.5 2.8 3.7 4.5 5.2", "5.5": "1.4 2.3 2.5 4.2 5.2",
    "5.6": "2.5 3.2 3.7 5.2 5.4", "5.7": "2.8 4.5 5.4", "5.8": "3.3 3.6 4.5 5.2 5.4",
    "6.2": "1.3 2.5 2.6 3.3", "6.3": "2.2 2.6 3.3 6.2", "6.4": "6.2 6.3", "6.5": "1.6 2.4 2.5 6.3 6.4",
    "6.6": "2.5 4.2 4.3 6.4", "6.7": "2.5 3.6 4.3 5.5 6.3", "6.8": "6.7",
    "7.2": "4.5", "7.3": "4.2 4.5 4.7 7.2", "7.4": "7.3", "7.5": "7.3 7.4", "7.6": "1.8 2.7 3.5 7.3 7.4",
    "7.7": "2.5 4.2 4.3 6.4 6.6 7.3 7.4",
    "8.2": "2.5 4.3 4.5 5.5 6.4 6.6 6.7", "8.3": "2.5 3.5 4.3 6.4 6.6 6.7 6.8 8.2",
    "8.4": "2.5 4.3 5.5 6.4 6.6 6.7 8.2", "8.5": "3.5 3.6 4.2 5.5 6.4", "8.6": "3.5 5.5 6.4 6.6 7.6 7.7 8.5",
    "8.7": "2.3 2.4 2.8 3.5 5.5 6.4 6.6 7.4 7.7 8.4 8.5 8.6", "8.8": "1.6 1.7 1.8 2.5 2.6 3.3 3.5 3.7 6.3",
    "9.3": "9.2", "9.4": "9.2 9.3", "9.6": "9.5", "9.7": "1.5 2.2 3.2 3.3 9.5 9.6", "9.8": "9.3 9.4 9.5 9.6 9.7",
    "10.2": "1.6 1.8 2.7 3.4 3.5", "10.3": "3.5 4.4 10.2", "10.4": "1.6 10.3", "10.5": "1.5 3.2 3.6 10.3 10.4",
    "10.6": "2.7 3.4 10.4", "10.7": "4.4 4.5 7.2 7.7 10.3 10.4 10.6", "10.8": "3.4 3.5 10.2 10.3 10.7",
    "11.2": "7.4 7.5 7.7", "11.3": "7.4 7.7 11.2", "11.4": "10.6 10.7 11.2", "11.5": "8.3 10.5 10.6 10.7 11.2 11.4",
    "11.6": "8.3 8.5 8.7 11.2 11.3 11.5", "11.7": "7.6 10.6 10.7 11.2 11.5",
}
SEC = {k: set(v.split()) for k, v in SEC_USES.items()}
# each section use is a use of the chapters
for s, us in SEC.items():
    c = int(s.split(".")[0])
    for u in us:
        cu = int(u.split(".")[0])
        assert cu == c or cu in USES.get(c, []), (s, u)


def sections(spec):
    """The sections named by a list such as "1.2-1.6, 1.8"."""
    out = set()
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            c, x = a.split(".")
            c2, y = b.split(".")
            assert c == c2
            out |= {f"{c}.{k}" for k in range(int(x), int(y) + 1)}
        else:
            out.add(part)
    return out


PATHS = {
    "milestone": "1.2-1.6, 2.2-2.7, 3.2-3.6, 4.2-4.5, 5.2, 5.5, 6.2-6.4, 6.6-6.8, 8.2, 8.3",
    "third stem": "1.2-1.6, 1.8, 2.2-2.8, 3.2-3.6, 4.2-4.5, 4.7, 5.2, 5.5, 6.2-6.4, 6.6, 6.7, 7.2-7.4, 7.6, 7.7, "
                  "8.2, 8.4-8.7",
    "James": "1.2, 1.3, 1.5-1.8, 2.2, 2.3, 2.5, 2.6, 3.2-3.7, 6.2, 6.3, 8.8",
    "Postnikov": "1.2-1.6, 2.2-2.5, 2.7, 2.8, 3.2-3.7, 4.2-4.5, 5.2-5.4, 5.6, 5.8",
    "Steenrod": "1.2-1.6, 1.8, 2.2-2.7, 3.2-3.6, 4.2-4.5, 4.7, 6.2-6.4, 6.6, 7.2-7.4, 7.6, 7.7",
    "simplicial": "1.2, 1.3, 1.5, 2.2, 3.2, 3.3, 9.2-9.8",
    "spectra": "1.2-1.6, 1.8, 2.2-2.7, 3.2-3.6, 4.2-4.5, 4.7, 6.2-6.4, 6.6, 7.2-7.4, 7.7, 10.2-10.4, 10.6-10.8",
    "Adams": "1.2-1.6, 1.8, 2.2-2.8, 3.2-3.6, 4.2-4.5, 4.7, 5.2, 5.5, 6.2-6.4, 6.6-6.8, 7.2-7.7, 8.2-8.7, "
             "10.2-10.7, 11.2-11.7",
    "semester": "1.2-1.8, 2.2-2.8, 3.2-3.8, 4.2-4.8, 5.2-5.5",
}
MISSING = {}
for name, spec in PATHS.items():
    p = sections(spec)
    p |= {f"{s.split('.')[0]}.1" for s in p}
    need = set().union(*(SEC.get(s, set()) for s in p))
    if need - p:
        MISSING[name] = sorted(need - p)
assert not MISSING, MISSING   # each reading path holds every section that it uses

# The layout, in the units of the canvas: (x, y) is the centre of a chapter box. Each part is one row; the rows go up,
# and each arrow runs along a row or straight up where two boxes have the same x. The arrow from 3 to 9 goes round
# the right side of Parts II and III.
W, H = 5.4, 1.0
ROW = {"I": 0.8, "II": 3.6, "III": 6.4, "IV": 9.2}
AT = {1: (3.0, ROW["I"]), 2: (9.0, ROW["I"]), 3: (15.0, ROW["I"]),
      4: (15.0, ROW["II"]), 5: (21.0, ROW["II"]),
      6: (21.0, ROW["III"]), 7: (15.0, ROW["III"]), 8: (9.0, ROW["III"]),
      11: (9.0, ROW["IV"]), 10: (15.0, ROW["IV"]), 9: (21.0, ROW["IV"])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, -0.1, 18.3, 2.3), "II": (11.9, 2.7, 24.0, 5.1), "III": (5.9, 5.5, 24.0, 7.9),
         "IV": (5.9, 8.3, 24.0, 10.7)}
for p, chs in PARTS.items():
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p
ROUND = 24.7   # the x of the vertical run of the arrow from 3 to 9, right of all frames
assert ROUND > max(f[2] for f in FRAME.values())
for a, b in ARROWS:
    if (a, b) == (3, 9):
        continue
    assert AT[a][1] == AT[b][1] or AT[a][0] == AT[b][0], (a, b)
    if AT[a][0] == AT[b][0]:   # a vertical arrow passes no box between its ends
        lo, hi = sorted((AT[a][1], AT[b][1]))
        assert not any(n not in (a, b) and AT[n][0] == AT[a][0] and lo < AT[n][1] < hi for n in AT), (a, b)

ALT = ("Eleven small boxes, one for each chapter of the book, with its number and a short title, in four labelled "
       "frames for the four parts, one row for each part. Chapters 1 to 6 and 8 are shaded. Part I runs along the "
       "bottom, with Chapters 1, 2 and 3 from left to right and arrows from 1 to 2 and from 2 to 3. Part II is above "
       "it: Chapter 4 stands above 3, with an arrow up from 3, and Chapter 5 is to its right, with an arrow from 4. "
       "Part III is next: Chapter 6 stands above 5, with an arrow up from 5, and Chapters 7 and 8 follow to the left, "
       "with arrows from 6 to 7 and from 7 to 8. Part IV is at the top: Chapter 10 stands above 7 and Chapter 11 "
       "above 8, with arrows up from 7 to 10 and from 8 to 11, and an arrow from 10 to 11. Chapter 9 is at the right "
       "end of the top row; an arrow from Chapter 3 goes round the right side of the figure up to it.")


@figure("g10-front-chapter-graph", size=(FULL, 2.7), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.2, y1 - 0.35), f"Part {p}", pos="right", color="accent")
    for n, (x0, y0, x1, y1) in BOX.items():
        core = n in MILESTONE
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if core else "ink", width=0.6,
                       fill=tint("accent", 0.88) if core else "white")
        c.text(AT[n], f"{n} {TITLES[n]}", size="footnotesize")
    g = 0.08
    for a, b in ARROWS:
        (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = BOX[a], BOX[b]
        (ax, ay), (bx, by) = AT[a], AT[b]
        if (a, b) == (3, 9):
            c.path([(ax1 + g, ay), (ROUND, ay), (ROUND, by), (bx1 + g, by)], color="ink", width=0.6, arrow="->")
        elif ay == by:
            if ax < bx:
                c.arrow((ax1 + g, ay), (bx0 - g, by), width=0.6)
            else:
                c.arrow((ax0 - g, ay), (bx1 + g, by), width=0.6)
        else:
            c.arrow((ax, ay1 + g), (bx, by0 - g), width=0.6)
