"""S15, Chapter 2, fig:surd-shifted.

The solutions 3 - sqrt(5) and 3 + sqrt(5) of (x - 3)^2 = 5 on the number line, each at the distance sqrt(5) from 3.
"""
import math

from mhb.figlib import FULL, figure, style

r = math.sqrt(5)
for x in (3 - r, 3 + r):
    assert math.isclose((x - 3) ** 2, 5)
U = 0.75


@figure("s15-surd-shifted", size=(FULL * 0.85, 1.0), alt="A number line from 0 to 6. The point 3 is marked, and two dots at 3 minus root 5 (about 0.76) and 3 plus root 5 (about 5.24). Braces show that each dot is root 5 away from 3.")
def shifted(c):
    c.segment((-0.3, 0), (6 * U + 0.35, 0), color="ink", width=style.AXIS, arrow="->")
    for k in range(7):
        c.tick((k * U, 0), (0, 1), length=5)
        c.label((k * U, 0), str(k), pos="below", size="scriptsize", gap=5, color="muted" if k != 3 else "ink")
    for x, t in ((3 - r, r"3 - \sqrt{5}"), (3 + r, r"3 + \sqrt{5}")):
        c.point((x * U, 0), color="accent", r=2.2)
        c.label((x * U, 0), t, pos="below", color="accent", size="footnotesize", gap=14)
    c.brace(((3 - r) * U, 0.12), (3 * U, 0.12), r"\sqrt{5}", size="footnotesize")
    c.brace((3 * U, 0.12), ((3 + r) * U, 0.12), r"\sqrt{5}", size="footnotesize")
