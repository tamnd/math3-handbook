"""S18, Chapter 8, fig:logl-bridge (01-logl-product.md).

Two lines. Below, the exponents 3, 5 and 3 + 5 = 8 on a number line. Above, the numbers 2^3 = 8, 2^5 = 32 and
2^8 = 256 at the same places. Up arrows (the powers of 2) and down arrows (the logarithms to the base 2) join them.
"""
from mhb.figlib import FULL, figure

PAIRS = [(3, 8), (5, 32), (8, 256)]
assert all(2 ** e == v for e, v in PAIRS) and 3 + 5 == 8 and 8 * 32 == 256
TOP = 2.0


@figure("s18-logl-bridge", size=(FULL * 0.9, 1.7), aspect="auto", alt="Below, a number line from 0 to 9 with the exponents 3, 5 and 8 marked; the words 3 + 5 = 8. Above, a line with the numbers 8, 32 and 256 at the same places; the words 8 times 32 = 256. At each place an arrow goes up, labelled 2 to the x, and an arrow goes down, labelled log base 2.")
def fig(c):
    c.number_line(0, 9, step=1, y=0, labels=True)
    c.segment((-0.4, TOP), (9.4, TOP), color="muted", width=0.6)
    for e, v in PAIRS:
        c.point((e, 0), color="series1")
        c.point((e, TOP), str(v), pos="above", color="series2")
        c.arrow((e - 0.12, 0.25), (e - 0.12, TOP - 0.25), color="series2")
        c.arrow((e + 0.12, TOP - 0.25), (e + 0.12, 0.25), color="series1")
    c.label((3 - 0.12, TOP / 2), r"2^x", pos="left", color="series2", size="footnotesize")
    c.label((3 + 0.12, TOP / 2), r"\log_2", pos="right", color="series1", size="footnotesize")
    c.text((0.2, TOP + 0.45), "multiply: $8 \\cdot 32 = 256$", pos="right", size="footnotesize")
    c.text((0.2, -0.75), "add: $3 + 5 = 8$", pos="right", size="footnotesize")
