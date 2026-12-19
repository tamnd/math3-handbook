"""S15, Chapter 1, fig:exp-sci-line.

The number line from 0 to 10^5 = 100 000 in steps of 10^4. The numbers a * 10^4 with 1 <= a < 10 form the shaded
stretch from 10^4 to 10^5, and the point 3.2 * 10^4 = 32 000 is the accent.
"""
from mhb.figlib import FULL, figure, style

A = 3.2
assert A * 10 ** 4 == 32000 and 10 ** 4 <= A * 10 ** 4 < 10 ** 5
U = 0.48


@figure("s15-exp-sci-line", size=(FULL, 1.2), alt="A number line from 0 to 100 000 with ticks every 10 000. The stretch from 10 000 to 100 000 is shaded, and a dot marks 32 000.")
def sci_line(c):
    c.region([(1 * U, -0.05), (10 * U, -0.05), (10 * U, 0.05), (1 * U, 0.05)], color="accent", k=0.6)
    c.segment((-0.2, 0), (10 * U + 0.4, 0), color="ink", width=style.AXIS, arrow="->")
    for k in range(11):
        c.tick((k * U, 0), (0, 1), length=4)
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=6)
    c.label((1 * U, 0), "10^4", pos="below", size="footnotesize", gap=6)
    c.label((10 * U, 0), "10^5", pos="below", size="footnotesize", gap=6)
    for k in range(2, 10):
        c.label((k * U, 0), f"{k}", pos="below", size="scriptsize", gap=6, color="muted")
    c.point((A * U, 0), color="accent", r=2.4)
    c.label((A * U, 0), r"3.2 \times 10^4", pos="above", color="accent", gap=7)
    c.brace((10 * U, -0.55), (1 * U, -0.55), r"a \times 10^4,\ 1 \le a < 10", size="footnotesize")
