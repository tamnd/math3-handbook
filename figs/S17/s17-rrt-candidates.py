"""S17, Chapter 9, fig:rrt-candidates (02-rrt-theorem.md).

For 2x^3 + 3x^2 - 8x + 3 the numerator p of a root p/q in lowest terms divides 3 and the denominator q divides 2.
Row q = 1 holds +-1, +-3; row q = 2 holds +-1/2, +-3/2. The roots 1, -3 and 1/2 are filled.
"""
from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure

f = lambda x: 2 * x**3 + 3 * x**2 - 8 * x + 3
rows = {1: [Fr(s * a) for s in (1, -1) for a in (1, 3)], 2: [Fr(s * a, 2) for s in (1, -1) for a in (1, 3)]}
found = {v for vs in rows.values() for v in vs if f(v) == 0}
assert found == {1, -3, Fr(1, 2)}
TEX = {Fr(1): "1", Fr(-1): "-1", Fr(3): "3", Fr(-3): "-3", Fr(1, 2): "\\tfrac{1}{2}", Fr(-1, 2): "-\\tfrac{1}{2}",
       Fr(3, 2): "\\tfrac{3}{2}", Fr(-3, 2): "-\\tfrac{3}{2}"}


@figure("s17-rrt-candidates", size=(WIDE, 1.15), aspect="auto", alt="Two number lines from minus 3 to 3. The upper line, for denominator 1, marks minus 3, minus 1, 1 and 3. The lower line, for denominator 2, marks minus three halves, minus one half, one half and three halves. The roots minus 3, 1 and one half are filled; the other marks are hollow.")
def table(c):
    for q, y in ((1, 1.0), (2, 0.0)):
        c.segment((-3.6, y), (3.6, y), color="ink", width=0.6)
        c.label((-3.7, y), f"q = {q}", pos="left", size="footnotesize")
        c.tick((0, y), (0, 1))
        for v in rows[q]:
            hit = v in found
            c.point((float(v), y), color="series1" if hit else "ink", hollow=not hit, r=2.4)
            c.label((float(v), y), TEX[v], pos="below", size="footnotesize", gap=4,
                    color="series1" if hit else "ink")
