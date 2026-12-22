"""A9, Chapter 2, fig:sltw-c-values. The scalar m(m + 2)/2 of c on V(m), for m = 0, ..., 7."""

from fractions import Fraction

from mhb.figlib import FULL, figure

VALUES = []
for m in range(8):
    s = {Fraction((i + 1) * (m - i) + i * (m - i + 1)) + Fraction((m - 2 * i) ** 2, 2) for i in range(m + 1)}
    assert s == {Fraction(m * (m + 2), 2)}      # c is the same scalar on every v_i
    VALUES.append(s.pop())
assert VALUES == [0, Fraction(3, 2), 4, Fraction(15, 2), 12, Fraction(35, 2), 24, Fraction(63, 2)]

DX, SY = 0.85, 0.075
ALT = "A bar over each m from 0 to 7 with the value of c on V(m): 0, 3/2, 4, 15/2, 12, 35/2, 24 and 63/2."


@figure("a9-sltw-c-values", size=(FULL, 2.2), alt=ALT)
def values(c):
    c.segment((-0.5 * DX, 0), (7.5 * DX, 0), color="muted", width=0.5)
    for m, v in enumerate(VALUES):
        x, y = m * DX, float(v) * SY
        if v:
            c.segment((x, 0), (x, y), color="accent", width=1.6)
        c.point((x, y), color="accent", r=2.0)
        text = str(v) if v.denominator == 1 else rf"\tfrac{{{v.numerator}}}{{{v.denominator}}}"
        c.label((x, y + 0.06), text, pos="above", size="footnotesize")
        c.label((x, -0.22), str(m), pos="center", size="footnotesize")
    c.label((8.1 * DX, -0.22), "m", pos="center", size="footnotesize")
