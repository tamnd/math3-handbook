"""N10, Chapter 4, fig:sst-expanding. An expanding circle map and its computed conjugacy to the doubling map.

The lift F(x) = 2x + 0.12 sin(2 pi x) of fig:orb-lift has F(0) = 0, F(1) = 2 and F' >= 2 - 0.24 pi > 1, and F(1/2) = 1.
The program computes the conjugacy h with h(f(x)) = 2 h(x) mod 1 of thm:sst-expanding in two ways: by the binary
digits of alg:sst-circle-conjugacy (digit k is 1 when f^k(x) lies in [1/2, 1)), and as the limit of F^n(x)/2^n. It
checks that the two agree to 1e-12, that h is strictly increasing on a grid of 2001 points, that h(f(x)) = 2 h(x)
mod 1, and that h(1 - x) = 1 - h(x). Panel (a) draws h with the diagonal, panel (b) the difference h(x) - x, whose
largest value 0.0635 the text quotes.
"""

import math

from mhb.figlib import FULL, figure, style


def F(x):
    return 2 * x + 0.12 * math.sin(2 * math.pi * x)


def f(x):
    y = F(x)
    return y - math.floor(y)


def h_digits(x, n=50):
    y, s, w = x, 0.0, 0.5
    for _ in range(n):
        if y >= 0.5:
            s += w
        y = f(y)
        w /= 2
    return s


def h_limit(x, n=40):
    y = x
    for _ in range(n):
        y = F(y)
    return y / 2 ** n


assert F(0) == 0 and abs(F(1) - 2) < 1e-15 and abs(F(0.5) - 1) < 1e-15
assert 2 - 0.24 * math.pi > 1
XS = [k / 2000 for k in range(2001)]
H = [h_digits(x) if x < 1 else 1.0 for x in XS]
for x, hx in zip(XS[:-1], H[:-1]):
    assert abs(hx - h_limit(x)) < 1e-12
    assert abs(h_digits(1 - x) - (1 - hx)) < 1e-12 or x == 0
    d = h_digits(f(x)) - (2 * hx - math.floor(2 * hx))
    assert min(abs(d), abs(abs(d) - 1)) < 1e-12
assert all(b > a for a, b in zip(H, H[1:]))
D = [hx - x for x, hx in zip(XS, H)]
assert abs(max(D) - 0.0635) < 5e-4 and abs(min(D) + 0.0635) < 5e-4

ALT = ("Two panels. On the left, the graph of the conjugacy h on the unit interval, an increasing curve from (0, 0) "
       "to (1, 1) that wiggles slightly around the grey diagonal. On the right, the difference h(x) minus x, a "
       "rough wave, mostly positive on the first half of the interval and mostly negative on the second, with "
       "extremes of about plus and minus 0.063.")


@figure("n10-sst-expanding", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def expanding(a, b):
    a.axes(0, 1.05, 0, 1.05, xticks=[0.5, 1], yticks=[0.5, 1], over=0.08)
    a.segment((0, 0), (1, 1), color="muted", width=style.CONSTR, dash="dashed")
    a.path(list(zip(XS, H))[::4], color="accent", width=style.CURVE)
    a.caption = r"the conjugacy $h$"
    b.axes(0, 1.05, -0.08, 0.08, xticks=[0.5, 1], yticks=[-0.05, 0, 0.05], over=0.01, origin=(0, -0.08))
    b.segment((0, 0), (1.05, 0), color="muted", width=style.CONSTR, dash="dashed")
    b.path(list(zip(XS, D))[::2], color="accent", width=style.CURVE)
    b.caption = r"$h(x) - x$"
