"""N10, Chapter 9, fig:hors-cat. The cat map f_A of the torus, A = (2 1; 1 1), is an Anosov diffeomorphism
(prop:hors-cat-anosov). (a) The unstable direction e_u = (1, s) and the stable direction e_s = (1, -1/s),
s = 0.618, at the points of a 4 x 4 grid of the torus: the same two lines at every point. (b) The cone of the vectors
with v_1 v_2 >= 0 (the first and third quadrants), its image under A, between the slopes 1/2 and 1, and its image
under A^2, between the slopes 3/5 and 2/3, closing in on the line of e_u.

The program checks that A e_u = lambda e_u and A e_s = e_s / lambda with lambda = 2.618, that e_u and e_s are
orthogonal, that A^n maps the quadrant cone into itself, and that the slopes of the edges of A^n C are ratios of
Fibonacci numbers, on the two sides of s.
"""

import math

from mhb.figlib import FULL, figure, style

S = (math.sqrt(5) - 1) / 2
LAM = (3 + math.sqrt(5)) / 2
EU, ES = (1, S), (1, -1 / S)


def A(v):
    return (2 * v[0] + v[1], v[0] + v[1])


assert abs(A(EU)[0] - LAM) < 1e-12 and abs(A(EU)[1] - LAM * S) < 1e-12
assert abs(A(ES)[0] - 1 / LAM) < 1e-12 and abs(A(ES)[1] + 1 / (LAM * S)) < 1e-12
assert abs(EU[0] * ES[0] + EU[1] * ES[1]) < 1e-12
EDGES = [[(1, 0), (0, 1)]]
for _ in range(2):
    EDGES.append([A(v) for v in EDGES[-1]])
assert EDGES[1] == [(2, 1), (1, 1)] and EDGES[2] == [(5, 3), (3, 2)]
for e1, e2 in EDGES[1:]:
    assert min(e1[1] / e1[0], e2[1] / e2[0]) < S < max(e1[1] / e1[0], e2[1] / e2[0])


def seg(p, v, h):
    n = math.hypot(*v)
    return [(p[0] - h * v[0] / n, p[1] - h * v[1] / n), (p[0] + h * v[0] / n, p[1] + h * v[1] / n)]


def wedge(e1, e2, r):
    a1, a2 = math.atan2(e1[1], e1[0]), math.atan2(e2[1], e2[0])
    out = []
    for off in (0, math.pi):
        out.append([(0, 0)] + [(r * math.cos(off + a1 + (a2 - a1) * t / 30), r * math.sin(off + a1 + (a2 - a1) * t / 30))
                               for t in range(31)])
    return out


ALT = ("Two panels. Left: a unit square with a 4 by 4 grid of small crosses; each cross has a short accent segment "
       "rising gently to the right and a grey segment falling steeply, the same at every point. Right: the first "
       "and third quadrants lightly shaded, a narrower darker double wedge inside them between the slopes one half "
       "and one, a still narrower one inside that, and a line of slope 0.618 through the middle.")


@figure("n10-hors-cat", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def cat(a, b):
    a.view(-0.08, 1.08, -0.08, 1.08)
    a.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.VECTOR, closed=True)
    for i in range(4):
        for j in range(4):
            p = ((i + 0.5) / 4, (j + 0.5) / 4)
            a.path(seg(p, EU, 0.075), color="accent", width=style.VECTOR)
            a.path(seg(p, ES, 0.06), color="muted", width=style.VECTOR)
    eu, es = seg((0.125, 0.875), EU, 0.075)[1], seg((0.125, 0.875), ES, 0.06)[1]
    a.label(eu, "e_u", pos="right", size="scriptsize")
    a.label(es, "e_s", pos="right", size="scriptsize")
    b.view(-1.15, 1.15, -1.1, 1.1)
    for k, (e1, e2) in enumerate(EDGES):
        for piece in wedge(e1, e2, 1.0):
            b.region(piece, k=(0.88, 0.65, 0.4)[k], edge="accent" if k else None, width=style.CONSTR)
    b.path([(-1.1, -1.1 * S), (1.1, 1.1 * S)], color="ink", width=style.CTRL, dash="dashed")
    b.path([(-1.05, 0), (1.05, 0)], color="muted", width=style.CONSTR)
    b.path([(0, -1.05), (0, 1.05)], color="muted", width=style.CONSTR)
    b.label((0.3, 0.85), "C", pos="center", size="footnotesize")
    b.label((1.1, 1.1 * S), "e_u", pos="right", size="footnotesize")
    a.caption = "$e_u$ and $e_s$ on the torus"
    b.caption = "$C \\supset AC \\supset A^2 C$"
