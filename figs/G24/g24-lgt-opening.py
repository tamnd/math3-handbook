"""G24, Chapter 7, fig:lgt-opening: the opening problem of the chapter.

A = (0, 0) and C = (1, 0). The point P is where the ray from A at 40 degrees to AC meets the ray from C at 30 degrees to
CA. The vertex B is on the ray from A at 50 degrees, with the angle PBA = 20 degrees. The program asserts the four given
angles, and that x = PBC = 60 and y = PCB = 20 degrees.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, angle_mark, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def e(deg):
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


A, C = pt(0.0, 0.0), pt(1.0, 0.0)
P = A + (math.sin(math.radians(30)) / math.sin(math.radians(110))) * e(40)
B = A + (math.sin(math.radians(150)) / math.sin(math.radians(20))) * np.linalg.norm(P - A) * e(50)
for (X, V, Y), value in [((P, A, B), 10), ((P, A, C), 40), ((P, B, A), 20), ((P, C, A), 30), ((P, B, C), 60),
                         ((P, C, B), 20)]:
    assert np.isclose(angle(X, V, Y), value)


def unit(v):
    return v / np.linalg.norm(v)


def leader(cv, V, X, Y, inner, out, text):
    """A thin line from inside the narrow angle XVY, at the distance inner from V, across the line VX to its label."""
    m = V + inner * unit(unit(X - V) + unit(Y - V))
    n = np.array([-(X - V)[1], (X - V)[0]]) / np.linalg.norm(X - V)
    if (Y - V) @ n > 0:
        n = -n
    L = m + out * n
    assert ((L - V) @ n) > 0.05
    cv.segment(m, L, color="muted", width=0.4)
    cv.label(L, text, pos=float(np.degrees(np.arctan2(n[1], n[0]))))

ALT = ("A triangle ABC with the base AC at the bottom and B at the top, and a point P inside it joined to the three "
       "vertices. At A the marks show 10 degrees between AB and AP and 40 degrees between AP and AC. At B the mark "
       "shows 20 degrees between BA and BP, and the unknown angle x between BP and BC. The labels 10 and 20 degrees "
       "stand outside AB, with thin leaders. At C the mark shows 30 degrees between CA and CP, and the unknown angle "
       "y between CP and CB.")


@figure("g24-lgt-opening", size=(3.6, 2.6), alt=ALT)
def opening(cv):
    cv.polygon([A, B, C], color="ink", width=1.0)
    for V in (A, B, C):
        cv.segment(P, V, color="ink", width=0.7)
    angle_mark(cv, A, B, P, r=36)
    leader(cv, A, B, P, 0.17, 0.11, r"10^\circ")
    angle_mark(cv, A, P, C, r=14, label=r"40^\circ")
    angle_mark(cv, B, A, P, r=38)
    leader(cv, B, A, P, 0.18, 0.11, r"20^\circ")
    angle_mark(cv, C, P, A, r=16, label=r"30^\circ")
    angle_mark(cv, B, P, C, r=12, color="accent", label="x")
    angle_mark(cv, C, B, P, r=22, color="accent", label="y")
    cv.point(A, "A", pos=200)
    cv.point(B, "B", pos=90)
    cv.point(C, "C", pos=-20)
    cv.point(P, "P", pos=-80)
