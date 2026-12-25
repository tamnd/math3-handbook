"""D7, Chapter 12, fig:hcon-fingerprint. Two independent sets with the same fingerprint in one container. Checked: the outline of
S lies in both sets, and both sets lie in the container, which lies in V."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

STEP = [2 * math.pi * k / 90 for k in range(90)]


class Oval:
    def __init__(self, x, y, a, b, turn=0.0):
        self.x, self.y, self.a, self.b, self.t = x, y, a, b, math.radians(turn)

    def points(self):
        c, s = math.cos(self.t), math.sin(self.t)
        return [(self.x + self.a * math.cos(u) * c - self.b * math.sin(u) * s,
                 self.y + self.a * math.cos(u) * s + self.b * math.sin(u) * c) for u in STEP]

    def has(self, p):
        c, s = math.cos(self.t), math.sin(self.t)
        dx, dy = p[0] - self.x, p[1] - self.y
        return ((dx * c + dy * s) / self.a) ** 2 + ((dy * c - dx * s) / self.b) ** 2 < 1


BOX = [(0.0, 0.0), (8.0, 0.0), (8.0, 4.0), (0.0, 4.0)]
F = Oval(4.6, 2.0, 3.15, 1.75)
ONE = Oval(4.0, 2.35, 2.0, 0.75, 12)
TWO = Oval(4.3, 1.75, 2.1, 0.75, -20)
S = Oval(3.35, 2.15, 0.62, 0.35)
assert all(ONE.has(p) and TWO.has(p) for p in S.points())
assert all(F.has(p) for p in ONE.points() + TWO.points())
assert all(0 < x < 8 and 0 < y < 4 for x, y in F.points())

ALT = ("A gray rectangle V with a white oval f(S) inside. In the oval there are two sets that overlap, I with a full line and I' with a "
       "dashed line. A small filled oval S lies in both of them.")


@figure("d7-hcon-fingerprint", size=(4.5, 2.3), aspect="equal", alt=ALT)
def draw(c):
    c.region(BOX, color="grey", k=0.75)
    c.polygon(BOX, color="ink", width=style.CTRL)
    c.polygon(F.points(), fill="white", color="ink", width=style.VECTOR)
    c.polygon(ONE.points(), color="accent", width=style.CURVE)
    c.polygon(TWO.points(), color="ink", width=style.VECTOR, dash="dashed")
    c.polygon(S.points(), fill="accent!30", color="accent", width=style.VECTOR)
    c.label((S.x, S.y), "S", pos="center", size="footnotesize")
    c.label((5.35, 2.75), "I", pos="center", color="accent")
    c.label((5.6, 1.2), "I'", pos="center")
    c.label((7.0, 2.0), "f(S)", pos="center")
    c.label((0.45, 3.6), "V", pos="center")
