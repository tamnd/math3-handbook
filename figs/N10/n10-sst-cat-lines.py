"""N10, Chapter 4, fig:sst-cat-lines. The unstable and the stable line of the cat map at 0, wrapped on the torus.

The cat matrix A with rows (2, 1) and (1, 1) has the eigenvalues lam = (3 + sqrt 5)/2 and 1/lam, with the eigenvectors
(1, s) of slope s = (sqrt 5 - 1)/2 and (1, -1/s). The program checks these, wraps the lines t (1, s) and t (1, -1/s)
into the unit square, cutting them where they cross an edge, and checks that A maps the unstable line into itself
modulo Z^2. For panel (b) it checks prop:sst-cat-dense-lines numerically: every point of a 20 by 20 grid of the square
lies within 0.03 of the unstable piece 0 <= t <= 30, while for 0 <= t <= 3 (panel (a)) some point is farther than
0.2 from it. The stable line is drawn for 0 <= t <= 1.2 in (a) and 0 <= t <= 6 in (b). Pieces of one point are kept
for the distances and skipped in the drawing.
"""

import math

from mhb.figlib import FULL, figure, style

S5 = math.sqrt(5)
LAM = (3 + S5) / 2
S = (S5 - 1) / 2
VU = (1, S)
VS = (1, -1 / S)
for v, m in ((VU, LAM), (VS, 1 / LAM)):
    w = (2 * v[0] + v[1], v[0] + v[1])
    assert abs(w[0] - m * v[0]) < 1e-12 and abs(w[1] - m * v[1]) < 1e-12


def wrap(v, t1, n):
    """The line t v, 0 <= t <= t1, in the unit square, as a list of pieces."""
    pieces, cur, last = [], [], None
    for k in range(n + 1):
        t = t1 * k / n
        p = (t * v[0], t * v[1])
        q = (p[0] - math.floor(p[0]), p[1] - math.floor(p[1]))
        if last is not None and (abs(q[0] - last[0]) > 0.5 or abs(q[1] - last[1]) > 0.5):
            pieces.append(cur)
            cur = []
        cur.append(q)
        last = q
    pieces.append(cur)
    return pieces


def gap(pieces):
    """The largest distance from a point of the 20 by 20 grid to the pieces, sampled."""
    pts = [q for p in pieces for q in p]
    worst = 0.0
    for i in range(20):
        for j in range(20):
            z = ((i + 0.5) / 20, (j + 0.5) / 20)
            worst = max(worst, min(math.hypot(z[0] - q[0], z[1] - q[1]) for q in pts))
    return worst


SHORT_U, SHORT_S = wrap(VU, 3, 1500), wrap(VS, 1.2, 600)
LONG_U, LONG_S = wrap(VU, 30, 6000), wrap(VS, 6, 1200)
assert gap(SHORT_U) > 0.2 and gap(LONG_U) < 0.03
# A maps a point t (1, s) of the unstable line to lam t (1, s): the line is invariant
for t in (0.3, 1.7, 2.9):
    p = (t, t * S)
    q = (2 * p[0] + p[1], p[0] + p[1])
    assert abs(q[0] - LAM * t) < 1e-12 and abs(q[1] - LAM * t * S) < 1e-12

ALT = ("Two unit squares, the torus. In each, the unstable line of the cat map through the corner, of slope about "
       "0.618, is drawn in the accent colour, and the stable line, of slope about -1.618, in grey dashes; each line "
       "leaves the square at one edge and comes back at the opposite edge. On the left the pieces are short and "
       "leave gaps; on the right the unstable line has run ten times as far and its parallel strands fill the "
       "square evenly.")


@figure("n10-sst-cat-lines", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def cat_lines(a, b):
    for c, us, ss in ((a, SHORT_U, SHORT_S), (b, LONG_U, LONG_S)):
        c.view(-0.02, 1.02, -0.02, 1.02)
        for p in [p for p in ss if len(p) > 1]:
            c.path(p[::4], color="muted", width=style.CONSTR, dash="dashed")
        for p in [p for p in us if len(p) > 1]:
            c.path([p[0], p[-1]], color="accent", width=style.VECTOR if c is a else style.CONSTR)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.VECTOR)
        c.point((0, 0), r=1.6)
    a.caption = r"$0 \le t \le 3$"
    b.caption = r"$0 \le t \le 30$"
