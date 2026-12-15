"""S9, Chapter 1, fig:rat-paint. Green paint from 2 parts of blue and 3 parts of yellow. (a) The bars: a
part-to-part ratio 2 : 3, and 5 parts in all. (b) The same paint as a strip of 5 equal parts: blue is 2/5 of the
whole and yellow is 3/5."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from mhb.figlib import school as s
from _s9 import ratio_bars

BLUE, YELLOW = 2, 3


@figure("s9-rat-paint", size=(FULL, 1.35), panels=2, share=True, alt="Bars of 2 boxes for blue and 3 boxes for yellow with a brace for 5 parts in all, and a strip of 5 parts with 2 shaded.")
def paint(a, b):
    whole = BLUE + YELLOW
    ratio_bars(a, [("blue", BLUE), ("yellow", YELLOW)], unit=0.8, whole=f"{whole}\\ \\text{{parts}}")
    a.caption = r"blue to yellow: $2 : 3$"
    s.fraction_strip(b, whole, BLUE, at=(0, -0.3), length=4.6, h=0.62)
    b.brace((0, 0.42), (BLUE * 4.6 / whole, 0.42), "blue", math=False, size="small")
    assert Fraction(BLUE, whole) == Fraction(2, 5)
    b.caption = r"blue is $\tfrac{2}{5}$ of the paint"
