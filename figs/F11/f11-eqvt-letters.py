"""F11, Chapter 3, fig:eqvt-letters. The 26 capital letters drawn as lines, sorted by their number of holes.

Each letter is a set of strokes, each stroke a polyline in a box of width 1 and height 1.4. Curved strokes are
sampled arcs. The program merges the points of all strokes into one graph (two points are one vertex when they
agree to 1e-6) and computes its cycle rank E - V + C, the number of independent cycles, with C the number of
connected components. It checks the three groups of the caption: 19 letters with rank 0, the six letters A, D, O,
P, Q, R with rank 1, and B with rank 2.
"""

import numpy as np

from mhb.figlib import figure

W, H = 5.3, 1.7
N = 13                                                    # samples on each arc


def arc(cx, cy, rx, ry, a0, a1, n=N):
    """Points of an elliptic arc from the angle a0 to a1 (degrees), as a list of tuples."""
    a = np.radians(np.linspace(a0, a1, n))
    return [(cx + rx * np.cos(t), cy + ry * np.sin(t)) for t in a]


def bowl(y0, y1, depth=0.75):
    """A bowl from (0, y1) to (0, y0) that bulges to the right, as in B, D, P and R."""
    cy, ry = (y0 + y1) / 2, (y1 - y0) / 2
    return [(0.0, y1)] + arc(0.0, cy, depth, ry, 90, -90)[1:-1] + [(0.0, y0)]


OVAL = arc(0.5, 0.7, 0.5, 0.7, 90, 450)[:-1]              # a closed oval, first point on top
OVAL_Q = OVAL + [OVAL[0]]
QTAIL = OVAL[8]                                           # the point of the oval at the angle 330
LETTERS = {
    "A": [[(0, 0), (0.25, 0.7), (0.5, 1.4), (0.75, 0.7), (1, 0)], [(0.25, 0.7), (0.75, 0.7)]],
    "B": [[(0, 0), (0, 0.7), (0, 1.4)], bowl(0.7, 1.4, 0.7), bowl(0, 0.7, 0.85)],
    "C": [arc(0.55, 0.7, 0.5, 0.7, 40, 320)],
    "D": [[(0, 0), (0, 1.4)], bowl(0, 1.4, 0.95)],
    "E": [[(0, 0), (0, 0.7), (0, 1.4)], [(0, 1.4), (0.9, 1.4)], [(0, 0.7), (0.7, 0.7)], [(0, 0), (0.9, 0)]],
    "F": [[(0, 0), (0, 0.7), (0, 1.4)], [(0, 1.4), (0.9, 1.4)], [(0, 0.7), (0.7, 0.7)]],
    "G": [arc(0.55, 0.7, 0.5, 0.7, 40, 360), [(1.05, 0.7), (0.6, 0.7)]],
    "H": [[(0, 0), (0, 0.7), (0, 1.4)], [(1, 0), (1, 0.7), (1, 1.4)], [(0, 0.7), (1, 0.7)]],
    "I": [[(0.5, 0), (0.5, 1.4)]],
    "J": [[(0.8, 1.4), (0.8, 0.4)] + arc(0.45, 0.4, 0.35, 0.4, 0, -180)[1:]],
    "K": [[(0, 0), (0, 0.6), (0, 1.4)], [(1, 1.4), (0, 0.6)], [(0, 0.6), (1, 0)]],
    "L": [[(0, 1.4), (0, 0), (0.9, 0)]],
    "M": [[(0, 0), (0, 1.4), (0.5, 0.6), (1, 1.4), (1, 0)]],
    "N": [[(0, 0), (0, 1.4), (1, 0), (1, 1.4)]],
    "O": [OVAL + [OVAL[0]]],
    "P": [[(0, 0), (0, 0.7), (0, 1.4)], bowl(0.7, 1.4, 0.85)],
    "Q": [OVAL_Q, [QTAIL, (1.05, -0.1)]],
    "R": [[(0, 0), (0, 0.7), (0, 1.4)], bowl(0.7, 1.4, 0.85), [(0, 0.7), (0.9, 0)]],
    "S": [arc(0.5, 1.05, 0.45, 0.35, 20, 270) + arc(0.5, 0.35, 0.45, 0.35, 90, -160)[1:]],
    "T": [[(0, 1.4), (0.5, 1.4), (1, 1.4)], [(0.5, 1.4), (0.5, 0)]],
    "U": [[(0, 1.4), (0, 0.5)] + arc(0.5, 0.5, 0.5, 0.5, 180, 360)[1:-1] + [(1, 0.5), (1, 1.4)]],
    "V": [[(0, 1.4), (0.5, 0), (1, 1.4)]],
    "W": [[(0, 1.4), (0.25, 0), (0.5, 1.0), (0.75, 0), (1, 1.4)]],
    "X": [[(0, 0), (0.5, 0.7), (1, 1.4)], [(0, 1.4), (0.5, 0.7), (1, 0)]],
    "Y": [[(0.5, 0), (0.5, 0.7)], [(0, 1.4), (0.5, 0.7)], [(0.5, 0.7), (1, 1.4)]],
    "Z": [[(0, 1.4), (1, 1.4), (0, 0), (1, 0)]],
}


def cycle_rank(strokes):
    """E - V + C of the graph whose vertices are the points of the strokes and whose edges join neighbours."""
    key = lambda p: (round(p[0], 6), round(p[1], 6))  # noqa: E731
    verts = sorted({key(p) for s in strokes for p in s})
    idx = {v: i for i, v in enumerate(verts)}
    edges = {tuple(sorted((idx[key(s[i])], idx[key(s[i + 1])]))) for s in strokes for i in range(len(s) - 1)}
    parent = list(range(len(verts)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for a, b in edges:
        parent[find(a)] = find(b)
    comps = len({find(i) for i in range(len(verts))})
    return len(edges) - len(verts) + comps


RANK = {ch: cycle_rank(s) for ch, s in LETTERS.items()}
GROUPS = [[ch for ch in sorted(LETTERS) if RANK[ch] == k] for k in (0, 1, 2)]
assert len(LETTERS) == 26
assert [len(g) for g in GROUPS] == [19, 6, 1]
assert GROUPS[1] == list("ADOPQR") and GROUPS[2] == ["B"]
assert all(np.allclose(s[0], s[-1]) for s in LETTERS["O"])
assert np.allclose(QTAIL, (0.5 + 0.5 * np.cos(np.radians(330)), 0.7 + 0.7 * np.sin(np.radians(330))))

SCALE = 0.2                                               # a letter is 0.2 wide and 0.28 high
STEP = 0.32
ROW0 = [GROUPS[0][:10], GROUPS[0][10:]]
X0, X1, X2 = 0.15, 3.6, 4.85
TOPS = [1.45, 0.9]
SEPS = [3.4, 4.6]
assert X0 + 9 * STEP + 0.2 < SEPS[0] < X1 and X1 + 2 * STEP + 0.2 < SEPS[1] < X2
ALT = ("The 26 capital letters drawn as thin lines in three groups. On the left, in two rows, the 19 letters "
       "C, E, F, G, H, I, J, K, L, M, N, S, T, U, V, W, X, Y, Z, marked no hole. In the middle, the letters A, D, O, "
       "P, Q, R, marked one hole. On the right, the letter B, marked two holes.")


def draw(c, ch, x, y, color):
    for s in LETTERS[ch]:
        pts = [(x + SCALE * px, y + SCALE * py) for px, py in s]
        c.path(pts, color=color, width=1.1)


@figure("f11-eqvt-letters", size=(W, H), alt=ALT)
def letters(c):
    c.view(0, W, 0, H)
    for row, top in zip(ROW0, TOPS):
        for k, ch in enumerate(row):
            draw(c, ch, X0 + STEP * k, top - 0.28, "series1")
    for k, ch in enumerate(GROUPS[1]):
        draw(c, ch, X1 + STEP * (k % 3), TOPS[k // 3] - 0.28, "series2")
    draw(c, "B", X2, TOPS[0] - 0.28, "series3")
    c.text((X0 + 4.5 * STEP + 0.1, 0.3), "no hole", size="footnotesize")
    c.text((X1 + STEP + 0.1, 0.3), "one hole", size="footnotesize")
    c.text((X2 + 0.1, 0.3), "two holes", size="footnotesize")
    for x in SEPS:
        c.segment((x, 0.15), (x, 1.55), color="light", width=0.6)
