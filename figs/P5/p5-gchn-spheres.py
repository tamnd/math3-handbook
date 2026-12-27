"""P5, Chapter 10, fig:gchn-spheres. Small disks of the noise in the large disk of the outputs, for n = 2.

The ratio P/N is 15, so the radii have the ratio 4 and the areas the ratio 16. The program checks that the ten small
disks do not overlap, that they lie in the large disk, and that the words satisfy the power constraint.
"""

import math

from mhb.figlib import figure, tint

R = 4.0
WORDS = [(0.0, 0.0)] + [(2.98 * math.cos(math.radians(40 * k + 20)), 2.98 * math.sin(math.radians(40 * k + 20)))
                        for k in range(9)]
assert all(math.dist(p, q) >= 2 for i, p in enumerate(WORDS) for q in WORDS[:i])
assert all(math.hypot(*p) + 1 <= R and math.hypot(*p) <= math.sqrt(R * R - 1) for p in WORDS)
assert len(WORDS) <= R * R

ALT = ("A large circle with ten small shaded disks in it that do not overlap. One small disk is in the middle and nine "
       "stand in a ring near the edge. Each small disk has a dot in its centre, the word. An arrow from the centre to the "
       "edge of the large circle shows its radius, the root of n(P + N). An arrow in one small disk shows the radius of "
       "the small disks, the root of nN.")


@figure("p5-gchn-spheres", size=(3.7, 2.7), alt=ALT)
def spheres(c):
    c.circle((0, 0), R, color="ink", width=1.0)
    for w in WORDS:
        c.circle(w, 1.0, color="accent", fill=tint("accent", 0.75), width=0.8)
    for w in WORDS:
        c.point(w, color="accent", r=1.3)
    a = math.radians(-40)
    c.arrow((0, 0), (R * math.cos(a), R * math.sin(a)), color="ink", width=0.8)
    c.label((R * math.cos(a), R * math.sin(a)), r"\sqrt{n(P + N)}", pos="below right", size="footnotesize", gap=3)
    w = WORDS[1]
    tip = (w[0] + math.cos(math.radians(20)), w[1] + math.sin(math.radians(20)))
    c.arrow(w, tip, color="accent", width=0.8)
    c.label((R * math.cos(math.radians(20)), R * math.sin(math.radians(20))), r"\sqrt{nN}", pos="right",
            size="footnotesize", gap=4, color="accent")
