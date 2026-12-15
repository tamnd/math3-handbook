"""S15, Chapter 2, fig:surd-line.

The surds sqrt(2), sqrt(3), sqrt(5), 2 sqrt(2) = sqrt(8), sqrt(10) and 2 sqrt(3) = sqrt(12) on the number line from 0
to 4, each between two whole numbers.
"""
import math

from mhb.figlib import FULL, figure, style

PTS = [(r"\sqrt{2}", 2), (r"\sqrt{3}", 3), (r"\sqrt{5}", 5), (r"2\sqrt{2}", 8), (r"\sqrt{10}", 10), (r"2\sqrt{3}", 12)]
for _, n in PTS:
    r = math.sqrt(n)
    assert math.floor(r) ** 2 < n < math.ceil(r) ** 2
assert math.isclose(2 * math.sqrt(2), math.sqrt(8)) and math.isclose(2 * math.sqrt(3), math.sqrt(12))
U = 1.25


@figure("s15-surd-line", size=(FULL, 0.95), alt="A number line from 0 to 4 with dots at root 2 (1.41), root 3 (1.73), root 5 (2.24), 2 root 2 (2.83), root 10 (3.16) and 2 root 3 (3.46).")
def line(c):
    c.segment((-0.3, 0), (4 * U + 0.35, 0), color="ink", width=style.AXIS, arrow="->")
    for k in range(5):
        c.tick((k * U, 0), (0, 1), length=5)
        c.label((k * U, 0), str(k), pos="below", size="footnotesize", gap=16)
    for i, (t, n) in enumerate(PTS):
        x = math.sqrt(n) * U
        c.point((x, 0), color="accent", r=2.0)
        c.label((x, 0), t, pos="above", color="accent", size="footnotesize", gap=4)
        c.label((x, 0), f"{math.sqrt(n):.2f}", pos="below", color="muted", size="scriptsize", gap=5)
