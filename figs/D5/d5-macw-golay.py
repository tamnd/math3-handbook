"""D5, Chapter 10, fig:macw-golay. Gleason's theorem for the extended Golay code.

The coefficients of phi^3, of -42 xi and of their sum, for phi = x^8 + 14 x^4 y^4 + y^8 and xi = x^4 y^4 (x^4 - y^4)^4. With
x = 1 and z = y^4 the program multiplies the polynomials and checks that the sum has the weights of the extended Golay code.
"""

from mhb.figlib import FULL, figure


def times(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


PHI = [1, 14, 1]
CUBE = times(PHI, times(PHI, PHI))
XI = [0, 1, -4, 6, -4, 1, 0]
TERM = [-42 * x for x in XI]
SUM = [a + b for a, b in zip(CUBE, TERM)]
assert CUBE == [1, 42, 591, 2828, 591, 42, 1] and SUM == [1, 0, 759, 2576, 759, 0, 1]

ALT = ("Three bar charts over the weights 0, 4, 8, 12, 16, 20 and 24. The cube of phi: 1, 42, 591, 2828, 591, 42, 1. The term "
       "-42 xi: 0, -42, 168, -252, 168, -42, 0. The sum: 1, 0, 759, 2576, 759, 0, 1.")


@figure("d5-macw-golay", size=(FULL, 2.4), aspect="auto", panels=3, alt=ALT)
def golay(*cs):
    for c, vals, name in zip(cs, (CUBE, TERM, SUM), (r"$\varphi^3$", r"$-42\,\xi$", r"$\varphi^3 - 42\,\xi$")):
        c.segment((-0.6, 0), (6.6, 0), color="muted", width=0.6)
        for i, x in enumerate(vals):
            h = x / 2828
            if x:
                c.polygon([(i - 0.34, 0), (i + 0.34, 0), (i + 0.34, h), (i - 0.34, h)], color="accent", width=0.6, fill="accent")
            c.label((i, max(h, 0)), str(x), pos="above", size="scriptsize", gap=2)
            c.label((i, -0.12), str(4 * i), pos="below", size="scriptsize", color="muted", gap=2)
        c.caption = name
