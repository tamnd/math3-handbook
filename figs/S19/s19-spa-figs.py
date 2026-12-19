"""S19, Chapter 2: the figures of the chapter on the special angles and their exact values.

fig:spa-opening: the two set squares of a drawing kit, with the angles 45, 45, 90 and 30, 60, 90.
fig:spa-special: (a) a square with the side 1 and its diagonal sqrt 2; (b) an equilateral triangle with the side 2 and its height sqrt 3.
fig:spa-quarter: a quarter circle with the radius 1 and the points at 30, 45 and 60 degrees; their heights are sqrt1/2, sqrt2/2, sqrt3/2.
fig:spa-fifteen: (a) the 30-60-90 triangle with its long leg extended by the hypotenuse, which makes the angle 15 degrees; (b) the same with the 45-45-90 triangle, which makes 22.5 degrees.
fig:spa-golden: (a) the isosceles triangle with the legs 1 and the apex 36 degrees, and the bisector BD; (b) a regular pentagon with two diagonals from one vertex.

Method: points from coordinates with math; each function asserts the lengths and angles its caption states.
"""
import math

from mhb.figlib import figure, FULL


def rad(deg):
    return math.radians(deg)


def close(x, y, eps=0.01):
    return abs(x - y) < eps


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def angle_at(v, a, b):
    ux, uy = a[0] - v[0], a[1] - v[1]
    wx, wy = b[0] - v[0], b[1] - v[1]
    return math.degrees(math.acos((ux * wx + uy * wy) / (math.hypot(ux, uy) * math.hypot(wx, wy))))


@figure("s19-spa-opening", size=(FULL, 2.2), alt="Two set squares from a drawing kit. The first is a right triangle with two angles of 45 degrees. The second is a right triangle with the angles 30 and 60 degrees.")
def opening(c):
    A, C, B = (0, 0), (3, 0), (3, 3)
    assert close(angle_at(A, C, B), 45)
    c.region([A, C, B], color="accent", edge="ink")
    c.right_angle(C, A, B)
    c.angle(A, C, B, label=r"45^\circ", r=20)
    c.angle(B, A, C, label=r"45^\circ", r=20)
    s3 = math.sqrt(3)
    P, R, Q = (4.5, 0), (4.5 + 3 * s3, 0), (4.5 + 3 * s3, 3)
    assert close(angle_at(P, R, Q), 30) and close(angle_at(Q, P, R), 60)
    c.region([P, R, Q], color="accent", edge="ink")
    c.right_angle(R, P, Q)
    c.angle(P, R, Q, label=r"30^\circ", r=26)
    c.angle(Q, P, R, label=r"60^\circ", r=16)


@figure("s19-spa-special", size=(FULL, 2.3), panels=2, alt="Two panels. In the first, a square with the side 1 is cut by a diagonal of length root 2 into two right triangles with the angles 45 degrees. In the second, an equilateral triangle with the side 2 is cut by its height of length root 3 into two right triangles with the angles 30 and 60 degrees; the base is cut into two halves of length 1.")
def special(p, q):
    A, B, C, D = (0, 0), (1, 0), (1, 1), (0, 1)
    assert close(dist(A, C), math.sqrt(2))
    p.polygon([A, B, C, D], color="muted")
    p.polygon([A, B, C])
    p.right_angle(B, A, C)
    p.angle(A, B, C, label=r"45^\circ", r=18)
    p.angle(C, A, B, label=r"45^\circ", r=18)
    p.label((0.5, 0), "1", pos="below")
    p.label((1, 0.5), "1", pos="right")
    p.label((0.5, 0.5), r"\sqrt2", pos="above left", color="accent")
    p.caption = "half of a square"
    s3 = math.sqrt(3)
    P, Q, R, M = (-1, 0), (1, 0), (0, s3), (0, 0)
    assert close(dist(P, R), 2) and close(dist(Q, R), 2) and close(angle_at(R, P, M), 30)
    q.polygon([P, Q, R], color="muted")
    q.polygon([M, Q, R])
    q.segment(M, R, color="accent", width=1.4)
    q.right_angle(M, Q, R)
    q.angle(Q, R, M, label=r"60^\circ", r=14)
    q.angle(R, M, Q, r=20)
    # the label goes down the wedge, where it is wide enough to clear the side MR
    q.label(R, r"30^\circ", pos=-73, gap=24)
    q.label((0.5, 0), "1", pos="below")
    q.label((-0.5, 0), "1", pos="below", color="muted")
    q.label((0.5, s3 / 2), "2", pos="above right")
    q.label((0, s3 / 2), r"\sqrt3", pos="left", color="accent")
    q.caption = "half of an equilateral triangle"


@figure("s19-spa-quarter", size=(3.4, 3.2), alt="A quarter circle with the radius 1 and the centre O. Three radii make the angles 30, 45 and 60 degrees with the horizontal axis. From the end of each radius a vertical segment drops to the axis. The heights of the segments are root 1 over 2, root 2 over 2 and root 3 over 2.")
def quarter(c):
    O = (0, 0)
    c.segment((0, 0), (1.15, 0), color="muted")
    c.segment((0, 0), (0, 1.15), color="muted")
    c.arc(O, 1, 0, 90, color="muted")
    labels = {30: r"\tfrac{\sqrt1}{2}", 45: r"\tfrac{\sqrt2}{2}", 60: r"\tfrac{\sqrt3}{2}"}
    for k, a in enumerate((30, 45, 60)):
        x, y = math.cos(rad(a)), math.sin(rad(a))
        assert close(y, math.sqrt(k + 1) / 2, 1e-9)
        c.segment(O, (x, y))
        c.segment((x, 0), (x, y), color="accent", width=1.4)
        c.point((x, y))
        c.label((x, y / 2), labels[a], pos="right", color="accent")
        c.label((x, y), rf"{a}^\circ", pos=a)
    c.point(O, "O", pos="below left")
    c.label((1, 0), "1", pos="below right")


@figure("s19-spa-fifteen", size=(FULL, 1.9), panels=2, alt="Two panels. In the first, a right triangle ABC has the right angle at C, the angle 30 degrees at A, the leg BC = 1 and the hypotenuse AB = 2. The leg CA is extended beyond A to D with AD = 2. The angle at D is 15 degrees. In the second, the same is done with a right triangle with two angles of 45 degrees and the legs 1; the hypotenuse is root 2, AD is root 2, and the angle at D is 22.5 degrees.")
def fifteen(p, q):
    for cv, base, hyp, ang, lab in ((p, math.sqrt(3), 2.0, 30, r"15^\circ"), (q, 1.0, math.sqrt(2), 45, r"22.5^\circ")):
        D, A = (0, 0), (hyp, 0)
        C, B = (hyp + base, 0), (hyp + base, 1)
        assert close(dist(A, B), hyp, 1e-9) and close(angle_at(A, C, B), ang, 1e-9)
        assert close(angle_at(D, C, B), ang / 2, 1e-9)
        cv.polygon([D, C, B])
        cv.segment(A, B)
        cv.right_angle(C, A, B)
        # the thin angles of the first panel get larger arcs, so their labels clear the sides
        cv.angle(A, C, B, label=rf"{ang}^\circ", r=24 if ang == 30 else 14)
        cv.angle(D, C, B, label=lab, r=52 if ang == 30 else 30, color="accent")
        cv.equal_marks(D, A)
        cv.equal_marks(A, B)
        cv.point(D, "D", pos="below left")
        cv.point(A, "A", pos="below")
        cv.point(C, "C", pos="below right")
        cv.point(B, "B", pos="above")
        cv.label((C[0], 0.5), "1", pos="right")
    p.label((0.6, 0), "2", pos="below")
    p.label((2 + math.sqrt(3) / 2, 0), r"\sqrt3", pos="below")
    p.caption = r"from $30^\circ$ to $15^\circ$"
    q.label((0.4, 0), r"\sqrt2", pos="below")
    q.label((math.sqrt(2) + 0.5, 0), "1", pos="below")
    q.caption = r"from $45^\circ$ to $22.5^\circ$"


@figure("s19-spa-golden", size=(FULL, 2.9), panels=2, alt="Two panels. In the first, the isosceles triangle ABC has AB = AC = 1 and the angle 36 degrees at the apex A; the base angles are 72 degrees. The bisector of the angle B meets AC at D. The lengths BC, BD and AD are all x, and DC is 1 - x. In the second, a regular pentagon ABCDE with the side 1 has the diagonals AC and AD. The angle CAD is 36 degrees.")
def golden(p, q):
    x = (math.sqrt(5) - 1) / 2
    A = (0, 0)
    B = (math.cos(rad(252)), math.sin(rad(252)))
    C = (math.cos(rad(288)), math.sin(rad(288)))
    D = ((1 - x) * A[0] + x * C[0], (1 - x) * A[1] + x * C[1])
    assert close(dist(B, C), x, 1e-9) and close(dist(B, D), x, 1e-9) and close(dist(A, D), x, 1e-9)
    assert close(angle_at(B, A, D), 36, 1e-9) and close(angle_at(B, D, C), 36, 1e-9)
    p.polygon([A, B, C])
    p.segment(B, D, color="accent", width=1.4)
    p.angle(A, B, C, label=r"36^\circ", r=22)
    p.angle(C, A, B, label=r"72^\circ", r=12)
    p.point(A, "A", pos="above")
    p.point(B, "B", pos="below left")
    p.point(C, "C", pos="below right")
    p.point(D, "D", pos="right")
    p.label(((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), "1", pos="left")
    p.label(((B[0] + C[0]) / 2, B[1]), "x", pos="below")
    p.label(((B[0] + D[0]) / 2, (B[1] + D[1]) / 2), "x", pos="above left", color="accent")
    p.label(((A[0] + D[0]) / 2, (A[1] + D[1]) / 2), "x", pos="right")
    p.label(((C[0] + D[0]) / 2, (C[1] + D[1]) / 2), "1-x", pos="right")
    p.caption = r"the apex angle $36^\circ$"
    s = 1.0
    R = s / (2 * math.sin(rad(36)))
    V = [(R * math.cos(rad(90 + 72 * k)), R * math.sin(rad(90 + 72 * k))) for k in range(5)]
    P1, P2, P3, P4, P5 = V
    assert close(dist(P1, P2), 1, 1e-9) and close(dist(P1, P3), 1 / x, 1e-9)
    assert close(angle_at(P1, P3, P4), 36, 1e-9)
    q.polygon(V)
    q.segment(P1, P3, color="accent", width=1.4)
    q.segment(P1, P4, color="accent", width=1.4)
    q.angle(P1, P3, P4, label=r"36^\circ", r=20)
    for name, pt, pos in zip("ABCDE", V, ("above", "left", "below left", "below right", "right")):
        q.point(pt, name, pos=pos)
    q.label(((P3[0] + P4[0]) / 2, P3[1]), "1", pos="below")
    q.caption = "a regular pentagon"
