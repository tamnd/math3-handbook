"""S19, Chapter 5, fig:uci-opening (index.md).

A wheel of radius 10 m with its centre 12 m above the ground. A seat starts at A, level with the centre on the right,
and turns counterclockwise. After 30 degrees it is 17 m high; after 150 degrees it is also 17 m high; after 210 degrees
it is 7 m high.
"""
import math

from mhb.figlib import figure

C, R = (0.0, 12.0), 10.0


def seat(deg):
    t = math.radians(deg)
    return (C[0] + R * math.cos(t), C[1] + R * math.sin(t))


assert abs(seat(30)[1] - 17) < 1e-9 and abs(seat(150)[1] - 17) < 1e-9 and abs(seat(210)[1] - 7) < 1e-9


@figure("s19-uci-opening", size=(3.4, 3.2), alt="A big wheel stands on the ground. Its centre is 12 m above the ground and its radius is 10 m. Seat A is level with the centre on the right. Seats at 30 degrees and at 150 degrees from A are both 17 m high, and the seat at 210 degrees is 7 m high. Dotted lines drop from the seats to the ground.")
def opening(a):
    a.segment((-13, 0), (13, 0), color="ink")
    a.circle(C, R, color="ink")
    a.segment((-4, 0), C, color="muted")
    a.segment((4, 0), C, color="muted")
    a.point(C, "C", pos="below", size="footnotesize")
    a.point(seat(0), "A", pos="right", size="footnotesize")
    a.segment(C, seat(0), color="muted", dash="dotted")
    for d, pos in ((30, "above right"), (150, "above left"), (210, "below left")):
        p = seat(d)
        a.segment(C, p, color="accent")
        a.point(p, f"{d}^\\circ", pos=pos, color="accent", size="footnotesize")
        a.segment(p, (p[0], 0), color="muted", dash="dotted")
    a.angle(C, seat(0), seat(30), r=14, color="accent")
    a.label((seat(30)[0] + 0.6, 8.5), "17", pos="right", size="footnotesize")
    a.label((seat(210)[0] - 0.6, 3.5), "7", pos="left", size="footnotesize")
