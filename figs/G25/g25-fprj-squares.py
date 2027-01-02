"""G25, Chapter 4, fig:fprj-squares. The squaring map of the plane P^2(F_4).

The field F_4 is {0, 1, w, w^2} with w^2 = w + 1, written as the numbers 0, 1, 2, 3 with addition by XOR. The program
computes the 21 points in normal form, applies the map [x : y : z] -> [x^2 : y^2 : z^2], and checks that it is a
bijection that maps lines onto lines, with the seven fixed points of F_2 coordinates and seven pairs of exchanged points.
"""

from itertools import product

from mhb.figlib import FULL, figure


def mul(a, b):
    if a == 0 or b == 0:
        return 0
    return [1, 2, 3][((a - 1) + (b - 1)) % 3]  # 1 = w^0, 2 = w, 3 = w^2


INV = {1: 1, 2: 3, 3: 2}


def norm(v):
    """Scale z to 1, or else x to 1: the forms [x : y : 1], [1 : m : 0] and [0 : 1 : 0]."""
    k = v[2] or v[0] or v[1]
    return tuple(mul(c, INV[k]) for c in v)


POINTS = sorted({norm(v) for v in product(range(4), repeat=3) if any(v)})
assert len(POINTS) == 21 and all(p[2] == 1 or p[:3:2] == (1, 0) or p == (0, 1, 0) for p in POINTS)


def sq(v):
    return norm(tuple(mul(c, c) for c in v))


def dot(u, v):
    s = 0
    for a, b in zip(u, v):
        s ^= mul(a, b)
    return s


LINES = [frozenset(p for p in POINTS if dot(h, p) == 0) for h in POINTS]
assert {frozenset(map(sq, l)) for l in LINES} == set(LINES)
FIXED = [p for p in POINTS if sq(p) == p]
assert sorted(FIXED) == sorted(p for p in POINTS if set(p) <= {0, 1}) and len(FIXED) == 7
PAIRS = {frozenset((p, sq(p))) for p in POINTS if sq(p) != p}
assert len(PAIRS) == 7 and all(sq(sq(p)) == p for p in POINTS)

NAME = ["0", "1", r"\omega", r"\omega^2"]


def place(p):
    """The square for [x : y : 1], the column at x = 4.6 for the line z = 0."""
    if p[2] == 1:
        return (float(p[0]), float(p[1]))
    if p[0] == 1:
        return (4.6, float(p[1]))
    return (4.6, 4.0)


ALT = ("A square of 16 dots in four rows and four columns, labelled 0, 1, omega and omega squared, and a column of five "
       "dots at the right for the line z = 0. Seven dots are coloured: the four dots with coordinates 0 and 1 in the "
       "square and three dots of the column. Seven arcs join the other dots in pairs.")


@figure("g25-fprj-squares", size=(FULL * 0.85, 3.1), alt=ALT)
def plot(a):
    for i in range(4):
        a.label((float(i), -0.55), NAME[i], pos="center")
        a.label((-0.6, float(i)), NAME[i], pos="center")
    a.label((1.5, -1.1), "x", pos="center", color="muted")
    a.label((-1.15, 1.5), "y", pos="center", color="muted")
    a.segment((3.95, -0.3), (3.95, 4.3), color="light", width=0.6, dash="dashed")
    for pair in sorted(PAIRS, key=sorted):
        p, q = (place(v) for v in sorted(pair))
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = q[0] - p[0], q[1] - p[1]
        bend = 0.22 if p[0] != 4.6 else -0.3
        cx, cy = mx - bend * dy, my + bend * dx
        pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * cx + t * t * q[0],
                (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * cy + t * t * q[1]) for t in (k / 24 for k in range(25))]
        a.curve(pts, color="ink", width=0.8)
    for p in POINTS:
        fixed = p in FIXED
        a.point(place(p), color="accent" if fixed else "ink", r=2.6 if fixed else 2.0)
    for m in range(4):
        a.label((4.6, float(m)), f"[1 : {NAME[m]} : 0]", pos="right", size="small")
    a.label((4.6, 4.0), "[0 : 1 : 0]", pos="right", size="small")
