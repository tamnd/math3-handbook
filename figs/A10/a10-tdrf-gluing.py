"""A10, Chapter 13, fig:tdrf-gluing. A morphism on the circle that is 0 on two arcs and not 0 on the circle.

The program computes with the two arcs: homotopies on U and V can change by constants a and b, and this changes both
differences by a - b. So the differences (0, 1) can never become (0, 0).
"""

from mhb.figlib import FULL, figure

DIFFERENCE = (0, 1)
assert (0, 0) not in {(DIFFERENCE[0] + a - b, DIFFERENCE[1] + a - b) for a in range(-9, 10) for b in range(-9, 10)}

ALT = ("A circle with a longer arc U on its left side, drawn outside, and a longer arc V on its right side, drawn "
       "inside. The arcs overlap at the top and at the bottom, and these two parts are shaded. The label at the top is "
       "h_U - h_V = 0, and the label at the bottom is h_U - h_V = 1. The arcs have the labels epsilon = d h_U and "
       "epsilon = d h_V.")
R, OUT, IN, A = 1.3, 1.5, 1.1, 28


@figure("a10-tdrf-gluing", size=(0.85 * FULL, 2.1), alt=ALT)
def gluing(c):
    from math import cos, pi, sin

    def on(r, d):
        return r * cos(pi * d / 180), r * sin(pi * d / 180)

    for mid, value in ((90, DIFFERENCE[0]), (270, DIFFERENCE[1])):
        angles = [mid - A + 2 * A * i / 20 for i in range(21)]
        c.region([on(OUT, d) for d in angles] + [on(IN, d) for d in reversed(angles)], color="accent", k=0.8)
        c.label(on(OUT + 0.05, mid), f"h_U - h_V = {value}", pos="above" if mid == 90 else "below", color="accent")
    c.circle((0, 0), R, color="light", width=0.8)
    c.arc((0, 0), OUT, 90 - A, 270 + A, color="ink", width=1.4)
    c.arc((0, 0), IN, -90 - A, 90 + A, color="muted", width=1.4)
    c.label(on(OUT, 180), r"U\colon\ \varepsilon = d h_U", pos="left", gap=5, box=(2.0, 0.45))
    c.label(on(R + 0.1, 0), r"V\colon\ \varepsilon = d h_V", pos="right", gap=5, box=(2.0, 0.45), color="muted")
