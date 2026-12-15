"""S15, Chapter 1, fig:exp-scale.

A scale of lengths in metres from 10^-10 to 10^12, one tick for each factor 100. Each object is placed at the
exponent log10 of its length: a water molecule 3e-10 m, a red blood cell 7e-6 m, a grain of sand 1e-3 m, a person
1.7 m, a bridge 1e3 m, the Earth 1.3e7 m, the distance to the Sun 1.5e11 m.
"""
import math

from mhb.figlib import FULL, figure, style

THINGS = [("water molecule", 3e-10), ("red blood cell", 7e-6), ("grain of sand", 1e-3), ("person", 1.7),
          ("bridge", 1e3), ("Earth", 1.3e7), ("to the Sun", 1.5e11)]
POS = [(math.log10(v), name) for name, v in THINGS]
assert all(-10 <= x <= 12 for x, _ in POS)
assert abs(math.log10(1.5e11) - 11.176) < 1e-3
U = 0.5   # one unit of exponent


@figure("s15-exp-scale", size=(FULL, 1.5), alt="A long scale with ticks from 10 to the -10 to 10 to the 12 metres, every factor of 100. Dots mark a water molecule, a red blood cell, a grain of sand, a person, a bridge, the Earth and the distance to the Sun.")
def scale(c):
    c.segment((-10 * U - 0.2, 0), (12 * U + 0.2, 0), color="ink", width=style.AXIS, arrow="->")
    for e in range(-10, 13, 2):
        c.tick((e * U, 0), (0, 1), length=4)
        c.label((e * U, 0), f"10^{{{e}}}", pos="below", size="scriptsize", gap=3)
    for k, (x, name) in enumerate(POS):
        up = k % 2 == 0
        y = 0.55 if up else 0.95
        c.point((x * U, 0), color="accent", r=2.2)
        c.segment((x * U, 0.08), (x * U, y - 0.08), color="muted", width=style.CONSTR)
        c.text((x * U, y), name, pos="above", size="scriptsize")
    c.text((12 * U + 0.3, -0.05), "m", pos="below right", size="scriptsize")
