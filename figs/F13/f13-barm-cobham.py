"""F13, Chapter 9, fig:barm-cobham. Recursion on the digits of z = 99: down the chain of halves and up again.
"""

from mhb.figlib import FULL, figure, tint

CHAIN = [99]
while CHAIN[-1]:
    CHAIN.append(CHAIN[-1] // 2)
assert CHAIN == [99, 49, 24, 12, 6, 3, 1, 0] and len(CHAIN) - 1 == (99).bit_length() == 7

HI = 3.0
ALT = ("Two columns with eight rows. The left column has the numbers 99, 49, 24, 12, 6, 3, 1 and 0 from the top down, each with its binary "
       "digits, from 1100011 down to no digit. Arrows go down from each number to the next, and beside each arrow stands the digit that is "
       "removed: 1, 1, 0, 0, 0, 1, 1. An arrow leads from 0 to the lowest box of the right column, which has f of 0 equal to g. Arrows go up in the "
       "right column to f of 99, and each box says that the value comes from h with the value of the box below.")


@figure("f13-barm-cobham", size=(FULL, HI), alt=ALT)
def cobham(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    ys = [H - 0.75 - 0.89 * i for i in range(8)]
    zx, dx, fx, fw = 3.6, 1.0, 9.6, 1.75
    c.text((2.55, H - 0.18), "the digits of $z$", size="footnotesize", color="muted")
    c.text((fx, H - 0.18), "the values", size="footnotesize", color="muted")
    for i, (z, y) in enumerate(zip(CHAIN, ys)):
        c.label((zx, y), str(z), pos="center")
        if z:
            c.label((dx, y), rf"\mathtt{{{z:b}}}", pos="right", size="small", gap=0, color="muted")
        else:
            c.text((dx, y), "no digit", pos="right", size="footnotesize", gap=0, color="muted")
        c.rounded_rect(fx - fw, y - 0.27, fx + fw, y + 0.27, 0.08, width=0.7, color="ink", fill=tint("accent", 0.88))
        t = rf"f({z}) = h({z}, f({CHAIN[i + 1]}))" if z else "f(0) = g"
        c.label((fx, y), t, pos="center", size="small")
        if z:
            c.arrow((zx, y - 0.24), (zx, ys[i + 1] + 0.24), width=0.8)
            c.text((zx + 0.2, (y + ys[i + 1]) / 2), f"remove {z % 2}", pos="right", size="footnotesize", gap=0, color="muted")
            c.arrow((fx, ys[i + 1] + 0.29), (fx, y - 0.29), width=1.1, color="accent")
    c.arrow((zx + 0.3, ys[-1]), (fx - fw - 0.08, ys[-1]), width=0.8)
