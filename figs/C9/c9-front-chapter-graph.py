"""C9, front matter, fig:c9-chapter-graph. The eleven chapters of C9 and the arrows between them.

A solid arrow from one chapter to another says that the second chapter uses the first. The program computes the solid
arrows from the list of chapter uses below. It draws an arrow only when no path of other solid arrows already gives
it, checks that the uses form no cycle, and checks that each reading path of the front matter holds every unit that it
uses. Sections 4.3, 5.1, 8.6, 8.7 and 9.8, the paragraph on EdDSA in Section 8.6 and the attack on nonces of Section
10.3 are units of their own. A dashed arrow is a use of one section, or by one section, that no path of solid arrows
gives; the numbers of the sections stand beside it.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

TITLES = {1: "1 Security games", 2: "2 Pseudorandomness", 3: "3 Encryption", 4: "4 Hash functions", 5: "5 RSA",
          6: "6 Diffie-Hellman", 7: "7 Elliptic curves", 8: "8 Signatures", 9: "9 Zero knowledge",
          10: "10 Lattices, LWE", 11: "11 Standards"}
PART = {1: "I", 2: "I", 3: "I", 4: "I", 5: "II", 6: "II", 7: "II", 8: "III", 9: "III", 10: "IV", 11: "IV"}
# The units that each unit uses, from docs/plan/54_c9.md, Section 5. A number is a chapter without the sections that
# are units of their own, and a string is such a section. "8.6e" is the paragraph on EdDSA in Section 8.6.
USES = {1: [], 2: [1], 3: [1, 2], "4.3": [1], 4: [1, 2, 3, "4.3"], "5.1": [1], 5: [1, 3, 4, "5.1"], 6: [1, 4, 5],
        7: [1, 4, 5, 6], "8.6": [6, 4], 8: [1, 2, 4, 5, 6, "8.6"], "8.6e": ["8.6", 7],
        "8.7": [8, 7], 9: [1, 2, 4, 6, 8],
        "9.8": [9, 6, 7], 10: [1, "4.3", "5.1"], 11: [1, 3, 4, 5, 6, "8.6", 8, 10]}
CHAPTER = {u: int(str(u).split(".")[0]) for u in USES}
NAME = {u: "8.6" if u == "8.6e" else str(u) for u in USES}
WHOLE = [u for u in USES if isinstance(u, int)]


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


# No cycle: every use points to an earlier chapter, or stays inside its chapter, where no unit reaches itself.
assert all(CHAPTER[u] <= CHAPTER[c] for c, us in USES.items() for u in us)
assert all(c not in closure(us) for c, us in USES.items())
# The reading paths of the front matter contain every unit that they use.
CORE = chapters(1, 2, 3, 4)
PUBLIC = CORE | chapters(5, 6)
SIGNATURES = PUBLIC | {8, "8.6", 9}
PATHS = {"core": CORE, "public-key": PUBLIC, "curves": PUBLIC | chapters(7), "signatures": SIGNATURES,
         "milestone": {1, "4.3", "5.1", 10}, "standards": PUBLIC | {8, "8.6", 10, 11},
         "one semester": PUBLIC | {8, "8.6"}}
assert all(closure(p) == p for p in PATHS.values())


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


# Solid: uses between whole chapters, without those that a path of other solid arrows gives.
SOLID = {(u, c) for c in WHOLE for u in USES[c] if isinstance(u, int)}
ARROWS = sorted(e for e in SOLID if not reaches(SOLID - {e}, *e))
assert ARROWS == [(1, 2), (1, 10), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (6, 8), (8, 9), (8, 11), (10, 11)]
assert all(reaches(ARROWS, a, b) for a, b in SOLID)
# Dashed: the uses of and by single sections that the solid arrows do not give, with the sections to name.
DASHED = {}
for unit, uses in USES.items():
    for u in uses:
        a, b = CHAPTER[u], CHAPTER[unit]
        if a != b and not reaches(ARROWS, a, b):
            DASHED.setdefault((a, b), []).append(NAME[u if isinstance(u, str) else unit])
DASHED = {e: ", ".join(names) for e, names in DASHED.items()}
assert DASHED == {(4, 10): "4.3", (5, 10): "5.1", (7, 8): "8.6, 8.7", (7, 9): "9.8"}

# The layout, in centimeters. The chain 2, 3, 4, 5, 6, 8, 11 runs around Chapter 10, and Chapter 7 is outside.
XS = [1.6, 5.0, 8.4, 11.8]
COL = {1: 0, 2: 1, 3: 2, 4: 2, 5: 2, 6: 2, 8: 2, 9: 2, 7: 3, 10: 1, 11: 1}
ROW = {1: 0, 2: 0, 3: 0, 4: 1, 10: 2, 5: 2, 6: 3, 7: 3, 8: 4, 9: 5, 11: 5}
BW, BH, STEP = 2.9, 0.84, 1.24
X = {c: XS[COL[c]] for c in TITLES}
Y = {c: -STEP * ROW[c] for c in TITLES}
assert len({(ROW[c], COL[c]) for c in TITLES}) == len(TITLES)        # one box in each place
assert all(text_size(TITLES[c], "footnotesize")[0] + 0.1 < BW for c in TITLES)
GAP, OFF = 0.05, 0.75
COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4"}


def route(a, b):
    """The corner points of the arrow from a to b."""
    if ROW[a] == ROW[b]:
        s = 1 if X[b] > X[a] else -1
        return [(X[a] + s * (BW / 2 + GAP), Y[a]), (X[b] - s * (BW / 2 + GAP), Y[b])]
    s = -1 if ROW[b] > ROW[a] else 1
    if COL[a] == COL[b]:
        return [(X[a], Y[a] + s * (BH / 2 + GAP)), (X[b], Y[b] - s * (BH / 2 + GAP))]
    if a == 7:      # down from Chapter 7, then left; the two arrows leave at different places
        x = X[7] + (-0.4 if b == 8 else 0.4)
        return [(x, Y[7] - BH / 2 - GAP), (x, Y[b]), (X[b] + BW / 2 + GAP, Y[b])]
    if a == 1:      # down from Chapter 1, then right to Chapter 10
        return [(X[1], Y[1] - BH / 2 - GAP), (X[1], Y[b]), (X[b] - BW / 2 - GAP, Y[b])]
    x = X[10] + OFF     # left from Chapter 4 to 10, or from Chapter 8 to 11
    return [(X[a] - BW / 2 - GAP, Y[a]), (x, Y[a]), (x, Y[b] - s * (BH / 2 + GAP))]


# No arrow passes through a box that it does not join.
for (a, b) in ARROWS + list(DASHED):
    pts = route(a, b)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for c in TITLES:
            if c not in (a, b):
                assert (max(x0, x1) < X[c] - BW / 2 or min(x0, x1) > X[c] + BW / 2
                        or max(y0, y1) < Y[c] - BH / 2 or min(y0, y1) > Y[c] + BH / 2), (a, b, c)

ALT = ("Eleven boxes, one for each chapter, and arrows between them. Solid arrows lead from Chapter 1 through 2, 3, 4, "
       "5 and 6 to 8, and from 8 to 9 and to 11. A solid arrow leads from 6 to 7, one from 1 to 10 and one from 10 "
       "to 11. Dashed arrows lead from 4 and 5 to 10, with the numbers 4.3 and 5.1, and from 7 to 8 and 9, with the "
       "numbers 8.6, 8.7 and 9.8. Each box names its part, and the boxes of each part share a color.")


@figure("c9-front-chapter-graph", size=(FULL, 2.85), alt=ALT)
def chapter_graph(c):
    for ch, title in TITLES.items():
        x, y, col = X[ch], Y[ch], COLOR[PART[ch]]
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.12, color=col, width=0.6,
                       fill=tint(col, 0.88))
        c.text((x, y + 0.19), title, size="footnotesize")
        c.text((x, y - 0.19), f"Part {PART[ch]}", size="footnotesize", color="muted")
    for a, b in ARROWS:
        c.path(route(a, b), width=0.6, arrow="->")
    for (a, b), name in DASHED.items():
        pts = route(a, b)
        c.path(pts, width=0.6, dash="dashed", arrow="->")
        if len(pts) == 2:
            x = (pts[0][0] + pts[1][0]) / 2
        elif a == 7:
            x = (X[8] + BW / 2 + X[7] - 0.4) / 2
        else:
            x = (X[a] - BW / 2 + X[10] + OFF) / 2
        c.text((x, pts[-1][1] + 0.2 if a in (5, 7) else Y[a] + 0.2), name, size="footnotesize", color="muted")
