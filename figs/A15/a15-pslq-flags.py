"""A15, Chapter 8, fig:pslq-flags. The 21 complete flags of F_2^3 as the edges between the 7 points and the 7 lines."""

from math import cos, pi, sin

from mhb.figlib import WIDE, figure

POINT = [(1, 0, 0)]  # the powers of theta in F_8 with theta^3 = theta + 1, in the basis 1, theta, theta^2
while len(POINT) < 7:
    a, b, d = POINT[-1]
    POINT.append((d, (a + d) % 2, b))
LINE = [{POINT[j], POINT[(j + 1) % 7], POINT[(j + 3) % 7]} for j in range(7)]
assert len(set(POINT)) == 7 and all(all(sum(t) % 2 == 0 for t in zip(*L)) for L in LINE)
FLAGS = [(i, j) for i in range(7) for j in range(7) if POINT[i] in LINE[j]]
assert len(FLAGS) == 21 and LINE[0] == {(1, 0, 0), (0, 1, 0), (1, 1, 0)}  # the line of e_1 and e_2
ALT = ("Fourteen dots on a circle, seven filled ones and seven empty ones in turn. Fourteen edges join neighbours on the circle, and seven chords join each filled dot to an empty one. "
       "The filled dots have the vectors 100, 010, 001, 110, 011, 111, 101 as labels, clockwise from the top. The edge from 100 to the next empty dot is thick, and its ends are marked V1 and V2.")


@figure("a15-pslq-flags", size=(WIDE * 0.86, 2.9), alt=ALT)
def flags(c):
    def at(k, r=2.0):
        t = pi / 2 - pi * k / 7
        return (r * cos(t), r * sin(t))
    for i, j in FLAGS:
        std = (i, j) == (0, 0)
        c.segment(at(2 * i), at(2 * j + 1), color="accent" if std else "muted", width=2.6 if std else 0.9)
    for k in range(7):
        c.point(at(2 * k), r=3.4, color="accent" if k == 0 else "ink")
        c.point(at(2 * k + 1), r=3.4, color="accent" if k == 0 else "ink", hollow=True)
        c.label(at(2 * k, 2.4), "".join(map(str, POINT[k])), pos="center", size="small")
    c.label((0.12, 1.62), "V_1", pos="center", size="small", color="accent")
    c.label(at(1, 2.34), "V_2", pos="center", size="small", color="accent")
