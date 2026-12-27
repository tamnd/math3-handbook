"""C7, Chapter 12, fig:trsp-matching-half. A best tour as a circle, and two matchings on the four odd towns.

The program computes the distances and checks the walk of 34 km on A, F, G, H and the two matchings 23 and 11."""

from math import cos, pi, sin

from mhb.figlib import figure

ROAD = {"BE": 4, "BH": 4, "DE": 4, "DG": 4, "EH": 4, "AB": 5, "AH": 5, "BC": 5, "CD": 5, "CF": 5, "AC": 6, "FG": 6}
V = "ABCDEFGH"
D = {(u, v): 0 if u == v else ROAD.get("".join(sorted(u + v)), 99) for u in V for v in V}
for k in V:
    for u in V:
        for v in V:
            D[u, v] = min(D[u, v], D[u, k] + D[k, v])
TOUR = "ABCFGDEH"
assert sum(D[p] for p in zip(TOUR, TOUR[1:] + "A")) == 38
S = [v for v in TOUR if v in "AFGH"]
WALK = list(zip(S, S[1:] + S[:1]))
assert [D[p] for p in WALK] == [11, 6, 12, 5] and sum(D[p] for p in WALK) == 34
assert D["A", "F"] + D["G", "H"] == 23 and D["F", "G"] + D["H", "A"] == 11
AT = {v: (cos(pi * (0.625 + k / 4)), sin(pi * (0.625 + k / 4))) for k, v in enumerate(TOUR)}

ALT = ("A circle with the eight towns in the order A, B, C, F, G, D, E, H. The towns A, F, G, H are squares, the others "
       "are dots. Inside the circle, solid lines join A with F, 11 km, and G with H, 12 km. Dashed curves join F with "
       "G, 6 km, and H with A, 5 km.")


@figure("c7-trsp-matching-half", size=(3.4, 2.7), alt=ALT)
def matching_half(c):
    c.circle((0, 0), 1, color="muted", width=0.8)
    for k, (u, v) in enumerate(WALK):
        p, q = AT[u], AT[v]
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        if k % 2 == 0:
            c.segment(p, q, color="accent", width=1.8)
            c.label(m, str(D[u, v]), pos="center", size="footnotesize", halo=True)
        else:
            w = (0.55 * m[0], 0.55 * m[1])
            pts = [tuple((1 - t) ** 2 * p[i] + 2 * t * (1 - t) * w[i] + t * t * q[i] for i in (0, 1))
                   for t in (j / 24 for j in range(25))]
            c.curve(pts, color="second", width=1.8, dash="dashed")
            c.label(pts[12], str(D[u, v]), pos="center", size="footnotesize", halo=True)
    for v, (x, y) in AT.items():
        if v in S:
            h = 0.045
            c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="ink", width=0.4)
        else:
            c.point((x, y), r=2.2)
        c.label((1.17 * x, 1.17 * y), v, pos="center")
