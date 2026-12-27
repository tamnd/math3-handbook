"""D14, Chapter 12, fig:inap-plane. A line through the origin separates two unit vectors with the angle theta."""

import math

from mhb.figlib import figure

LOW, HIGH, LINE = 15, 80, 58
assert LOW < LINE < HIGH

ALT = ("A circle with two arrows from its centre to its boundary, v_i almost to the right and v_j almost upward. The "
       "angle between them is theta. The sector between the arrows is shaded, and so is the opposite sector. A heavy "
       "dashed line through the centre lies in the two shaded sectors, so the arrows are on different sides of it.")


def at(a, r=1.0):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


@figure("d14-inap-plane", size=(3.2, 2.3), alt=ALT)
def plane(c):
    for shift in (0, 180):
        c.region([(0, 0)] + [at(a + shift) for a in range(LOW, HIGH + 1)], k=0.82)
    c.circle((0, 0), 1, color="muted", width=0.7)
    c.segment(at(LINE + 180, 1.3), at(LINE, 1.3), width=1.3, dash="dashed")
    for a, name, pos in ((LOW, "v_i", "right"), (HIGH, "v_j", "above")):
        c.arrow((0, 0), at(a), color="accent", width=1.6)
        c.label(at(a, 1.03), name, pos=pos, size="small", color="accent")
    c.arc((0, 0), 0.34, LOW, HIGH, width=0.6)
    c.label(at(34, 0.5), r"\theta", pos="center", size="small")
    c.label(at(LINE, 1.3), r"\text{random plane}", pos="right", size="footnotesize", gap=4)
