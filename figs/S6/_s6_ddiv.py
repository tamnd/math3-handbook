"""Helpers for the figures of S6, Chapters 6 and 7 (dividing decimals, repeating decimals). The name starts with _, so
it is not a figure.

long_steps() works out a long division digit by digit, and long_division() draws it in the layout of S4: the divisor
on the left of a bracket, the dividend under the bar, the quotient over it, and each product and remainder in the
columns of the digits. pieces() draws base ten pieces for decimals: a large square for one, a long rod for a tenth.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, SHADE, THIN, rect  # noqa: E402


def long_steps(dividend: str, divisor: int):
    """The long division of the decimal string `dividend` (such as '7.00') by the whole number `divisor`.

    Gives back (digits, ones, quotient, rows, last): digits of the dividend, the index of its ones digit, the quotient
    digit over each column (None for no digit), and the rows under the dividend as (text, last column, underline).
    last is the remainder at the end."""
    assert divisor > 0
    whole, _, frac = dividend.partition(".")
    digits = [int(ch) for ch in whole + frac]
    ones = len(whole) - 1
    quotient = [None] * len(digits)
    rows = []
    cur, started, pending = 0, False, False
    for j, d in enumerate(digits):
        cur = cur * 10 + d
        q = cur // divisor
        if q > 0 or started or j >= ones:
            quotient[j] = q
        if q > 0:
            started = True
            if pending:
                rows.append((str(cur), j, False))
            rows.append((str(q * divisor), j, True))
            cur -= q * divisor
            pending = True
    if pending:
        rows.append((str(cur), len(digits) - 1, False))
    return digits, ones, quotient, rows, cur


def long_division(c, dividend: str, divisor: int, at=(0.0, 0.0), cw=0.42, rh=0.5, size="large", mark=(),
                  mark_color="accent"):
    """Draw the long division of `dividend` by `divisor`; the top left of the dividend row is at `at`. Rows whose
    index is in `mark` are written in `mark_color`. Gives back the quotient as a string with its point."""
    digits, ones, quotient, rows, _ = long_steps(dividend, divisor)
    x0, y0 = at
    gap = 0.16

    def X(j):
        return x0 + j * cw + (gap if j > ones else 0.0) + cw / 2

    n = len(digits)
    xr = X(n - 1) + cw / 2 + 0.1
    xl = x0 - 0.05
    # dividend, bar and bracket
    for j, d in enumerate(digits):
        c.label((X(j), y0 - rh / 2), str(d), pos="center", size=size)
    has_point = ones < n - 1
    if has_point:
        c.circle((X(ones) + cw / 2 + gap / 2, y0 - rh / 2 - 0.13), 0.028, color="ink", width=0.4, fill="ink")
    c.segment((xl, y0), (xr, y0), color="ink", width=0.9)
    c.path([(xl, y0), (xl - 0.06, y0 - rh * 0.5), (xl - 0.12, y0 - rh)], color="ink", width=0.9)
    c.label((xl - 0.2, y0 - rh / 2), str(divisor), pos="left", size=size, gap=1.0)
    # quotient
    for j, q in enumerate(quotient):
        if q is not None:
            c.label((X(j), y0 + rh / 2), str(q), pos="center", size=size)
    if has_point:
        c.circle((X(ones) + cw / 2 + gap / 2, y0 + rh / 2 - 0.13), 0.028, color="ink", width=0.4, fill="ink")
    # rows
    for i, (text, last, under) in enumerate(rows):
        y = y0 - rh * (i + 1.5)
        col = mark_color if i in mark else "ink"
        for k, ch in enumerate(reversed(text)):
            c.label((X(last - k), y), ch, pos="center", size=size, color=col)
        if under:
            first = last - len(text) + 1
            c.segment((X(first) - cw / 2 - 0.05, y - rh / 2 + 0.04), (X(last) + cw / 2 + 0.05, y - rh / 2 + 0.04),
                      color="ink", width=0.6)
    q = "".join("" if v is None else str(v) for v in quotient[: ones + 1])
    q += ("." + "".join(str(v) for v in quotient[ones + 1:])) if has_point else ""
    return q


def pieces(c, ones=0, tenths=0, at=(0.0, 0.0), u=0.8, gap=0.12, cut=()):
    """Base ten pieces for a decimal: `ones` squares of side u (a one), then `tenths` rods of width u/10 and height
    u (a tenth). The ones in `cut` (indices) are drawn cut into 10 rods. Gives back the x after the last piece."""
    x, y = at
    for i in range(ones):
        rect(c, x, y, x + u, y + u, fill=SHADE, width=0.8)
        if i in set(cut):
            for k in range(1, 10):
                c.segment((x + k * u / 10, y), (x + k * u / 10, y + u), color="ink", width=THIN)
        x += u + gap
    for _ in range(tenths):
        rect(c, x, y, x + u / 10, y + u, fill=LIGHT, width=0.6)
        x += u / 10 + gap / 2
    return x
