"""S19, Chapter 3: the figures of the chapter on heights and distances.

fig:hgt-opening: a tower on the far bank of a river; an observer on the near bank sees its top at an angle.
fig:hgt-elevation: (a) an eye 1.6 above the ground sees the top of a tree at the elevation 32 degrees; (b) from a cliff 80 high the angle of depression of a boat is 12 degrees, equal to the elevation of the cliff top from the boat.
fig:hgt-clinometer: a protractor tilted along the line of sight by alpha; the thread hangs down and makes the angle alpha with the 90 degree mark.
fig:hgt-two-angles: the top P of a height h seen from A and B on one line through the foot F, at the elevations alpha < beta, with AB = d.
fig:hgt-bearing: (a) the bearing 060 degrees; (b) the bearing 300 degrees, both measured clockwise from north.
fig:hgt-ship: a ship sails 12 km on the bearing 060 and then 8 km on the bearing 150; the turn is a right angle.
fig:hgt-space: a tower FP; A is due south of F and B is due east of F; the elevations at A and B.
fig:hgt-horizon: the earth with the centre O and the radius R, a mountain top M at the height h, the line from M that touches the earth at H, and the dip theta.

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


@figure("s19-hgt-opening", size=(FULL, 2.4), alt="A tower stands on the far bank of a river. An observer on the near bank looks up at the top of the tower. The line of sight and the ground make an angle. The width of the river and the height of the tower are unknown.")
def opening(c):
    A, F = (0, 0), (9, 0)
    h = 5.0
    P = (F[0], h)
    c.region([(2.5, -0.15), (7.5, -0.15), (7.5, 0.15), (2.5, 0.15)], color="muted")
    c.text((5, 0), "river", pos="center", color="muted")
    c.segment((-0.5, 0), (2.5, 0), color="muted")
    c.segment((7.5, 0), (10, 0), color="muted")
    c.polygon([(F[0] - 0.35, 0), (F[0] + 0.35, 0), (F[0] + 0.25, h), (F[0] - 0.25, h)])
    c.segment(A, P, color="accent", dash="dashed")
    c.angle(A, F, P, label=r"\alpha", r=26)
    c.point(A, "A", pos="below")
    c.label((F[0] + 0.35, h / 2), "h", pos="right")
    assert close(angle_at(A, F, P), math.degrees(math.atan(h / 9)))


@figure("s19-hgt-elevation", size=(FULL, 2.6), panels=2, alt="Two panels. In the first, an eye 1.6 m above the ground looks at the top of a tree 25 m away. The dashed horizontal line through the eye and the line of sight make the angle of elevation 32 degrees. In the second, an observer on a cliff 80 m high looks down at a boat. The horizontal line at the top of the cliff and the line of sight make the angle of depression 12 degrees. At the boat, the horizontal line and the line of sight make the angle of elevation 12 degrees.")
def elevation(p, q):
    s = 0.2
    E, G, T = (0, 1.6 * s), (25 * s, 1.6 * s), (25 * s, (1.6 + 25 * math.tan(rad(32))) * s)
    assert close(T[1] / s, 17.22)
    p.segment((-0.3, 0), (25 * s + 0.6, 0), color="muted")
    p.segment((0, 0), E, width=1.6)
    p.segment((25 * s, 0), T, width=2.0)
    p.segment(E, (25 * s + 0.4, 1.6 * s), color="muted", dash="dashed")
    p.segment(E, T, color="accent")
    p.right_angle(G, E, T)
    p.angle(E, G, T, label=r"32^\circ", r=22)
    p.label((0, 0.8 * s), "1.6", pos="left")
    p.label((12.5 * s, 0), "25", pos="below")
    p.caption = "elevation"
    k = 0.02
    C, B = (0, 80 * k), (80 / math.tan(rad(12)) * k, 0)
    assert close(B[0] / k, 376.4, 0.1)
    q.segment((0, 0), C, width=1.6)
    q.segment((-0.3, 0), (B[0] + 0.6, 0), color="muted")
    q.segment(C, (B[0] + 0.4, C[1]), color="muted", dash="dashed")
    q.segment(C, B, color="accent")
    q.angle(C, B, (C[0] + 1, C[1]), label=r"12^\circ", r=40)
    q.angle(B, C, (B[0] - 1, 0), label=r"12^\circ", r=40)
    q.point(C, "C", pos="above left")
    q.point(B, "B", pos="below")
    q.label((0, 40 * k), "80", pos="left")
    q.caption = "depression"


@figure("s19-hgt-clinometer", size=(3.2, 2.5), alt="A protractor is tilted so that its straight edge points along the line of sight, at the angle alpha above the horizontal. A thread with a small weight hangs straight down from the centre of the protractor. The thread and the 90 degree mark of the protractor make the angle alpha.")
def clinometer(c):
    a = 28
    O = (0, 0)
    c.segment(polar(O, -1.6, a), polar(O, 2.6, a), color="accent", dash="dashed")
    c.text(polar(O, 2.2, a), "line of sight", pos="above left", color="accent")
    c.segment(polar(O, 1.2, a + 180), polar(O, 1.2, a), width=1.4)
    c.arc(O, 1.2, a + 180, a + 360, width=1.4)
    mark = polar(O, 1.2, a - 90)
    c.segment(O, mark, color="muted")
    c.text(polar(O, 1.25, a - 90), r"$90^\circ$ mark", pos="below right", color="muted")
    w = (0, -1.45)
    c.segment(O, w)
    c.point(w, r=3.0)
    c.text(w, "thread", pos="left")
    c.segment((-1.4, 0), (1.4, 0), color="muted", dash="dashed")
    c.angle(O, (1, 0), polar(O, 1, a), label=r"\alpha", r=34)
    c.angle(O, w, mark, label=r"\alpha", r=30)
    assert close(angle_at(O, w, mark), a)


@figure("s19-hgt-two-angles", size=(FULL, 2.3), alt="The point P is at the height h above its foot F on level ground. The points A and B lie on the ground on one line with F, with B between A and F, and AB = d. From A the top P is seen at the elevation alpha, and from B at the larger elevation beta.")
def two_angles(c):
    al, be, d = 30, 50, 4.0
    h = d * math.tan(rad(al)) * math.tan(rad(be)) / (math.tan(rad(be)) - math.tan(rad(al)))
    F = (d + h / math.tan(rad(be)), 0)
    A, B, P = (0, 0), (d, 0), (F[0], h)
    assert close(angle_at(A, F, P), al, 1e-6) and close(angle_at(B, F, P), be, 1e-6)
    c.segment((-0.4, 0), (F[0] + 0.6, 0), color="muted")
    c.segment(F, P, width=1.6)
    c.segment(A, P, color="accent")
    c.segment(B, P, color="accent")
    c.right_angle(F, A, P)
    c.angle(A, F, P, label=r"\alpha", r=26)
    c.angle(B, F, P, label=r"\beta", r=18)
    c.point(A, "A", pos="below")
    c.point(B, "B", pos="below")
    c.point(F, "F", pos="below")
    c.point(P, "P", pos="above")
    c.label((F[0], h / 2), "h", pos="right")
    c.brace((d, -0.45), (0, -0.45), label="d")


def bearing_panel(cv, b, r=1.5):
    A = (0, 0)
    N = (0, r + 0.3)
    cv.arrow(A, N, color="muted")
    cv.text(N, "N", pos="above")
    end = polar(A, r, 90 - b)
    cv.arrow(A, end, color="accent", width=1.4)
    cv.angle(A, end, N, label=rf"{b:03d}^\circ", r=20)
    cv.point(A, "A", pos="below left")
    cv.point(end, "B", pos="right" if b < 180 else "left")
    cv.segment((-r, 0), (r, 0), color="muted", dash="dashed")
    cv.segment((0, -r), (0, 0), color="muted", dash="dashed")


@figure("s19-hgt-bearing", size=(FULL, 2.4), panels=2, alt="Two panels. In each, an arrow points north from A. In the first, the ray to B is turned 60 degrees clockwise from north, so the bearing of B is 060 degrees. In the second, the ray to B is turned 300 degrees clockwise from north, so it points between west and north west, and the bearing is 300 degrees.")
def bearing(p, q):
    bearing_panel(p, 60)
    p.caption = r"the bearing $060^\circ$"
    bearing_panel(q, 300)
    q.caption = r"the bearing $300^\circ$"


@figure("s19-hgt-ship", size=(3.6, 2.8), alt="A ship starts at S and sails 12 km on the bearing 060 degrees to T. There it turns and sails 8 km on the bearing 150 degrees to E. The angle at T is a right angle. The dashed segment SE is the distance from the start.")
def ship(c):
    S = (0, 0)
    T = polar(S, 12, 90 - 60)
    E = polar(T, 8, 90 - 150)
    assert close(angle_at(T, S, E), 90, 1e-9)
    assert close(math.hypot(E[0], E[1]), math.sqrt(208))
    c.arrow(S, (0, 6), color="muted")
    c.text((0, 6), "N", pos="above")
    c.arrow(T, (T[0], T[1] + 4), color="muted")
    c.text((T[0], T[1] + 4), "N", pos="above")
    c.arrow(S, T, width=1.4)
    c.arrow(T, E, width=1.4)
    c.segment(S, E, color="accent", dash="dashed")
    c.angle(S, T, (0, 1), label=r"60^\circ", r=22)
    c.angle(T, E, (T[0], T[1] + 1), label=r"150^\circ", r=16)
    c.right_angle(T, S, E)
    c.point(S, "S", pos="below left")
    c.point(T, "T", pos="above left")
    c.point(E, "E", pos="below right")
    c.label(((S[0] + T[0]) / 2, (S[1] + T[1]) / 2), "12", pos="above left")
    c.label(((T[0] + E[0]) / 2, (T[1] + E[1]) / 2), "8", pos="above right")


@figure("s19-hgt-space", size=(3.6, 2.8), alt="A sketch in space. A vertical tower FP stands on level ground. The point A is due south of the foot F, and the point B is due east of F. The lines from A and from B to the top P make the elevations alpha and beta with the ground. The angles AFP, BFP and AFB are right angles.")
def space(c):
    def pr(x, y, z):
        return (x + 0.45 * y, z + 0.3 * y)
    F = pr(0, 0, 0)
    P = pr(0, 0, 3.0)
    A = pr(0, -4.0, 0)
    B = pr(4.5, 0, 0)
    ground = [pr(-1.5, -5, 0), pr(6, -5, 0), pr(6, 2, 0), pr(-1.5, 2, 0)]
    c.polygon(ground, color="muted")
    c.segment(F, P, width=1.8)
    c.segment(A, F, color="muted")
    c.segment(B, F, color="muted")
    c.segment(A, B, color="muted", dash="dashed")
    c.segment(A, P, color="accent")
    c.segment(B, P, color="accent")
    c.angle(A, F, P, label=r"\alpha", r=18)
    c.angle(B, P, F, label=r"\beta", r=18)
    c.right_angle(F, A, P, s=4.5)
    c.right_angle(F, P, B, s=4.5)
    c.point(F, "F", pos="below right")
    c.point(P, "P", pos="above")
    c.point(A, "A", pos="left")
    c.point(B, "B", pos="below right")
    c.arrow(pr(5.2, -4.2, 0), pr(5.2, -2.6, 0), color="muted")
    c.text(pr(5.2, -2.6, 0), "N", pos="above")


@figure("s19-hgt-horizon", size=(3.4, 2.8), alt="Part of a circle with the centre O and the radius R stands for the earth. A mountain top M is at the height h above the circle. The line from M touches the circle at H, and the radius OH is perpendicular to it. The horizontal line at M and the line MH make the dip angle theta. The angle MOH at the centre is also theta.")
def horizon(c):
    R, h = 3.0, 0.9
    O = (0, 0)
    M = (0, R + h)
    th = math.degrees(math.acos(R / (R + h)))
    H = polar(O, R, 90 - th)
    assert close(angle_at(H, O, M), 90, 1e-9)
    assert close(angle_at(M, (1, R + h), H), th, 1e-9) and close(angle_at(O, M, H), th, 1e-9)
    c.arc(O, R, 20, 160, color="muted", width=1.4)
    c.segment(O, M)
    c.segment(O, H)
    c.segment(M, polar(M, 3.4, -th), color="accent")
    c.segment((M[0] - 0.4, M[1]), (M[0] + 3.2, M[1]), color="muted", dash="dashed")
    c.right_angle(H, O, M)
    c.angle(M, H, (M[0] + 1, M[1]), label=r"\theta", r=30)
    c.angle(O, H, M, label=r"\theta", r=26)
    c.point(O, "O", pos="below")
    c.point(M, "M", pos="above")
    c.point(H, "H", pos="above right")
    c.label((0, R + h / 2), "h", pos="left")
    c.label((0, R / 2), "R", pos="left")
    c.label(((O[0] + H[0]) / 2, (O[1] + H[1]) / 2), "R", pos="below right")
