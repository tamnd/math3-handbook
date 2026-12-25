"""N13, Chapter 4, fig:hcz-cancellation. The Hilbert transform of a function with integral 0.

b is 1 on [-1, 0) and -1 on [0, 1). Then Hb(x) = (1/pi) log |(x^2 - 1)/x^2| and H|b|(x) = (1/pi) log |(x + 1)/(x - 1)|. For
large x these are near -1/(pi x^2) and 2/(pi x).
"""

import math

from mhb.figlib import FULL, figure


def hb(x):
    return math.log(abs((x * x - 1) / (x * x))) / math.pi


def habs(x):
    return math.log(abs((x + 1) / (x - 1))) / math.pi


def pv(f, x, n=200000):
    """The integral of f(y)/(pi (x - y)) over [-1, 1] by midpoints that are symmetric about x, for x outside [-1, 1]."""
    return sum(f(-1 + (2 * k + 1) / n) / (x + 1 - (2 * k + 1) / n) for k in range(n)) * 2 / n / math.pi


for x in (1.5, 3.0):
    assert abs(pv(lambda y: 1 if y < 0 else -1, x) - hb(x)) < 1e-6 and abs(pv(lambda y: 1, x) - habs(x)) < 1e-6
assert abs(hb(100) * math.pi * 1e4 + 1) < 1e-3 and abs(habs(100) * math.pi * 50 - 1) < 1e-3

ALT = ("Two panels. Left: a function that is 1 on (-1, 0), -1 on (0, 1) and 0 outside, and its Hilbert transform, "
       "which goes to plus infinity at 0 and to minus infinity at -1 and 1 and is close to 0 far away. Right: two "
       "falling lines with logarithmic scales. The one for b falls twice as steeply as the one for the block.")

L = 2.0


def pieces(y0, y1):
    """Hb on [-3, 3], cut to the values between y0 and y1."""
    out, now = [], []
    for k in range(-3000, 3001):
        x = k / 1000 + 5e-5
        y = hb(x)
        if y0 <= y <= y1:
            now.append((x, y))
        elif now:
            out.append(now)
            now = []
    return out + [now]


@figure("n13-hcz-cancellation", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", ratios=(1, 1), alt=ALT)
def cancellation(left, right):
    left.axes(-3, 3, -1.6, 1.8, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[-1, 1], over=0.2, zero="",
              bare=("x-2", "x-1", "x1", "x2", "y1"))
    for x in (-2, -1, 1, 2):
        left.label((x, 0), str(x), pos="above left" if x == -1 else "above right" if x == 1 else "above", size="footnotesize",
                   gap=2.5)
    for p in pieces(-1.6, 1.8):
        left.curve(p[::8] + [p[-1]], color="series1", width=1.2)
    for a, b, y in ((-3, -1, 0), (-1, 0, 1), (0, 1, -1), (1, 3, 0)):
        left.segment((a, y), (b, y), color="series2", width=1.5)
    left.label((-0.75, 1), "b", pos="above", color="series2", size="footnotesize")
    left.label((0.32, 0.9), "Hb", pos="right", color="series1", size="footnotesize")
    left.caption = r"$b$ and $Hb$"
    right.axes(0, L, -5, 0, xlabel="x", ylabel="", xticks=[0, 1, 2], xticklabels=["1", "10", "100"], yticks=[-4, -2, 0],
               yticklabels=["10^{-4}", "10^{-2}", "1"], over=0.12, origin=(0, -5), zero="")
    for f, col, dash in ((hb, "series1", "solid"), (habs, "series3", "dashed")):
        pts = [(t, math.log10(abs(f(10 ** t)))) for t in [0.02 + (L - 0.02) * k / 150 for k in range(151)]]
        right.curve([p for p in pts if p[1] <= 0], color=col, width=1.2, dash=dash)
    right.label((1.1, math.log10(habs(10 ** 1.1))), r"|H|b||", pos="above right", color="series3", size="footnotesize")
    right.label((1.1, math.log10(-hb(10 ** 1.1))), r"|Hb|", pos="below left", color="series1", size="footnotesize")
    right.caption = r"$|Hb|$ and $|H|b||$ for $x > 1$"
