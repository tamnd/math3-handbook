"""G13, Chapter 3, fig:schm-p2. The points of the projective plane over F_2, and the rings of the pieces.

The program lists the points of P^2(F_2) and checks that each pair of points lies on one line with one more point. A ring is
stored as the set of the exponents that it allows, and the program checks the inclusions of the right picture.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure, tint

POINTS = [v for v in product((0, 1), repeat=3) if any(v)]
assert len(POINTS) == 7 and sum(v[0] for v in POINTS) == 4
LINES = {frozenset((p, q, tuple((a + b) % 2 for a, b in zip(p, q)))) for p, q in combinations(POINTS, 2)}
assert len(LINES) == 7

BOX = [e for e in product(range(-3, 4), repeat=3) if sum(e) == 0]


def ring(*inverted):
    """The monomials of degree 0 in which only the variables of the set `inverted` have negative exponents."""
    return {e for e in BOX if all(e[l] >= 0 for l in range(3) if l not in inverted)}


for i, j in combinations(range(3), 2):
    assert ring(i) < ring(i, j) and ring(j) < ring(i, j) and ring(i) & ring(j) == {(0, 0, 0)}
    assert ring(i, j) < ring(0, 1, 2)

PLACE = {(1, 0, 0): (0, 0), (1, 1, 0): (1.7, 0), (1, 0, 1): (0, 1.7), (1, 1, 1): (1.7, 1.7),
         (0, 1, 0): (4.0, 0), (0, 0, 1): (0, 4.0), (0, 1, 1): (3.2, 3.2)}

ALT = ("Left, seven dots. The four points of the piece U_0 form a square on a shaded ground. The points (0 : 1 : 0), (0 : 0 : 1) and "
       "(0 : 1 : 1) are hollow dots to the right of the square, above it, and on its diagonal, joined by a dashed curve. Right, a "
       "triangle of rings. A_0, A_1 and A_2 are at the corners, A_01, A_02 and A_12 are between them, and A_012 is in the "
       "middle. An arrow goes from each ring to each larger ring next to it.")


@figure("g13-schm-p2", size=(FULL, 2.6), panels=2, alt=ALT)
def plane(a, b):
    a.polygon([(-2.05, -0.8), (3.4, -0.8), (3.4, 2.4), (-2.05, 2.4)], color=None, fill=tint("accent", 0.85), layer=0)
    a.label((-1.4, 0.7), "U_0", pos="center", color="accent")
    for p, q in (((1, 0, 0), (0, 1, 0)), ((1, 0, 0), (0, 0, 1)), ((1, 0, 0), (0, 1, 1))):
        a.segment(PLACE[p], PLACE[q], color=tint("ink", 0.6), width=0.6)
    P = [PLACE[0, 0, 1], PLACE[0, 1, 1], PLACE[0, 1, 0]]
    m = [2 * P[1][i] - (P[0][i] + P[2][i]) / 2 for i in range(2)]        # the parabola through the three points
    a.curve([tuple((1 - s) ** 2 * P[0][i] + 2 * s * (1 - s) * m[i] + s * s * P[2][i] for i in range(2))
             for s in (n / 40 for n in range(41))], color="muted", width=0.7, dash="dashed")
    for v, p in PLACE.items():
        a.point(p, color="ink" if v[0] else "accent", hollow=not v[0], r=2.2 if v[0] else 2.8)
        pos = {(0, 0, 1): "above", (1, 0, 1): "left"}.get(v, "below" if v[0] else "right")
        a.label((p[0] + 0.65 * (v == (1, 1, 1)), p[1]), "({} : {} : {})".format(*v), pos=pos, size="scriptsize", gap=5)
    R = {"0": (0, 3.6), "1": (-2.8, -0.6), "2": (2.8, -0.6), "012": (0, 0.8)}
    for s, t in ("01", "02", "12"):
        R[s + t] = tuple((R[s][i] + R[t][i]) / 2 for i in range(2))
    for s, p in R.items():
        b.label(p, f"A_{{{s}}}", pos="center", color="accent" if s == "012" else "ink")
        for t, q in R.items():
            if len(t) == len(s) + 1 and set(s) < set(t):
                d = tuple(q[i] - p[i] for i in range(2))
                n = (d[0] ** 2 + d[1] ** 2) ** 0.5
                g, h = 0.45 / n, 1 - 0.5 / n
                b.arrow((p[0] + g * d[0], p[1] + g * d[1]), (p[0] + h * d[0], p[1] + h * d[1]), color="ink", width=0.7)
