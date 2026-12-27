"""S19, Chapter 4: the figures of the chapter on the law of sines and the law of cosines.

fig:law-opening: a lake between A and B; from C on the land we can measure CA, CB and the angle C, but not AB.
fig:law-obtuse: an obtuse angle theta at O with a point P = (x, y) on its second side, x < 0; the mirror point (-x, y) is on the side of the angle 180 - theta.
fig:law-area: the height from A in a triangle ABC; (a) C acute, the foot H lies on CB; (b) C obtuse, H lies on the extension of BC.
fig:law-circum: a triangle ABC in its circumcircle; the diameter BD; the angle D equals the angle A, and the angle BCD is right.
fig:law-cosines: C at the origin, B = (a, 0), A = (b cos C, b sin C); (a) C acute; (b) C obtuse.
fig:law-ssa: the angle A = 30, the side b = 10 and the side a = 6; the circle with the centre C and the radius a meets the other side of the angle at B1 and B2.

Method: points from coordinates with math; each function asserts the lengths and angles its caption states.
"""
import math

from mhb.figlib import figure, FULL


def rad(deg):
    return math.radians(deg)


def close(x, y, eps=0.01):
    return abs(x - y) < eps


def angle_at(v, a, b):
    ux, uy = a[0] - v[0], a[1] - v[1]
    wx, wy = b[0] - v[0], b[1] - v[1]
    return math.degrees(math.acos((ux * wx + uy * wy) / (math.hypot(ux, uy) * math.hypot(wx, wy))))


def polar(p, r, deg):
    return (p[0] + r * math.cos(rad(deg)), p[1] + r * math.sin(rad(deg)))


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


@figure("s19-law-opening", size=(3.6, 2.6), alt="A lake lies between the points A and B on its shore. A third point C is on the land, away from the lake. The sides CA and CB can be measured on the land, and so can the angle at C. The distance AB goes across the water and cannot be measured directly.")
def opening(c):
    C, A, B = (0, 0), (-2.2, 2.0), (2.6, 2.3)
    M = mid(A, B)
    half = dist(A, B) / 2
    t = math.atan2(B[1] - A[1], B[0] - A[0])
    lake = []
    for i in range(72):
        u = 2 * math.pi * i / 72
        # Pointed ends: the sides CA and CB stay on the land.
        x, y = half * math.cos(u), 0.65 * math.sin(u) * abs(math.sin(u))
        lake.append((M[0] + x * math.cos(t) - y * math.sin(t), M[1] + x * math.sin(t) + y * math.cos(t)))
    c.region(lake, color="accent", edge="muted")
    c.text((M[0], M[1] + 0.15), "lake", pos="center", color="muted")
    c.segment(C, A)
    c.segment(C, B)
    c.segment(A, B, color="accent", dash="dashed")
    c.angle(C, B, A, r=18)
    c.point(A, "A", pos="left")
    c.point(B, "B", pos="right")
    c.point(C, "C", pos="below")
    c.label(mid(C, A), "b", pos="below left")
    c.label(mid(C, B), "a", pos="below right")
    c.label((M[0], M[1] - 0.3), "?", pos="center", color="accent")


@figure("s19-law-obtuse", size=(3.6, 2.4), alt="Coordinate axes with the origin O. An obtuse angle theta is turned counterclockwise from the positive x-axis. The point P with the coordinates x and y lies on its second side, at the distance r from O, and x is negative. The mirror image of P in the y-axis is the point P prime with the coordinates minus x and y. It lies on the side of the acute angle 180 degrees minus theta.")
def obtuse(c):
    th, r = 130, 2.0
    O = (0, 0)
    P = polar(O, r, th)
    Q = (P[0], 0)
    P2 = (-P[0], P[1])
    assert P[0] < 0 and close(angle_at(O, (1, 0), P2), 180 - th, 1e-9)
    c.arrow((-2.4, 0), (2.4, 0), color="muted")
    c.arrow((0, -0.3), (0, 2.1), color="muted")
    c.label((2.4, 0), "x", pos="below", color="muted")
    c.label((0, 2.1), "y", pos="left", color="muted")
    c.segment(O, P, color="accent", width=1.4)
    c.segment(O, P2, color="muted", dash="dashed")
    c.segment(P, Q, dash="dashed")
    c.segment(P2, (P2[0], 0), color="muted", dash="dashed")
    c.angle(O, (1, 0), P, label=r"\theta", r=12)
    c.angle(O, (1, 0), P2, label=r"180^\circ - \theta", r=26)
    c.point(O, "O", pos="below right")
    c.point(P, "P(x, y)", pos="above left")
    c.point(P2, "P'(-x, y)", pos="above right")
    c.label(mid(O, P), "r", pos="above right")
    c.label(mid(P, Q), "y", pos="left")


def area_panel(cv, g):
    a, b = 3.2, 2.0
    C, B = (0, 0), (a, 0)
    A = polar(C, b, g)
    H = (A[0], 0)
    cv.polygon([A, B, C])
    if A[0] < 0:
        cv.segment(H, C, color="muted", dash="dashed")
        cv.angle(C, A, (-1, 0), r=22)
        cv.label((0.62 * H[0], 0), r"180^\circ - C", pos="below")
        cv.angle(C, B, A, label="C", r=10)
    else:
        cv.angle(C, B, A, label="C", r=16)
    cv.segment(A, H, color="accent", dash="dashed")
    cv.right_angle(H, (H[0] + (1 if A[0] < 0 else -1), 0), A, s=4.5)
    cv.point(A, "A", pos="above")
    cv.point(B, "B", pos="below right")
    cv.point(C, "C", pos="below")
    cv.point(H, "H", pos="left" if A[0] < 0 else "below")
    cv.label(mid(C, B), "a", pos="below")
    cv.label(mid(C, A), "b", pos="left" if A[0] < 0 else "above left")
    cv.label(mid(A, H), "h", pos="right", color="accent")
    assert close(dist(A, H), b * math.sin(rad(g)), 1e-9)


@figure("s19-law-area", size=(FULL, 2.2), panels=2, alt="Two panels, each with a triangle ABC, the side a = CB on a horizontal line and the side b = CA. The dashed height h goes from A down to the foot H on the line CB. In the first panel the angle C is acute, and H lies between C and B. In the second panel the angle C is obtuse, and H lies on the extension of BC beyond C. There the angle between CH and CA is 180 degrees minus C.")
def area(p, q):
    area_panel(p, 55)
    p.caption = "$C$ acute"
    area_panel(q, 125)
    q.caption = "$C$ obtuse"


@figure("s19-law-circum", size=(3.0, 2.9), alt="A triangle ABC inside its circumcircle with the centre O and the radius R. The diameter BD goes from B through O to D. The angle at D in the triangle BCD equals the angle at A, since both stand on the arc BC. The angle BCD is a right angle, since it stands on a diameter.")
def circum(c):
    R = 1.6
    O = (0, 0)
    A, B, C = polar(O, R, 105), polar(O, R, 215), polar(O, R, 335)
    D = polar(O, R, 35)
    assert close(angle_at(A, B, C), angle_at(D, B, C), 1e-9)
    assert close(angle_at(C, B, D), 90, 1e-9)
    c.circle(O, R, color="muted")
    c.polygon([A, B, C])
    c.segment(B, D, color="accent")
    c.segment(C, D, color="accent")
    c.right_angle(C, B, D)
    c.angle(A, B, C, label="A", r=16)
    c.angle(D, B, C, label="A", r=16)
    c.point(O, "O", pos="above")
    c.point(A, "A", pos="above")
    c.point(B, "B", pos="below left")
    c.point(C, "C", pos="below right")
    c.point(D, "D", pos="above right")
    c.label(mid(B, C), "a", pos="below")
    c.label(mid(O, B), "R", pos="above left")


def cos_panel(cv, g):
    a, b = 2.6, 1.8
    C, B = (0, 0), (a, 0)
    A = polar(C, b, g)
    left = min(A[0], 0) - 0.4
    cv.arrow((left, 0), (a + 0.6, 0), color="muted")
    cv.arrow((0, -0.25), (0, 2.0), color="muted")
    cv.polygon([A, B, C])
    cv.segment(A, (A[0], 0), color="muted", dash="dashed")
    cv.angle(C, B, A, label="C", r=12)
    cv.point(C, "C", pos="below left")
    cv.point(B, "B(a, 0)", pos="below")
    cv.point(A, r"A(b\cos C, b\sin C)", pos="above left" if A[0] < 0 else "above right")
    cv.label(mid(C, A), "b", pos="left" if A[0] < 0 else "above left")
    cv.label(mid(A, B), "c", pos="above right")
    assert close(dist(A, B) ** 2, a * a + b * b - 2 * a * b * math.cos(rad(g)), 1e-9)


@figure("s19-law-cosines", size=(FULL, 2.4), panels=2, alt="Two panels with coordinate axes. In each, the vertex C of a triangle is at the origin, the vertex B is at (a, 0) on the positive x-axis, and the vertex A is at (b cos C, b sin C). In the first panel the angle C is acute and A is to the right of the y-axis. In the second panel the angle C is obtuse and A is to the left of the y-axis, so its first coordinate b cos C is negative.")
def cosines(p, q):
    cos_panel(p, 60)
    p.caption = "$C$ acute"
    cos_panel(q, 120)
    q.caption = "$C$ obtuse"


@figure("s19-law-ssa", size=(FULL, 2.2), alt="The angle A of 30 degrees has its vertex at A. On one side, the point C is at the distance b = 10 from A. The dashed height from C to the other side has the length 5. A circle with the centre C and the radius a = 6 meets the other side at two points B1 and B2. So two triangles AB1C and AB2C have the given parts. The angle at B1 is obtuse and the angle at B2 is acute.")
def ssa(c):
    s = 0.36
    al, b, a = 30, 10, 6
    A = (0, 0)
    C = polar(A, b * s, al)
    h = b * math.sin(rad(al))
    x0 = b * math.cos(rad(al))
    k = math.sqrt(a * a - h * h)
    B1, B2 = ((x0 - k) * s, 0), ((x0 + k) * s, 0)
    assert close(h, 5, 1e-9) and close(dist(C, B1) / s, a, 1e-9) and close(dist(C, B2) / s, a, 1e-9)
    assert close(angle_at(B2, A, C), 56.44) and close(angle_at(B1, A, C), 123.56)
    c.segment((-0.3, 0), (B2[0] + 0.8, 0), color="muted")
    c.segment(A, C)
    c.arc(C, a * s, 200, 340, color="muted", dash="dashed")
    c.segment(C, B1, color="accent")
    c.segment(C, B2, color="accent")
    c.segment(C, (C[0], 0), color="muted", dash="dashed")
    c.angle(A, (1, 0), C, label=r"30^\circ", r=26)
    c.point(A, "A", pos="below left")
    c.point(C, "C", pos="above")
    c.point(B1, "B_1", pos="below")
    c.point(B2, "B_2", pos="below")
    c.label(mid(A, C), "10", pos="above left")
    c.label(mid(C, B1), "6", pos="left", color="accent")
    c.label(mid(C, B2), "6", pos="right", color="accent")
    c.label((C[0], h * s / 2), "5", pos="right", color="muted")
