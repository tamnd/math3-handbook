"""S19, Chapter 1: the figures of the chapter on the sine, the cosine and the tangent of an acute angle.

fig:rtt-opening: a ladder of length 5 at 70 degrees to the ground, against a wall; the height h is unknown.
fig:rtt-sides: (a) the right triangle ABC with C = 90 degrees, seen from A; (b) the same triangle seen from B.
fig:rtt-shadow: a stick 1.5 tall with a shadow 2, and a tree with a shadow 12; parallel rays of the sun.
fig:rtt-similar: three right triangles with the angle 35 degrees at A and the adjacent sides 2, 4, 6.
fig:rtt-unit: (a) the triangle with the hypotenuse 1 and the legs sin A, cos A; (b) the hypotenuse c.
fig:rtt-growth: (a) OX = 1 and the rays at A < B meeting the perpendicular l at P, Q; (b) sin and cos on 0..90.
fig:rtt-ramp: a ramp with the run 6 and the rise 0.5.

Method: points from coordinates with math; each function asserts the lengths and angles its caption states.
"""
import math

from mhb.figlib import figure, FULL


def rad(deg):
    return math.radians(deg)


def close(x, y, eps=0.01):
    return abs(x - y) < eps


@figure("s19-rtt-opening", size=(2.6, 3.0), alt="A ladder leans against a vertical wall. It makes an angle of 70 degrees with the ground. Its length is 5 m, and the height h where it touches the wall is unknown.")
def opening(c):
    d, h = 5 * math.cos(rad(70)), 5 * math.sin(rad(70))
    assert close(h, 4.698) and close(d, 1.710)
    foot, top, corner = (d, 0), (0, h), (0, 0)
    c.segment((-0.6, 0), (d + 0.8, 0), color="muted")
    c.segment((0, 0), (0, h + 0.6), color="muted", width=2.0)
    c.segment(foot, top, color="accent", width=1.6)
    c.right_angle(corner, foot, top)
    c.angle(foot, top, (-1, 0), label=r"70^\circ", r=16)
    c.label((d / 2, h / 2), r"5\ \mathrm{m}", pos="above right")
    c.label((0, h / 2), "h", pos="left")
    c.text((-0.1, h + 0.35), "wall", pos="left", color="muted")
    c.text((d + 0.5, -0.05), "ground", pos="below", color="muted")


def triangle(cv, view):
    A, C, B = (0, 0), (4, 0), (4, 3)
    cv.polygon([A, C, B])
    cv.right_angle(C, A, B)
    cv.point(A, "A", pos="below left")
    cv.point(B, "B", pos="above")
    cv.point(C, "C", pos="below right")
    cv.label((2, 1.5), "c", pos="above left")
    if view == "A":
        cv.angle(A, C, B, r=14, color="accent")
        cv.text((4, 1.5), "opposite $a$", pos="right", color="accent")
        cv.text((2, 0), "adjacent $b$", pos="below", color="accent")
    else:
        cv.angle(B, A, C, r=14, color="accent")
        cv.text((4, 1.5), "adjacent $a$", pos="right", color="accent")
        cv.text((2, 0), "opposite $b$", pos="below", color="accent")


@figure("s19-rtt-sides", size=(FULL, 2.0), panels=2, alt="Two copies of a right triangle ABC with the right angle at C. In the first, the angle A is marked, the side a = BC is called opposite and the side b = AC adjacent. In the second, the angle B is marked, and the names change: b is opposite and a is adjacent. The hypotenuse c is the same in both.")
def sides(p, q):
    assert close(math.hypot(4, 3), 5)
    triangle(p, "A")
    p.caption = "seen from $A$"
    triangle(q, "B")
    q.caption = "seen from $B$"


@figure("s19-rtt-shadow", size=(FULL, 3.3), alt="On flat ground, an upright stick 1.5 m tall casts a shadow 2 m long, and a tree casts a shadow 12 m long. Dashed parallel rays of the sun pass the top of the stick and the top of the tree and reach the ends of the shadows at the same angle alpha.")
def shadow(c):
    k = 1.5 / 2
    tree_h = k * 12
    assert close(tree_h, 9.0)
    s0, t0 = 0.0, 4.5
    c.segment((-0.5, 0), (t0 + 12.8, 0), color="muted")
    c.segment((s0, 0), (s0, 1.5), width=1.6)
    c.segment((s0, 1.5), (s0 + 2, 0), color="accent", dash="dashed")
    c.segment((s0, 0), (s0 + 2, 0), color="muted", width=2.4)
    c.segment((t0, 0), (t0, tree_h), width=2.2)
    c.segment((t0, tree_h), (t0 + 12, 0), color="accent", dash="dashed")
    c.segment((t0, 0), (t0 + 12, 0), color="muted", width=2.4)
    c.right_angle((s0, 0), (1, 0), (s0, 1))
    c.right_angle((t0, 0), (t0 + 1, 0), (t0, 1))
    c.angle((s0 + 2, 0), (s0, 1.5), (s0 - 1, 0), label=r"\alpha", r=12)
    c.angle((t0 + 12, 0), (t0, tree_h), (t0, 0), label=r"\alpha", r=18)
    c.label((s0, 0.75), "1.5", pos="left")
    c.label((s0 + 1, 0), "2", pos="below")
    c.label((t0, tree_h / 2), "h", pos="left")
    c.label((t0 + 6, 0), "12", pos="below")
    assert close(math.atan(tree_h / 12), math.atan(k), 1e-12)


@figure("s19-rtt-similar", size=(4.4, 3.0), alt="Two rays leave the point A at an angle of 35 degrees. Perpendiculars from the lower ray at the distances 2, 4 and 6 from A reach the upper ray at the heights 1.4, 2.8 and 4.2, which makes three nested right triangles.")
def similar(c):
    t = math.tan(rad(35))
    hs = [x * t for x in (2, 4, 6)]
    assert [round(h, 1) for h in hs] == [1.4, 2.8, 4.2]
    c.segment((0, 0), (7, 0))
    c.segment((0, 0), (7, 7 * t))
    for x, h in zip((2, 4, 6), hs):
        c.segment((x, 0), (x, h), color="accent", width=1.4)
        c.right_angle((x, 0), (0, 0), (x, 1))
        c.label((x, h / 2), f"{h:.1f}", pos="right", color="accent")
        c.label((x, 0), str(x), pos="below")
    c.angle((0, 0), (1, 0), (1, t), label=r"35^\circ", r=22)
    c.point((0, 0), "A", pos="left")


def unit_tri(cv, s, name):
    ca, sa = s * math.cos(rad(35)), s * math.sin(rad(35))
    P0, C, B = (0, 0), (ca, 0), (ca, sa)
    assert close(math.hypot(ca, sa), s)
    cv.polygon([P0, C, B])
    cv.right_angle(C, P0, B)
    cv.angle(P0, C, B, label="A", r=16)
    cv.label((ca / 2, sa / 2), name, pos="above left")
    pre = "" if name == "1" else name + r"\,"
    cv.label((ca, sa / 2), pre + r"\sin A", pos="right", color="accent")
    cv.label((ca / 2, 0), pre + r"\cos A", pos="below", color="accent")


@figure("s19-rtt-unit", size=(FULL, 2.0), panels=2, alt="Two similar right triangles with the angle A. The first has the hypotenuse 1, the vertical leg sin A and the horizontal leg cos A. The second is larger, with the hypotenuse c and the legs c sin A and c cos A.")
def unit(p, q):
    unit_tri(p, 1.0, "1")
    p.caption = "hypotenuse 1"
    unit_tri(q, 1.7, "c")
    q.caption = "hypotenuse $c$"


@figure("s19-rtt-growth", size=(FULL, 2.6), panels=2, share=False, alt="Left: a segment OX of length 1 with a vertical line l at X. Two rays from O at the angles A and B, with A smaller, meet l at P and Q; P is lower than Q. Right: the graphs of the sine, rising from 0 to 1, and of the cosine, falling from 1 to 0, for angles from 0 to 90 degrees. They cross at 45 degrees at the height about 0.71.")
def growth(p, q):
    ta, tb = math.tan(rad(25)), math.tan(rad(50))
    assert ta < tb
    O, X, P, Q = (0, 0), (1, 0), (1, ta), (1, tb)
    p.segment(O, X)
    p.segment((1, -0.1), (1, 1.45), color="muted")
    p.segment(O, (1.15, 1.15 * ta), color="accent")
    p.segment(O, (1.15, 1.15 * tb), color="accent", dash="dashed")
    p.right_angle(X, O, Q)
    p.angle(O, X, P, label="A", r=26)
    p.angle(O, X, Q, r=14)
    # B/2 = A here, so the label B goes between the two rays, not on the ray of A
    p.label(O, "B", pos=37.5, gap=17)
    p.point(O, "O", pos="left")
    p.point(X, "X", pos="below right")
    p.point(P, "P", pos="below right")
    p.point(Q, "Q", pos="right")
    p.label((1, 1.4), r"\ell", pos="right", color="muted")
    p.caption = r"$XP = \tan A < XQ = \tan B$"
    sx = 1.5 / 90          # the angles 0..90 degrees are drawn on 0..1.5
    q.axes(0, 1.5, 0, 1.0, xlabel="A", ylabel="", xticks=[0.75, 1.5], xticklabels=[r"45^\circ", r"90^\circ"],
           yticks=[0.5, 1.0])
    q.function(lambda x: math.sin(rad(x / sx)), 0, 1.5, color="accent")
    q.function(lambda x: math.cos(rad(x / sx)), 0, 1.5, color="ink", dash="dashed")
    m = math.sin(rad(45))
    assert close(m, math.cos(rad(45)), 1e-12) and close(m, 0.7071, 1e-4)
    q.segment((0.75, 0), (0.75, m), color="muted", dash="dotted")
    q.point((0.75, m))
    q.label((1.45, math.sin(rad(87))), r"\sin A", pos="above left", color="accent")
    q.label((1.3, math.cos(rad(78))), r"\cos A", pos="above right")
    q.caption = "the sine grows, the cosine falls"


@figure("s19-rtt-ramp", size=(FULL, 1.1), alt="A long thin right triangle: a ramp with a horizontal run of 6 m and a vertical rise of 0.5 m, with the small angle A at the lower end.")
def ramp(c):
    A = math.degrees(math.atan(0.5 / 6))
    assert close(A, 4.76) and close(math.hypot(6, 0.5), 6.02)
    c.polygon([(0, 0), (6, 0), (6, 0.5)], fill="light")
    c.right_angle((6, 0), (0, 0), (6, 0.5), s=4)
    c.angle((0, 0), (6, 0), (6, 0.5), r=40)
    # the angle is too thin to hold its label, so A goes just below the end of the arc
    c.label((0, 0), "A", pos=-12, gap=42)
    c.label((3, 0), r"6\ \mathrm{m}", pos="below")
    c.label((6, 0.25), r"0.5\ \mathrm{m}", pos="right")
