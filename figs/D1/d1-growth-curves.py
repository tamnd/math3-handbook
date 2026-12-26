"""D1, Chapter 16, fig:growth-curves. The functions log2 n, n, n log2 n, n^2 and 2^n.

Panel (a) uses linear scales for n from 1 to 8, with the vertical axis cut at 70, so that 2^n leaves the picture near
n = 6.1. Panel (b) uses a logarithmic vertical scale for n from 2 to 40, with ticks at 1, 10^3, ..., 10^12. The method:
the program evaluates the five functions, checks the crossings 2^n < n^2 at n = 3 and 2^n > n^2 from n = 5 on, and
checks that 2^40 is about 1.1 * 10^12, so that it fits under the top of panel (b).
"""

import math

from mhb.figlib import FULL, figure, style

FUNCS = [
    (r"\log_2 n", lambda n: math.log2(n)),
    ("n", lambda n: n),
    (r"n \log_2 n", lambda n: n * math.log2(n)),
    ("n^2", lambda n: n * n),
    ("2^n", lambda n: 2.0 ** n),
]
YMAX = 70.0

assert 2 ** 3 < 3 ** 2 and 2 ** 4 == 4 ** 2
assert all(2 ** n > n * n for n in range(5, 41))
assert 1.0e12 < 2 ** 40 < 1.2e12

ALT = ("Two plots of five functions of n. Left, with linear scales for n from 1 to 8: the curves log2 n, n, n log2 n "
       "and n^2 rise more and more steeply, and 2^n lies above n^2 at n = 1 and below it at n = 3, and leaves the "
       "top of the picture near n = 6. Right, with a logarithmic vertical scale for n up to 40: 2^n is a straight "
       "line that rises to 10^12, far above n^2, which stays below 2000.")


def sample(f, a, b, ymax=None, k=200):
    pts = []
    for i in range(k + 1):
        n = a + (b - a) * i / k
        y = f(n)
        if ymax is not None and y > ymax:
            break
        pts.append((n, y))
    return pts


@figure("d1-growth-curves", size=(FULL, 2.2), panels=2, aspect="auto", share=False, alt=ALT)
def growth(left, right):
    left.axes(0, 10.2, 0, YMAX, xlabel="n", ylabel="", xticks=[1, 2, 3, 4, 5, 6, 7, 8],
              yticks=[10, 20, 30, 40, 50, 60])
    for name, f in FUNCS:
        hot = name == "2^n"
        pts = sample(f, 1, 8, ymax=YMAX)
        left.curve(pts, color="accent" if hot else "ink", width=style.CURVE if hot else style.VECTOR)
        end = pts[-1]
        left.label(end, name, pos="above" if hot or name == "n^2" else "right", size="footnotesize",
                   color="accent" if hot else "ink")
    left.caption = "linear scale"

    right.axes(0, 51, 0, 13, xlabel="n", ylabel="", xticks=[10, 20, 30, 40], yticks=[0, 3, 6, 9, 12],
               yticklabels=["1", "10^3", "10^6", "10^9", "10^{12}"], zero="")
    for name, f in FUNCS:
        hot = name == "2^n"
        pts = [(n, math.log10(f(n))) for n, _ in sample(f, 2, 40)]
        right.curve(pts, color="accent" if hot else "ink", width=style.CURVE if hot else style.VECTOR)
        right.label(pts[-1], name, pos="above" if hot else "right", size="footnotesize",
                    color="accent" if hot else "ink")
    right.caption = "logarithmic vertical scale"
