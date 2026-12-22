"""T2, Chapter 7, fig:unth-cm. The units of Q(zeta_5) at one embedding: a real unit and a turn by a multiple of 36 degrees.

The program checks that each drawn number has all conjugates of a unit, by the product over the two embeddings, and that
1 + zeta_5 is among the drawn points.
"""

import cmath
import math

from mhb.figlib import WIDE, figure

PHI = (1 + math.sqrt(5)) / 2
Z = cmath.exp(2j * math.pi / 5)
ROOTS = [s * Z ** j for s in (1, -1) for j in range(5)]
LEVELS = (-1, 0, 1, 2)
UNITS = {(l, m): r * PHI ** l for l in LEVELS for m, r in enumerate(ROOTS)}
for (l, m), u in UNITS.items():
    assert math.isclose(abs(u) ** 2 * PHI ** (-2 * l), 1)
    assert min(abs(u / abs(u) - cmath.exp(1j * math.pi * k / 5)) for k in range(10)) < 1e-9
assert min(abs(u - (1 + Z)) for u in UNITS.values()) < 1e-9
assert min(abs(u - (1 + Z * Z)) for u in UNITS.values()) < 1e-9
ALT = ("Four circles around the origin of the complex plane, with radii 0.61, 1, 1.61 and 2.61. Each carries ten points at "
       "multiples of 36 degrees. The points on the positive real axis are marked, and an arc shows one turn by 36 degrees "
       "from the golden ratio to the unit 1 + zeta.")


@figure("t2-unth-cm", size=(WIDE * 0.68, 3.4), alt=ALT)
def plot(c):
    c.axes(-3.0, 3.2, -2.8, 2.8, xlabel="", ylabel="", xticks=(), yticks=(), over=0.2, zero="")
    for l in LEVELS:
        c.circle((0, 0), PHI ** l, color="light", width=0.6)
    for u in UNITS.values():
        c.point((u.real, u.imag), color="ink", r=1.6)
    c.arc((0, 0), PHI, 0, 36, color="accent", width=1.2)
    names = ("", "1", r"\varphi", r"\varphi^2")  # the inner circle has no room for a label
    for l, w in zip(LEVELS, names):
        c.point((PHI ** l, 0), color="accent", r=2.2)
        if w:
            c.label((PHI ** l, 0), w, pos="above right", size="footnotesize", gap=3)
    p = 1 + Z
    c.point((p.real, p.imag), color="accent", r=2.2)
    c.label((p.real, p.imag), r"1 + \zeta_5", pos="above right", size="footnotesize", gap=5)
