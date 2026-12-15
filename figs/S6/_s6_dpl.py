"""Helpers for the figures of S6, Chapters 2 and 3 (decimal places, comparing and rounding). Not a figure.

chart_digits() splits a decimal into the digits of a place value chart, shift_chart() draws a chart whose rows are
joined by arrows (the digits move, the point stays), and block() draws a base ten block in an oblique view, with the
big cube as the whole.
"""

from __future__ import annotations

from fractions import Fraction as F

from _s6 import LIGHT, THIN, dec, place_chart, rect

HEADS = ["thousands", "hundreds", "tens", "ones", "tenths", "hundredths", "thousandths"]


def chart_digits(v, left=3, right=3, zeros=True):
    """The digits of the decimal v in `left` places before the point and `right` places after it, as strings. Empty
    strings stand before the first digit on the left and after the last digit on the right. With zeros=True, a 0 in
    the ones place is written (0.45 has the digit 0 in the ones)."""
    s = dec(v)
    whole, _, frac = s.partition(".")
    assert len(whole) <= left and len(frac) <= right, s
    lead = [""] * (left - len(whole)) + list(whole)
    if not zeros and whole == "0":
        lead[-1] = ""
    tail = list(frac) + [""] * (right - len(frac))
    return lead + tail


def shift_chart(c, values, left=3, right=3, cw=1.35, ch=0.62, labels=None, head_size="footnotesize"):
    """A place value chart with one row for each value. Between two rows, an arrow joins each digit of the upper row
    to the same digit in the lower row; the shift is computed from the ratio of the two values (a power of ten).
    labels[i] is written on the right, between row i and row i + 1. Gives back the x of the column borders."""
    heads = HEADS[4 - left:4 + right]
    assert len(heads) == left + right
    rows = [chart_digits(v, left, right) for v in values]
    xs = place_chart(c, heads, rows, cw=cw, ch=ch, point_after=left - 1, head_size=head_size)
    n = len(rows)
    top = (n + 1) * ch
    for r in range(n - 1):
        q = F(values[r + 1]) / F(values[r])
        k = 0
        while q > 1:
            assert q.numerator % 10 == 0 or q == 1
            q /= 10
            k += 1
        while q < 1:
            q *= 10
            k -= 1
        assert q == 1, "the rows must differ by a power of ten"
        y_up = top - (r + 2) * ch + 0.14
        y_dn = top - (r + 2) * ch - 0.14
        first = min(j for j, d in enumerate(rows[r]) if d not in ("", "0"))
        for j, d in enumerate(rows[r]):
            if d == "" or (d == "0" and j < first):
                continue
            j2 = j - k
            assert rows[r + 1][j2] == d, (values[r], values[r + 1], j, d)
            x1 = (xs[j] + xs[j + 1]) / 2
            x2 = (xs[j2] + xs[j2 + 1]) / 2
            c.path([(x1, y_up), (x2, y_dn)], color="accent", width=0.9, arrow="->")
        if labels:
            c.label((xs[-1] + 0.15, top - (r + 2) * ch), labels[r], pos="right", color="accent")
    return xs


def block(c, x, y, w, h, d, grid=(10, 10, 10), k=0.45, front=LIGHT, top="white", side=None, width=0.8):
    """A box in an oblique view: the front face is w by h at (x, y), the depth d goes up and to the right at 45
    degrees, shortened by k. grid = (nx, ny, nz) thin lines on the faces (cells along the width, height, depth)."""
    from _s6 import SHADE

    side = side or SHADE
    ox, oy = d * k * 0.7071, d * k * 0.7071
    nx, ny, nz = grid
    c.polygon([(x, y + h), (x + w, y + h), (x + w + ox, y + h + oy), (x + ox, y + h + oy)], fill=top, color="ink",
              width=width)
    c.polygon([(x + w, y), (x + w + ox, y + oy), (x + w + ox, y + h + oy), (x + w, y + h)], fill=side, color="ink",
              width=width)
    rect(c, x, y, x + w, y + h, fill=front, width=width)
    for i in range(1, nx):
        xi = x + w * i / nx
        c.segment((xi, y), (xi, y + h), width=THIN * 0.7)
        c.segment((xi, y + h), (xi + ox, y + h + oy), width=THIN * 0.7)
    for j in range(1, ny):
        yj = y + h * j / ny
        c.segment((x, yj), (x + w, yj), width=THIN * 0.7)
        c.segment((x + w, yj), (x + w + ox, yj + oy), width=THIN * 0.7)
    for m in range(1, nz):
        t = m / nz
        c.segment((x + ox * t, y + h + oy * t), (x + w + ox * t, y + h + oy * t), width=THIN * 0.7)
        c.segment((x + w + ox * t, y + oy * t), (x + w + ox * t, y + h + oy * t), width=THIN * 0.7)
    return ox, oy
