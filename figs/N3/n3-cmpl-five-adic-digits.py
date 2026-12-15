"""N3, Chapter 3, fig:cmpl-five-adic-digits.

The 5-adic square root of -1 that starts with the digit 2, digit by digit. Row k shows x_k, the root of x^2 + 1
modulo 5^k, written in base 5 with the lowest digit on the right. Each row keeps the digits of the row above and adds
one new digit on the left, drawn shaded.

The method: the program runs the lifting step x_(k+1) = x_k + t 5^k with t = -c / (2 x_k) modulo 5, where
x_k^2 + 1 = 5^k c, and checks that 5^k divides x_k^2 + 1. The digits are 2, 1, 2, 1, 3, 4, lowest first.
"""

from mhb.figlib import FULL, figure

X = [2]
for k in range(1, 6):
    x = X[-1]
    c = (x * x + 1) // 5 ** k
    t = (-c * pow(2 * x, -1, 5)) % 5
    X.append(x + t * 5 ** k)
for k, x in enumerate(X, start=1):
    assert (x * x + 1) % 5 ** k == 0
assert X == [2, 7, 57, 182, 2057, 14557]


def digits(x, k):
    return [(x // 5 ** i) % 5 for i in range(k)]


assert digits(X[-1], 6) == [2, 1, 2, 1, 3, 4]
ALT = ("Six rows of boxes, aligned on the right. Row 1 holds the digit 2 and the value x_1 = 2. Row 2 holds the "
       "digits 1 2 and x_2 = 7. Row 3 holds 2 1 2 and x_3 = 57, row 4 holds 1 2 1 2 and 182, row 5 holds "
       "3 1 2 1 2 and 2057, and row 6 holds 4 3 1 2 1 2 and 14557. In each row the new leftmost digit is shaded.")


@figure("n3-cmpl-five-adic-digits", size=(FULL, 2.1), alt=ALT)
def digits_fig(c):
    c.view(-1.2, 11.0, -6.6, 0.6)
    w = 0.9
    for k, x in enumerate(X, start=1):
        y = -k
        ds = digits(x, k)
        for i, d in enumerate(ds):
            x0 = 6 - (i + 1) * w
            box = [(x0, y - 0.4), (x0 + w, y - 0.4), (x0 + w, y + 0.4), (x0, y + 0.4)]
            if i == k - 1:
                c.region(box)
            c.polygon(box, color="ink", width=0.5)
            c.label((x0 + w / 2, y), str(d), pos="center", size="footnotesize")
        c.label((-0.4, y), f"k = {k}", pos="center", size="footnotesize", math=False)
        c.label((6.4, y), f"x_{k} = {x}", pos="right", size="footnotesize")
    c.label((6 - w / 2, 0.15), "5^0", pos="center", size="scriptsize")
    c.label((6 - 3 * w / 2, 0.15), "5^1", pos="center", size="scriptsize")
    c.label((6 - 5 * w / 2, 0.15), "5^2", pos="center", size="scriptsize")
