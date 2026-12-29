"""F12, Chapter 2, fig:meso-plimpton-columns. The four columns of Plimpton 322 with the values of Robson (2001),
Table 1, errors corrected. The program checks each row: l = sqrt(d^2 - b^2) is a regular integer, column I is
the fractional part of (d/l)^2 in base sixty, and b/d agrees with the generating pair (p, q) of Robson's Table 4.
The cells of the errors of Robson's Table 2 are drawn in the accent colour."""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

ROWS = [  # column I after the leading 1, column II = b, column III = d, (p, q)
    ("59 00 15", "1 59", "2 49", (12, 5)),
    ("56 56 58 14 50 06 15", "56 07", "1 20 25", (64, 27)),
    ("55 07 41 15 33 45", "1 16 41", "1 50 49", (75, 32)),
    ("53 10 29 32 52 16", "3 31 49", "5 09 01", (125, 54)),
    ("48 54 01 40", "1 05", "1 37", (9, 4)),
    ("47 06 41 40", "5 19", "8 01", (20, 9)),
    ("43 11 56 28 26 40", "38 11", "59 01", (54, 25)),
    ("41 33 45 14 03 45", "13 19", "20 49", (32, 15)),
    ("38 33 36 36", "8 01", "12 49", (25, 12)),
    ("35 10 02 28 27 24 26 40", "1 22 41", "2 16 01", (81, 40)),
    ("33 45", "45", "1 15", (2, 1)),
    ("29 21 54 02 15", "27 59", "48 49", (48, 25)),
    ("27 00 03 45", "2 41", "4 49", (15, 8)),
    ("25 48 51 35 06 40", "29 31", "53 49", (50, 27)),
    ("23 13 46 40", "28", "53", (9, 5)),
]
ERRORS = {(2, 1), (8, 1), (13, 1), (9, 2), (13, 2), (15, 2), (15, 3), (2, 3)}  # (row, column); row 15: II or III


def whole(s):
    v = 0
    for d in s.split():
        v = 60 * v + int(d)
    return v


def frac_places(x, n):
    out = []
    for _ in range(n):
        x *= 60
        out.append(int(x))
        x -= int(x)
    assert x == 0
    return " ".join(f"{d:02d}" for d in out)


def regular(n):
    for p in (2, 3, 5):
        while n % p == 0:
            n //= p
    return n == 1


for i, (col1, s2, s3, (p, q)) in enumerate(ROWS, start=1):
    b, d = whole(s2), whole(s3)
    l = math.isqrt(d * d - b * b)
    assert l * l == d * d - b * b and regular(l)
    sq = Fraction(d * d, l * l)
    assert 1 < sq < 2 and frac_places(sq - 1, len(col1.split())) == col1
    assert Fraction(b, d) == Fraction(p * p - q * q, p * p + q * q)
    assert math.isclose(d / l, (p / q + q / p) / 2, rel_tol=1e-12)
sqs = [Fraction(whole(r[2]) ** 2, whole(r[2]) ** 2 - whole(r[1]) ** 2) for r in ROWS]
assert all(sqs[i] > sqs[i + 1] for i in range(14))  # column I falls from row to row

ALT = ("A drawing of the tablet as a table of four columns with headings I to IV and fifteen rows. Column I holds "
       "the places of the square of d over l after a first place 1 that is damaged; column II the short side b; "
       "column III the diagonal d; column IV the row numbers 1 to 15. Row 1 reads 59 00 15, 1 59, 2 49, 1. Row 11 "
       "reads 33 45, 45, 1 15, 11. Eight cells are colored: column I of rows 2, 8 and 13, column II of rows 9 and "
       "13, column III of row 2, and columns II and III of row 15. A dashed jagged line on the left marks the "
       "break.")

XS = {1: 1.0, 2: 6.2, 3: 7.6, 4: 9.1}


@figure("f12-meso-plimpton-columns", size=(5.3, 3.3), aspect="auto", alt=ALT)
def draw(c):
    top, bottom = 16.6, -0.6
    c.path([(9.8, top), (0.6, top)], color="ink", width=style.VECTOR)
    c.path([(9.8, bottom), (0.6, bottom)], color="ink", width=style.VECTOR)
    c.segment((9.8, bottom), (9.8, top), color="ink", width=style.VECTOR)
    jag = [(0.6 + (0.25 if k % 2 else 0.0), top - k * (top - bottom) / 12) for k in range(13)]
    c.path(jag, color="muted", width=style.CTRL, dash="dashed")
    for col, name in zip((1, 2, 3, 4), ("I", "II", "III", "IV")):
        c.text((XS[col], 15.7), name, pos="right", size="footnotesize")
    c.segment((0.6, 15.2), (9.8, 15.2), color="muted", width=style.CONSTR)
    for i, (col1, s2, s3, _) in enumerate(ROWS, start=1):
        y = 15 - i
        cells = {1: "[1] " + col1, 2: s2, 3: s3, 4: str(i)}
        for col, s in cells.items():
            colour = "accent" if (i, col) in ERRORS else "ink"
            c.text((XS[col], y), s, pos="right", color=colour, size="scriptsize")
