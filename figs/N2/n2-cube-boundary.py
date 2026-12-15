"""N2, Chapter 16, fig:df-cube-boundary.

The unit square I^2 in the (t_1, t_2)-plane, shaded, with its four faces drawn as arrows. Each face (i, alpha) fixes
t_i at alpha and runs in the direction of the other coordinate. Each arrow is drawn in the direction that the sign
(-1)^(i + alpha) gives it, and carries the face and the sign as a label: the bottom (2, 0) and the right side (1, 1)
run forward with the sign +, the top (2, 1) and the left side (1, 0) run backward with the sign -.

The method: plain drawing in the plane. The program builds each face as a map of one variable, applies the sign,
and checks that the four signed faces join head to tail into one loop around the square with the signed area +1
(the shoelace sum of the loop), which is the counterclockwise direction.
"""

from mhb.figlib import figure


def face(i, alpha):
    """Start and end of the face (i, alpha) of I^2 before the sign."""
    if i == 1:
        return (alpha, 0.0), (alpha, 1.0)
    return (0.0, alpha), (1.0, alpha)


FACES = []
for i in (1, 2):
    for alpha in (0, 1):
        p, q = face(i, alpha)
        s = (-1) ** (i + alpha)
        FACES.append((i, alpha, s, (p, q) if s > 0 else (q, p)))
LOOP = {f[3][0]: f[3][1] for f in FACES}
assert len(LOOP) == 4
p, pts = (0.0, 0.0), []
for _ in range(4):
    pts.append(p)
    p = LOOP[p]
assert p == (0.0, 0.0)
AREA = 0.5 * sum(pts[k][0] * pts[(k + 1) % 4][1] - pts[(k + 1) % 4][0] * pts[k][1] for k in range(4))
assert AREA == 1.0
POS = {(1, 0): "left", (1, 1): "right", (2, 0): "below", (2, 1): "above"}
ALT = ("A shaded unit square in the t1, t2 plane with an arrow on each side. The bottom side, face (2, 0) with the "
       "sign plus, and the right side, face (1, 1) with the sign plus, point forward. The top side, face (2, 1) with "
       "the sign minus, and the left side, face (1, 0) with the sign minus, point backward. Together the arrows run "
       "around the square counterclockwise.")


@figure("n2-cube-boundary", size=(3.0, 2.4), alt=ALT)
def cube_boundary(c):
    c.axes(-0.2, 1.45, -0.2, 1.4, xlabel="t_1", ylabel="t_2", xticks=(), yticks=())
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent")
    for i, alpha, s, (p, q) in FACES:
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.arrow(p, q, color="accent", width=1.1)
        sign = "+" if s > 0 else "-"
        c.label(m, rf"({i}, {alpha}), \ {sign}", pos=POS[(i, alpha)], size="small")
