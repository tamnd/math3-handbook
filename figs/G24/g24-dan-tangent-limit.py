"""G24, Chapter 1, fig:dan-tangent-limit: the tangent as the limit of a chord.

A circle through A, B, C and the tangent t at A. Two points C' of the circle near A give chords AC' that come close to
t. The arrows mark the directed angle from t to AB and the directed angle ACB; they are equal. The program asserts
this, and that the angle from AC' to AB tends to the angle from t to AB.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dangle, dline, on_circle, pt, same_mod180, tangent_dir, turn_arrow  # noqa: E402

from mhb.figlib import figure  # noqa: E402

G = (pt(0.0, 0.0), 1.0)
A, B, C = on_circle(G, 100.0), on_circle(G, 220.0), on_circle(G, 340.0)
T = A + pt(math.cos(math.radians(190.0)), math.sin(math.radians(190.0)))
assert same_mod180(dline(A, A + tangent_dir(G, A), A, T), 0.0)
assert same_mod180(dline(A, T, A, B), dangle(A, C, B))
for d in (5.0, 1.0, 0.01):
    Cp = on_circle(G, 100.0 - d)
    assert same_mod180(dline(Cp, A, A, B), dangle(Cp, C, B))
assert abs(dline(on_circle(G, 99.99), A, A, B) - dline(A, T, A, B)) < 0.01

ALT = ("A circle with A at the upper left, B at the lower left and C at the right, and the triangle ACB. The tangent t "
       "at A is drawn thick. Two dashed chords from A to points C' near A on the arc toward C come closer and closer "
       "to t. An arrow at A turns from t to AB, and an arrow at C turns from CA to CB; they show the same angle.")


@figure("g24-dan-tangent-limit", size=(2.8, 2.3), alt=ALT)
def tangent_limit(c):
    c.view(-1.65, 1.35, -1.15, 1.35)
    c.circle(*G, color="ink")
    c.line(A, T, color="accent", width=1.1)
    for deg in (40.0, 70.0):
        Cp = on_circle(G, deg)
        c.line(A, Cp, color="muted", dash="dashed")
        c.point(Cp, "C'" if deg == 40.0 else None, pos=20)
    c.polygon([A, C, B], color="ink", width=0.7)
    turn_arrow(c, A, T, B, 0.3)
    c.label(pt(-0.9, 0.58), r"\measuredangle(t, AB)", pos=180, color="accent")
    turn_arrow(c, C, A, B, 0.45, label=r"\measuredangle ACB", pos=180)
    c.label(A + 1.25 * (T - A), "t", pos=90)
    c.point(A, "A", pos=60)
    c.point(B, "B", pos=220)
    c.point(C, "C", pos=-20)
