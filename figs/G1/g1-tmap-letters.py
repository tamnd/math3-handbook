"""G1, Chapter 2, fig:tmap-letters. Capital letters, drawn as thin strokes, sorted into homeomorphism classes.

Each letter is a graph: vertices at the ends and at the junctions of its strokes, and edges along the strokes. A point
in the inside of a stroke has a neighbourhood in the letter that is an open interval, so a homeomorphism can move it
anywhere along the stroke, and a vertex of degree 2 is no different from such a point. The program removes the
vertices of degree 2 (a cycle keeps one vertex and a loop), then compares the reduced multigraphs up to a renumbering
of the vertices. Letters with the same reduced graph are homeomorphic. That letters in different classes are not
homeomorphic is proved in Chapter 4, by counting the pieces that are left when one point is removed. The leg of R
starts on the bowl, and the arms of K meet the stem at one point; other fonts give other classes.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint


def ell(c, a, b, t0, t1, n=24):
    return [(c[0] + a * math.cos(math.radians(t0 + (t1 - t0) * k / n)),
             c[1] + b * math.sin(math.radians(t0 + (t1 - t0) * k / n))) for k in range(n + 1)]


def path(*pts):
    """A letter drawn as one path: vertices at the two ends and at the corners."""
    return {"V": list(pts), "E": [(i, i + 1, [pts[i], pts[i + 1]]) for i in range(len(pts) - 1)]}


def graph(vs, es):
    """vs: vertex points; es: (i, j, polyline from vs[i] to vs[j])."""
    for i, j, pl in es:
        assert math.dist(pl[0], vs[i]) < 1e-9 and math.dist(pl[-1], vs[j]) < 1e-9
    return {"V": vs, "E": es}


def S(*pts):
    return list(pts)


def _bowl(top, bot, cx):
    """From top across a half circle on the right to bot, both on x = 0 or on the bowl."""
    r = (top[1] - bot[1]) / 2
    return [top] + ell((cx, bot[1] + r), r, r, 90, -90)[0:] + [bot]


LET = {}
LET["A"] = graph([(0, 0), (0.15, 0.45), (0.4, 1.2), (0.65, 0.45), (0.8, 0)],
                 [(0, 1, S((0, 0), (0.15, 0.45))), (1, 2, S((0.15, 0.45), (0.4, 1.2))),
                  (2, 3, S((0.4, 1.2), (0.65, 0.45))), (3, 4, S((0.65, 0.45), (0.8, 0))),
                  (1, 3, S((0.15, 0.45), (0.65, 0.45)))])
LET["B"] = graph([(0, 0), (0, 0.6), (0, 1.2)],
                 [(0, 1, S((0, 0), (0, 0.6))), (1, 2, S((0, 0.6), (0, 1.2))),
                  (2, 1, _bowl((0, 1.2), (0, 0.6), 0.4)), (1, 0, _bowl((0, 0.6), (0, 0), 0.45))])
C_ARC = ell((0.45, 0.6), 0.45, 0.6, 45, 315)
LET["C"] = graph([C_ARC[0], C_ARC[-1]], [(0, 1, C_ARC)])
LET["D"] = graph([(0, 0), (0, 1.2)], [(0, 1, S((0, 0), (0, 1.2))), (1, 0, [(0, 1.2)] + ell((0.2, 0.6), 0.6, 0.6, 90, -90) + [(0, 0)])])
LET["E"] = graph([(0, 1.2), (0, 0.6), (0, 0), (0.75, 1.2), (0.6, 0.6), (0.75, 0)],
                 [(0, 1, S((0, 1.2), (0, 0.6))), (1, 2, S((0, 0.6), (0, 0))), (0, 3, S((0, 1.2), (0.75, 1.2))),
                  (1, 4, S((0, 0.6), (0.6, 0.6))), (2, 5, S((0, 0), (0.75, 0)))])
LET["F"] = graph([(0, 1.2), (0, 0.6), (0, 0), (0.75, 1.2), (0.6, 0.6)],
                 [(0, 1, S((0, 1.2), (0, 0.6))), (1, 2, S((0, 0.6), (0, 0))), (0, 3, S((0, 1.2), (0.75, 1.2))),
                  (1, 4, S((0, 0.6), (0.6, 0.6)))])
LET["H"] = graph([(0, 0), (0, 0.6), (0, 1.2), (0.8, 0), (0.8, 0.6), (0.8, 1.2)],
                 [(0, 1, S((0, 0), (0, 0.6))), (1, 2, S((0, 0.6), (0, 1.2))), (3, 4, S((0.8, 0), (0.8, 0.6))),
                  (4, 5, S((0.8, 0.6), (0.8, 1.2))), (1, 4, S((0, 0.6), (0.8, 0.6)))])
LET["I"] = path((0.4, 0), (0.4, 1.2))
LET["K"] = graph([(0, 0), (0, 0.5), (0, 1.2), (0.8, 1.2), (0.8, 0)],
                 [(0, 1, S((0, 0), (0, 0.5))), (1, 2, S((0, 0.5), (0, 1.2))), (1, 3, S((0, 0.5), (0.8, 1.2))),
                  (1, 4, S((0, 0.5), (0.8, 0)))])
LET["L"] = path((0, 1.2), (0, 0), (0.75, 0))
LET["M"] = path((0, 0), (0, 1.2), (0.4, 0.5), (0.8, 1.2), (0.8, 0))
LET["N"] = path((0, 0), (0, 1.2), (0.8, 0), (0.8, 1.2))
O_RING = ell((0.4, 0.6), 0.4, 0.6, 0, 360, 48)
LET["O"] = graph([O_RING[0]], [(0, 0, O_RING)])
LET["P"] = graph([(0, 0), (0, 0.55), (0, 1.2)],
                 [(0, 1, S((0, 0), (0, 0.55))), (1, 2, S((0, 0.55), (0, 1.2))), (2, 1, _bowl((0, 1.2), (0, 0.55), 0.4))])
R_ARC = [(0, 1.2)] + ell((0.4, 0.875), 0.325, 0.325, 90, -90)
LET["R"] = graph([(0, 0), (0, 0.55), (0, 1.2), (0.4, 0.55), (0.8, 0)],
                 [(0, 1, S((0, 0), (0, 0.55))), (1, 2, S((0, 0.55), (0, 1.2))), (2, 3, R_ARC),
                  (3, 1, S((0.4, 0.55), (0, 0.55))), (3, 4, S((0.4, 0.55), (0.8, 0)))])
S_LINE = ell((0.4, 0.9), 0.35, 0.3, 20, 270) + ell((0.4, 0.3), 0.35, 0.3, 90, -160)[1:]
LET["S"] = graph([S_LINE[0], S_LINE[-1]], [(0, 1, S_LINE)])
LET["T"] = graph([(0, 1.2), (0.4, 1.2), (0.8, 1.2), (0.4, 0)],
                 [(0, 1, S((0, 1.2), (0.4, 1.2))), (1, 2, S((0.4, 1.2), (0.8, 1.2))), (1, 3, S((0.4, 1.2), (0.4, 0)))])
LET["X"] = graph([(0.4, 0.6), (0, 0), (0.8, 0), (0, 1.2), (0.8, 1.2)],
                 [(0, k, S((0.4, 0.6), p)) for k, p in ((1, (0, 0)), (2, (0.8, 0)), (3, (0, 1.2)), (4, (0.8, 1.2)))])
LET["Y"] = graph([(0.4, 0.55), (0.4, 0), (0, 1.2), (0.8, 1.2)],
                 [(0, k, S((0.4, 0.55), p)) for k, p in ((1, (0.4, 0)), (2, (0, 1.2)), (3, (0.8, 1.2)))])
LET["Z"] = path((0, 1.2), (0.8, 1.2), (0, 0), (0.8, 0))


def degrees(n, es):
    d = [0] * n
    for i, j in es:
        d[i] += 1
        d[j] += 1
    return d


def reduce(n, es):
    """Remove the vertices of degree 2 that do not carry a loop; return the reduced multigraph."""
    es = [tuple(e) for e in es]
    alive = set(range(n))
    while True:
        d = degrees(n, es)
        for v in alive:
            ends = [e for e in es if v in e]
            if d[v] == 2 and len(ends) == 2:
                (a, b), (c, e) = ends
                x = b if a == v else a
                y = e if c == v else c
                es.remove(ends[0])
                es.remove(ends[1])
                es.append((x, y))
                alive.discard(v)
                break
        else:
            break
    keep = sorted(alive)
    idx = {v: k for k, v in enumerate(keep)}
    return len(keep), [(idx[a], idx[b]) for a, b in es]


def canon(n, es):
    best = None
    for p in itertools.permutations(range(n)):
        form = tuple(sorted(tuple(sorted((p[a], p[b]))) for a, b in es))
        best = form if best is None or form < best else best
    return n, best


KEY = {}
for ch, g in LET.items():
    n, es = reduce(len(g["V"]), [(i, j) for i, j, _ in g["E"]])
    KEY[ch] = canon(n, es)
CLASSES = {}
for ch in LET:
    CLASSES.setdefault(KEY[ch], []).append(ch)
GROUPS = sorted(("".join(v) for v in CLASSES.values()), key=lambda s: (-len(s), s))
assert set(GROUPS) == {"CILMNSZ", "DO", "EFTY", "AR", "KX", "B", "H", "P"}, GROUPS
ROWS = [["CILMNSZ", "DO", "P", "B"], ["EFTY", "AR", "H", "KX"]]
assert sorted(sum(ROWS, [])) == sorted(GROUPS)
STEP, GAP, PAD = 1.05, 0.75, 0.22
ALT = ("Twenty capital letters drawn as thin strokes, sorted into eight groups, each in a light box. First row: "
       "C I L M N S Z; then D O; then P; then B. Second row: E F T Y; then A R; then H; then K X. A dot marks each "
       "point where three or more strokes meet.")


def width(row):
    return sum(len(g) for g in row) * STEP + (len(row) - 1) * GAP


@figure("g1-tmap-letters", size=(FULL, 2.3), alt=ALT)
def letters(c):
    W = max(width(r) for r in ROWS)
    c.view(-PAD - 0.1, W + 0.1, -2.0 - PAD - 0.1, 1.2 + PAD + 0.1)
    for r, row in enumerate(ROWS):
        y0 = -2.0 * r
        x = (W - width(row)) / 2
        for grp in row:
            c.rounded_rect(x - PAD, y0 - PAD, x + len(grp) * STEP - STEP + 0.8 + PAD, y0 + 1.2 + PAD, 0.15,
                           color=None, fill=tint("accent", 0.88))
            for ch in grp:
                g = LET[ch]
                for _, _, pl in g["E"]:
                    c.path([(x + px, y0 + py) for px, py in pl], color="ink", width=1.3)
                d = degrees(len(g["V"]), [(i, j) for i, j, _ in g["E"]])
                for k, v in enumerate(g["V"]):
                    if d[k] >= 3:
                        c.point((x + v[0], y0 + v[1]), r=1.7, color="accent")
                x += STEP
            x += GAP
