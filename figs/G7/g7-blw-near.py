"""G7, Chapter 9, fig:blw-near. The multiplicities of the infinitely near points of the curve y^2 z^3 = x^5.

At both singular points the curve has one branch v^a = u^b with coprime a < b. A blow-up gives v^a = u^(b - a), and the smaller
exponent is the multiplicity. The program computes the multiplicities in this way, and their sum of m(m - 1)/2.
"""

from mhb.figlib import figure, style, tint


def mults(a, b):
    a, b = sorted((a, b))
    return [a] + (mults(a, b - a) if a > 1 else [])


CHAINS = [("[0 : 1 : 0]", mults(3, 5)), ("[0 : 0 : 1]", mults(2, 5))]
assert [m for _, m in CHAINS] == [[3, 2, 1], [2, 2, 1]]
assert sum(m * (m - 1) // 2 for _, ms in CHAINS for m in ms) == 6 == (5 - 1) * (5 - 2) // 2

ALT = ("Two rows of three circles joined by lines. First row: the numbers 3, 2 and 1 in the circles, with 3, 1 and 0 above "
       "them. Second row: the numbers 2, 2 and 1, with 1, 1 and 0 above them. The rows start at the points [0 : 1 : 0] and "
       "[0 : 0 : 1].")


@figure("g7-blw-near", size=(4.2, 1.7), alt=ALT)
def near(c):
    r = 0.2
    for row, (name, ms) in enumerate(CHAINS):
        y = -1.15 * row
        c.label((-0.5, y), name, pos="left")
        for i, m in enumerate(ms):
            x = 1.5 * i
            if i:
                c.segment((x - 1.5 + r, y), (x - r, y), color="ink", width=style.VECTOR)
            c.circle((x, y), r, color="series1", fill=None if m == 1 else tint("series1", 0.85), width=style.VECTOR)
            c.label((x, y), str(m), pos="center")
            c.label((x, y + r), str(m * (m - 1) // 2), pos="above", color="series2", gap=3)
