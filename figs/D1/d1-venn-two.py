"""D1, Chapter 5, fig:ie-venn-two. Two sets in a universe: the class of 30 students with 18 in French and 15 in German.

The four regions carry their sizes: 10 in French only, 8 in both, 7 in German only and 5 in neither. The method:
the program builds the class as a list of 30 students with their courses, counts each region, and checks the rule
|F u G| = |F| + |G| - |F n G| = 18 + 15 - 8 = 25.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style, tint

STUDENTS = [("F",)] * 10 + [("F", "G")] * 8 + [("G",)] * 7 + [()] * 5
F = {i for i, s in enumerate(STUDENTS) if "F" in s}
G = {i for i, s in enumerate(STUDENTS) if "G" in s}
assert len(STUDENTS) == 30 and len(F) == 18 and len(G) == 15 and len(F & G) == 8
assert len(F | G) == len(F) + len(G) - len(F & G) == 25 and 30 - len(F | G) == 5

R, D = 1.0, 0.55          # radius of a circle and half the distance of the centres


def lens():
    a = math.acos(D / R)
    t1 = np.linspace(-a, a, 40)
    t2 = np.linspace(math.pi - a, math.pi + a, 40)
    left = [(-D + R * math.cos(t), R * math.sin(t)) for t in t1]
    right = [(D + R * math.cos(t), R * math.sin(t)) for t in t2]
    return left + right


ALT = ("A rectangle, the class of 30, holds two overlapping circles F and G. The part of F outside G shows 10, the "
       "overlap shows 8, the part of G outside F shows 7, and the space outside both circles shows 5.")


@figure("d1-venn-two", size=(WIDE, 2.0), alt=ALT)
def venn(c):
    c.rounded_rect(-2.2, -1.25, 2.2, 1.25, 0.08, color="ink", width=style.CTRL)
    for x in (-D, D):
        c.circle((x, 0), R, color=None, fill=tint("accent", 0.85), layer=0)
    c.path(lens(), color=None, fill=tint("accent", 0.6), closed=True, layer=0)
    for x in (-D, D):
        c.circle((x, 0), R, color="ink", width=style.VECTOR)
    c.label((-D - 0.5, 0), "10", pos="center")
    c.label((0, 0), "8", pos="center")
    c.label((D + 0.5, 0), "7", pos="center")
    c.label((1.85, -0.95), "5", pos="center")
    c.label((-D - 0.85, 0.8), "F", pos="center")
    c.label((D + 0.85, 0.8), "G", pos="center")
    c.text((-1.95, 1.05), "class of 30", pos="right", size="footnotesize")
