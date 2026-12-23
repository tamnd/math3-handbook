"""G13, Chapter 9, fig:lbd-complement. The plane without a conic, and its class group Z/2."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure, tint

ZS = range(-1, 5)
DEG = 2
assert {d % DEG for d in ZS} == {0, 1}

ALT = ("Left, a shaded plane without a dashed ellipse C, and a line L that crosses the ellipse. Right, the integers from -1 to 4 as points "
       "on a line, the group of the plane: even numbers are filled, odd ones are rings, with L at 1 and C and 2L at 2. An arrow goes "
       "down to the group of the complement U, with a filled point 0 and a ring for L.")


@figure("g13-lbd-complement", size=(FULL, 2.2), alt=ALT)
def complement(c):
    W, H = 2.3, 1.55
    c.polygon([(-W, -H), (W, -H), (W, H), (-W, H)], color=None, fill=tint("accent", 0.85))
    ring = [(1.25 * cos(2 * pi * i / 120) - 0.2, 0.85 * sin(2 * pi * i / 120)) for i in range(121)]
    c.curve(ring, color="white", width=4.5)
    c.curve(ring, color="ink", width=0.9, dash="dashed")
    c.segment((-W, -0.75), (W, 1.0), color="accent", width=1.4)
    c.label((W, 1.0), "L", pos="right", gap=4, color="accent")
    c.label((-0.2, -0.85), "C", pos="below", gap=5)
    c.label((0, -H), "U", pos="below", gap=5)
    x0, s, y1, y2 = 5.2, 0.95, 0.75, -1.15
    at = lambda d: (x0 + s * d, y1)
    c.segment((at(ZS[0])[0] - 0.4, y1), (at(ZS[-1])[0] + 0.4, y1), color="muted", width=0.6)
    for d in ZS:
        even = d % DEG == 0
        c.point(at(d), color="accent", r=3.2, hollow=not even)
        c.label(at(d), str(d), pos="below", gap=6, size="footnotesize")
    c.label(at(1), "L", pos="above", gap=6)
    c.label(at(2), r"C,\ 2L", pos="above", gap=6)
    c.arrow((at(1.5)[0], y1 - 0.85), (at(1.5)[0], y2 + 0.35))
    for d, name in ((0, "0"), (1, "L")):
        p = (x0 + s * (1 + d), y2)
        c.point(p, color="accent", r=3.2, hollow=d == 1)
        c.label(p, name, pos="below", gap=6, size="footnotesize")
    c.label((at(4)[0] + 0.4, y1), r"\mathbb{Z}", pos="right", gap=6)
    c.label((at(4)[0] + 0.4, y2), r"\mathbb{Z}/2", pos="right", gap=6)
