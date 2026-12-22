"""P4, front matter, fig:p4-chapter-graph. The thirteen chapters of P4 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program computes the arrows
from the list of chapter uses below, checks that the uses form no cycle, and checks that each reading path of the
front matter holds every chapter that it uses. Some paths take a few sections of a chapter, so the program works
with these sections as separate units. These are Sections 7.1 to 7.3 and 7.8, Sections 9.1 to 9.6, Sections 11.1, 11.2
and 11.7, Section 11.4, and Sections 12.1 to 12.6. It leaves out the arrow from chapter a to chapter b only when the
other chapters that b uses already need all that b needs of a. Chapter 10 uses all of Chapter 1, but that arrow is
left out, since Sections 9.1 to 9.6 use all of Chapter 1 too. Chapter 13 uses Section 11.4, and Chapter 12 does not,
so the arrow from Chapter 11 to Chapter 13 stays. Chapter 10 uses only Sections 9.4 to 9.6 of Chapter 9, Chapter 12
only Sections 11.2 and 11.7, and Chapter 13 only Sections 11.4 and 11.7, so these arrows are dashed. The program also
checks that no arrow crosses a box, that no two arrows share an end, and that only one pair of arrows cross.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

TITLES = {1: "1 Kolmogorov", 2: "2 Chains", 3: "3 Harmonic", 4: "4 Mixing", 5: "5 Poisson", 6: "6 Queues",
          7: "7 Renewal", 8: "8 Branching", 9: "9 Gaussian", 10: "10 Construction", 11: "11 Paths",
          12: "12 Martingales", 13: "13 Donsker"}
PART = {1: "I", 2: "II", 3: "II", 4: "II", 5: "III", 6: "III", 7: "III", 8: "III", 9: "IV", 10: "IV", 11: "IV",
        12: "IV", 13: "V"}
# The units that each unit uses, from docs/plan/51_p4.md, Section 5, step 3, and the section plans of Section 3.
# "7a" is Sections 7.1 to 7.3 and 7.8 (renewal processes, the elementary renewal theorem and the central limit theorem
# for chains), and "7" is Sections 7.4 to 7.7. "9a" is Sections 9.1 to 9.6, and "9" is Sections 9.7 and 9.8. "11a" is
# Sections 11.1, 11.2 and 11.7 (the Markov property, Blumenthal's law and the zero set), "11b" is Section 11.4 (the
# law of the iterated logarithm), and "11" is the rest of Chapter 11. "12a" is Sections 12.1 to 12.6, and "12" is
# Sections 12.7 and 12.8. Chapter 2 uses Section 1.7, Chapter 4 the convergence theorem of Chapter 2, and Chapter 7
# the excursions and the convergence theorem of Chapter 2. Section 7.7 uses the Poisson arrivals of Chapter 5. Chapter
# 8 uses Chapter 2. Chapter 10 uses Chapter 1 and Sections 9.4 to 9.6. Chapter 11 uses Chapter 10. Chapter 12 uses
# Sections 11.2 and 11.7, and Chapter 13 uses Chapters 10 and 12, Sections 11.4 and 11.7, and Section 9.5. The Link
# sections are not counted as uses.
USES = {1: [], 2: [1], 3: [2], 4: [2], 5: [1], 6: [2, 5], "7a": [2], 7: ["7a", 5], 8: [2], "9a": [1], 9: ["9a"],
        10: [1, "9a"], "11a": [10], "11b": ["11a"], 11: ["11b"], "12a": ["11a"], 12: ["12a"],
        13: [10, "11a", "11b", 12, "9a"]}
CHAPTER = {u: int(str(u).rstrip("ab")) for u in USES}
SPLIT = {("7a", 7), ("9a", 9), ("11a", "11b"), ("11b", 11), ("12a", 12)}


def closure(units):
    """The units together with every unit that they use, directly or through others."""
    out, todo = set(units), list(units)
    while todo:
        for u in USES[todo.pop()]:
            if u not in out:
                out.add(u)
                todo.append(u)
    return out


def chapters(*cs):
    """The units of whole chapters."""
    return {u for u in USES if CHAPTER[u] in cs}


# No cycle: every use points back to a unit of an earlier chapter, or from the rest of a chapter to its first part.
assert all(CHAPTER[u] < CHAPTER[c] or (u, c) in SPLIT for c, us in USES.items() for u in us)
# The reading paths of the front matter contain every unit that they use.
PATHS = {"core": chapters(1, 2, 5, 9, 10), "milestone": chapters(1, 10, 11, 12, 13) | {"9a"},
         "P6": chapters(1, 5, 9, 10, 11, 12, 13), "P14 and D15": chapters(1, 2, 3, 4),
         "C13": chapters(1, 2, 3, 4) | {"7a"}, "queues": chapters(1, 2, 3, 5, 6, 7),
         "C23": chapters(1, 2, 5, 7, 8), "D18": chapters(1, 2, 5, 8),
         "one semester": chapters(1, 2, 3, 5, 9, 10) | {"11a", "12a"}}
assert all(closure(p) == p for p in PATHS.values())
# The milestone path leaves out Sections 9.7 and 9.8 and Chapters 2 to 8.
assert not PATHS["milestone"] & (chapters(*range(2, 9)) | {9})

# The arrows between chapters. NEED[b][a] is the set of units of chapter a that chapter b needs, directly or through
# other units. The arrow from a to b is left out when the units of the other chapters that b uses directly already
# need all of NEED[b][a]. The arrow is dashed when b needs only a part of chapter a.
def own(ch):
    """The units of chapter ch."""
    return {u for u in USES if CHAPTER[u] == ch}


def direct(b):
    """The units of other chapters that the units of chapter b use."""
    return {u for x in own(b) for u in USES[x] if CHAPTER[u] != b}


EDGES = {(CHAPTER[u], b) for b in TITLES for u in direct(b)}
NEED = {(a, b): closure(direct(b)) & own(a) for a, b in EDGES}
VIA = {(a, b): closure({u for u in direct(b) if CHAPTER[u] != a}) & own(a) for a, b in EDGES}
ARROWS = sorted(e for e in EDGES if not NEED[e] <= VIA[e])
assert ARROWS == [(1, 2), (1, 5), (1, 9), (2, 3), (2, 4), (2, 6), (2, 7), (2, 8), (5, 6), (5, 7), (9, 10),
                  (10, 11), (11, 12), (11, 13), (12, 13)]


def reaches(edges, a, b):
    """Whether a path of the given edges leads from a to b."""
    seen, todo = set(), [a]
    while todo:
        x = todo.pop()
        for u, v in edges:
            if u == x and v not in seen:
                seen.add(v)
                todo.append(v)
    return b in seen


assert all(reaches(ARROWS, a, b) for a, b in EDGES)   # every use is shown by a path of arrows
DASHED = {e for e in ARROWS if NEED[e] != own(e[0])}
# Chapter 10 uses only Sections 9.4 to 9.6, Chapter 12 only 11.2 and 11.7, Chapter 13 only 11.4 and 11.7.
assert DASHED == {(9, 10), (11, 12), (11, 13)}

# The layout: five slots in a row and one row for each depth, in centimeters. Chapter 1 stands by itself in the top row.
# Chapters 2, 8, 5 and 9 form the second row, Chapters 3, 4, 7, 6 and 10 the third, Chapter 11 the fourth, and
# Chapters 12 and 13 the fifth. The dashed arrows go down, since a short arrow along a row would not show its
# dashes. The boxes of a row do not overlap, each box is wide enough for its title, and every arrow goes down or
# right along a row to the next box. Chapters 6 and 7 both use Chapters 2 and 5, so two of these four arrows must
# cross. The gap below the second row is wider to give that crossing room.
SLOT = [1.3, 4.0, 6.7, 9.4, 12.1]
ROW = {1: 0, 2: 1, 8: 1, 5: 1, 9: 1, 3: 2, 4: 2, 7: 2, 6: 2, 10: 2, 11: 3, 12: 4, 13: 4}
X = {1: SLOT[2], 2: SLOT[0], 8: SLOT[1], 5: SLOT[2], 9: SLOT[4], 3: SLOT[0], 4: SLOT[1], 7: SLOT[2], 6: SLOT[3],
     10: SLOT[4], 11: SLOT[4], 12: SLOT[3], 13: SLOT[4]}
assert all(ROW[a] < ROW[b] for a, b in DASHED)
BW = {c: 2.4 for c in TITLES}
BH = 0.84
ROWY = [0.0, -1.35, -3.25, -4.65, -6.0]
Y = {c: ROWY[ROW[c]] for c in TITLES}
for r in range(5):
    row = sorted((X[c] - BW[c] / 2, X[c] + BW[c] / 2) for c in TITLES if ROW[c] == r)
    assert all(a[1] + 0.25 < b[0] for a, b in zip(row, row[1:]))
assert all(X[c] - BW[c] / 2 >= 0.05 and X[c] + BW[c] / 2 <= FULL * 2.54 - 0.05 for c in TITLES)
assert all(text_size(TITLES[c], "footnotesize")[0] + 0.1 < BW[c] for c in TITLES)
assert all(ROW[a] < ROW[b] or (ROW[a] == ROW[b] and X[a] < X[b]) for a, b in ARROWS)
# An arrow along a row joins two neighbours, with no box between them.
assert all(not any(ROW[c] == ROW[a] and X[a] < X[c] < X[b] for c in TITLES) for a, b in ARROWS if ROW[a] == ROW[b])

# The arrows that leave the bottom of a box, or enter its top, are spread along it, 0.3 cm apart, in the order of
# the box at their other end. So no two arrows share an end.
DOWN = [(a, b) for a, b in ARROWS if ROW[a] < ROW[b]]
SPREAD = 0.3


def offset(e, group, key):
    """The offset of the end of arrow e along a box side shared by the arrows of group, ordered by key."""
    group = sorted(group, key=key)
    return SPREAD * (group.index(e) - (len(group) - 1) / 2)


def ends(a, b):
    """The ends of the arrow from box a to box b: right side to left side along a row, else bottom to top."""
    if ROW[a] == ROW[b]:
        return (X[a] + BW[a] / 2 + 0.05, Y[a]), (X[b] - BW[b] / 2 - 0.05, Y[b])
    da = offset((a, b), [e for e in DOWN if e[0] == a], lambda e: X[e[1]])
    db = offset((a, b), [e for e in DOWN if e[1] == b], lambda e: X[e[0]])
    return (X[a] + da, Y[a] - BH / 2 - 0.05), (X[b] + db, Y[b] + BH / 2 + 0.05)


# No arrow passes through a box other than its two ends, with a margin of 0.1 cm.
for a, b in ARROWS:
    (px, py), (qx, qy) = ends(a, b)
    for k in range(401):
        t = k / 400
        x, y = px + t * (qx - px), py + t * (qy - py)
        for c in TITLES:
            if c not in (a, b):
                assert not (abs(x - X[c]) < BW[c] / 2 + 0.1 and abs(y - Y[c]) < BH / 2 + 0.1), (a, b, c)
# The ends of any two arrows are at least 0.25 cm apart.
POINTS = [(e, p) for e in ARROWS for p in ends(*e)]
assert all(abs(p[0] - q[0]) + abs(p[1] - q[1]) >= 0.25 for i, (e, p) in enumerate(POINTS) for f, q in POINTS[i + 1:]
           if e != f)


def crossing(e, f):
    """The parameters (s, t) along arrows e and f where they cross, or None."""
    (p, q), (r, u) = ends(*e), ends(*f)
    d = (q[0] - p[0]) * (u[1] - r[1]) - (q[1] - p[1]) * (u[0] - r[0])
    if abs(d) < 1e-12:
        return None
    s = ((r[0] - p[0]) * (u[1] - r[1]) - (r[1] - p[1]) * (u[0] - r[0])) / d
    t = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d
    return (s, t) if 0 <= s <= 1 and 0 <= t <= 1 else None


CROSS = {(e, f): crossing(e, f) for i, e in enumerate(ARROWS) for f in ARROWS[i + 1:] if crossing(e, f)}
assert set(CROSS) == {((2, 6), (5, 7))}
# The crossing lies well inside both arrows, away from their heads.
assert all(0.2 < s < 0.8 for st in CROSS.values() for s in st)

COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4", "V": "series5"}

ALT = ("Thirteen boxes, one for each chapter, in five rows. Chapter 1 stands by itself in the top row, with arrows down "
       "to Chapters 2, 5 and 9 in the second row. The second row holds Chapters 2, 8, 5 and 9, with an arrow from "
       "Chapter 2 right to Chapter 8. Chapter 2 has arrows down to Chapters 3, 4, 7 and 6 in the third row, and "
       "Chapter 5 has arrows down to Chapters 7 and 6. On the right, a column of arrows goes down from Chapter 9 to "
       "Chapter 10 and on to Chapter 11, and the arrow from 9 to 10 is dashed. The arrows from Chapter 2 to Chapter 6 "
       "and from Chapter 5 to Chapter 7 cross. Chapter 11 has dashed arrows down to Chapter 12 and to "
       "Chapter 13, both in the bottom row, and Chapter 12 has an arrow right to Chapter 13. Each box names "
       "its part on a second line, and the boxes of each part share a color.")


@figure("p4-front-chapter-graph", size=(FULL, 2.8), alt=ALT)
def chapter_graph(c):
    for ch, title in TITLES.items():
        x, y, w, col = X[ch], Y[ch], BW[ch], COLOR[PART[ch]]
        c.rounded_rect(x - w / 2, y - BH / 2, x + w / 2, y + BH / 2, 0.12, color=col, width=0.6,
                       fill=tint(col, 0.88))
        c.text((x, y + 0.19), title, size="footnotesize")
        c.text((x, y - 0.19), f"Part {PART[ch]}", size="footnotesize", color="muted")
    for a, b in ARROWS:
        p, q = ends(a, b)
        c.arrow(p, q, width=0.6, dash="dashed" if (a, b) in DASHED else "solid")
