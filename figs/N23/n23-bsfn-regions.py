"""N23, Chapter 9, fig:bsfn-regions. The regions of the plane of x and n in which the three methods for J_n(x) work."""

import math

from mhb.figlib import FULL, figure, tint

TOL = 1e-14
UNIT = 2.0**-53


def series_ok(n, x):
    """The rounding error of the largest term of the power series is at most TOL."""
    big = max((n + 2 * m) * math.log(x / 2) - math.lgamma(m + 1) - math.lgamma(n + m + 1) for m in range(200))
    return big + math.log(UNIT) <= math.log(TOL)


def hankel_ok(n, x):
    """Some number of terms has a bound at most TOL, and the largest term before it a rounding error at most TOL."""
    c = math.sqrt(2 / (math.pi * x))
    a, big, k = 1.0, 1.0, 1
    while k <= 2 * x + n:
        a *= abs(4 * n * n - (2 * k - 1) ** 2) / (8 * k * x)
        if k >= n - 0.5 and c * a <= TOL:
            return True
        big = max(big, a)
        if c * big * UNIT > TOL:
            return False
        k += 1
    return False


def border(ok, lo, hi):
    """The number between lo and hi at which ok changes its value."""
    left = ok(lo)
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ok(mid) == left else (lo, mid)
    return lo


NS = list(range(41))
SERIES = [border(lambda x, n=n: series_ok(n, x), 0.5, 60) for n in NS]
HANKEL = [border(lambda x, n=n: hankel_ok(n, x), 2, 200) for n in NS]
assert abs(SERIES[0] - 7.65) < 0.1 and abs(HANKEL[0] - 14.35) < 0.1
assert all(s < h for s, h in zip(SERIES, HANKEL))

ALT = ("The plane with x from 0 to 60 to the right and n from 0 to 40 upward. The region of the series is on the left; its border "
       "goes from x = 7.7 at n = 0 to about 32 at n = 40. The region of Hankel's expansion is on the right; its border starts at "
       "x = 14.4 and runs to x = 60 at n = 33. Between them is the region of the recurrence, narrowest near n = 17 and wide at "
       "the top. A dashed line shows n = x.")


@figure("n23-bsfn-regions", size=(FULL * 0.85, 3.0), aspect="auto", alt=ALT)
def regions(c):
    left = [(s, n) for s, n in zip(SERIES, NS)]
    right = [(min(h, 60), n) for h, n in zip(HANKEL, NS)]
    top = next(n for h, n in zip(HANKEL, NS) if h > 60)
    h0, h1 = HANKEL[top - 1], HANKEL[top]
    cut = (60, top - 1 + (60 - h0) / (h1 - h0))
    right = right[:top] + [cut]
    c.path([(0, 0)] + left + [(0, 40)], closed=True, fill=tint("series1", 0.8), color="series1", width=0.8)
    c.path(right + [(60, 0)], closed=True, fill=tint("series2", 0.8), color="series2", width=0.8)
    c.axes(0, 60, 0, 40, xlabel="x", ylabel="n", xticks=[10, 20, 30, 40, 50, 60], yticks=[10, 20, 30, 40], over=0.12, zero="0", origin=(0, 0))
    c.path([(0, 0), (40, 40)], color="ink", width=0.8, dash="dashed")
    c.label((9, 29), r"\text{series}", size="footnotesize", color="series1")
    c.label((47, 10), r"\text{Hankel}", size="footnotesize", color="series2")
    c.label((45, 34), r"\text{recurrence}", size="footnotesize")
    c.label((40, 40), "n = x", pos="right", size="footnotesize")
