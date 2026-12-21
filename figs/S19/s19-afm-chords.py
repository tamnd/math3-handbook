"""S19, Chapter 9, fig:afm-chords (01-afm-difference.md).

(a) P at a = 130 degrees, Q at b = 40 degrees, chord PQ. (b) after the turn through -b: A = (1, 0) and P' at
a - b = 90 degrees. Both chords have the length sqrt(2 - 2 cos 90) = sqrt 2.
"""
import math

from mhb.figlib import FULL, figure

A_DEG, B_DEG = 130, 40


def pt(t):
    return (math.cos(math.radians(t)), math.sin(math.radians(t)))


P, Q, A, P1 = pt(A_DEG), pt(B_DEG), pt(0), pt(A_DEG - B_DEG)
assert abs(math.dist(P, Q) - math.dist(P1, A)) < 1e-12
assert abs(math.dist(P, Q) ** 2 - (2 - 2 * math.cos(math.radians(A_DEG - B_DEG)))) < 1e-12


@figure("s19-afm-chords", size=(FULL, 2.6), panels=2, share=False, aspect="equal", alt="Two unit circles. Left: the points P at the angle a and Q at the angle b, joined by a chord. Right: the same picture turned through minus b, so that Q lands on A = (1, 0) and P lands on P prime at the angle a minus b; the chord P prime A has the same length.")
def chords(a, b):
    for c in (a, b):
        c.axes(-1.3, 1.3, -1.3, 1.3, xticks=(), yticks=(), halo=True)
        c.circle((0, 0), 1, color="muted")
    a.segment((0, 0), P, color="muted")
    a.segment((0, 0), Q, color="muted")
    a.segment(P, Q, color="accent")
    a.point(P, "P", pos="above left")
    a.point(Q, "Q", pos="above right")
    a.angle((0, 0), (1, 0), Q, label="b", r=9)
    a.angle((0, 0), (1, 0), P, label="a", r=17)
    a.caption = "the angles a and b"
    b.segment((0, 0), P1, color="muted")
    b.segment(P1, A, color="accent")
    b.point(P1, "P'", pos="above left")
    b.point(A, "A", pos="below right")
    b.angle((0, 0), A, P1, label="a - b", r=12)
    b.caption = "after the turn through -b"
