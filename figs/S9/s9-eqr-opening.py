"""S9, Chapter 2, fig:eqr-opening. The puzzle of the chapter: jug A has squash and water in the ratio 2 : 3, jug B
in the ratio 3 : 5. Which drink tastes stronger? Each box is one cup; the squash is tinted and the water is white.
The text finds the answer: squash is 2/5 of jug A and 3/8 of jug B, and 2/5 > 3/8."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s9 import ratio_bars

A, B = (2, 3), (3, 5)


@figure("s9-eqr-opening", size=(FULL, 1.3), panels=2, ratios=(1, 1.3), share=True, alt="Jug A as bars of 2 cups of squash and 3 cups of water; jug B as bars of 3 cups of squash and 5 cups of water.")
def opening(a, b):
    for c, (sq, wa), name in ((a, A, "A"), (b, B, "B")):
        ratio_bars(c, [("squash", sq), ("water", wa)], unit=0.6, h=0.55, gap=0.3)
        c.caption = f"jug {name}: ${sq} : {wa}$"
    assert Fraction(A[0], sum(A)) > Fraction(B[0], sum(B))
