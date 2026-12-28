"""F13, Chapter 9, fig:barm-opening. The lengths in binary of four numbers made from x = 99, as bars.
"""

from mhb.figlib import FULL, figure, tint

X = 99
NUMBERS = [("x", X), (r"x \cdot x", X * X), (r"x \mathbin{\#} x", 2 ** (X.bit_length() ** 2)), ("2^x", 2 ** X)]
LENGTHS = [v.bit_length() for _, v in NUMBERS]
assert LENGTHS == [7, 14, 50, 100]

HI = 1.85
ALT = ("Four horizontal bars, one below the other, that all begin at the same vertical line. From the top down they belong to x, to x times "
       "x, to x smash x and to two to the power x. At the right end of each bar stands its length: 7, 14, 50 and 100 digits. The first three "
       "bars are pale. The last bar is dark and twice as long as the third one.")


@figure("f13-barm-opening", size=(FULL, HI), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, unit = 1.7, (W - 1.7 - 2.1) / 100
    for i, ((name, _), n) in enumerate(zip(NUMBERS, LENGTHS)):
        y = H - 0.55 - 1.08 * i
        last = i == 3
        c.polygon([(x0, y - 0.27), (x0 + n * unit, y - 0.27), (x0 + n * unit, y + 0.27), (x0, y + 0.27)], width=0.7,
                  color="accent", fill="accent" if last else tint("accent", 0.8))
        c.label((x0 - 0.2, y), name, pos="left", gap=0)
        c.text((x0 + n * unit + 0.15, y), f"{n} digits", pos="right", size="small", gap=0)
    c.segment((x0, 0.1), (x0, H - 0.05), width=0.5)
