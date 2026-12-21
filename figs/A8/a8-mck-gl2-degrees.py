"""A8, Chapter 6, fig:mck-gl2-degrees. The sum of the squares of the degrees of GL_2 over the field with q elements.

For q = 3, 5, 7 the program computes the four parts: q - 1 linear characters of degree 1, q - 1 twisted Steinberg
characters of degree q, (q - 1)(q - 2)/2 principal series of degree q + 1 and (q^2 - q)/2 cuspidal characters of degree
q - 1. It checks that the parts add up to |G| = (q^2 - 1)(q^2 - q), that the number of characters is q^2 - 1, and for
q = 3 and 5 that q^2 - 1 is the number of conjugacy classes, found by brute force. Each bar is scaled to the same
width.
"""

import itertools

from mhb.figlib import FULL, figure, tint


def parts(q):
    counts = [q - 1, q - 1, (q - 1) * (q - 2) // 2, (q * q - q) // 2]
    degs = [1, q, q + 1, q - 1]
    return counts, [n * d * d for n, d in zip(counts, degs)]


def classes(q):
    els = [m for m in itertools.product(range(q), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % q]

    def mul(a, b):
        return ((a[0] * b[0] + a[1] * b[2]) % q, (a[0] * b[1] + a[1] * b[3]) % q,
                (a[2] * b[0] + a[3] * b[2]) % q, (a[2] * b[1] + a[3] * b[3]) % q)

    seen, n = set(), 0
    for g in els:
        if g not in seen:
            seen |= {mul(mul(x, g), y) for x in els for y in els if mul(x, y) == (1, 0, 0, 1)}
            n += 1
    return n


QS = [3, 5, 7]
PARTS = {}
for q in QS:
    counts, sq = parts(q)
    assert sum(sq) == (q * q - 1) * (q * q - q)
    assert sum(counts) == q * q - 1
    PARTS[q] = sq
for q in (3, 5):
    assert classes(q) == q * q - 1
assert PARTS[3] == [2, 18, 16, 12] and PARTS[5] == [4, 100, 216, 160] and PARTS[7] == [6, 294, 960, 756]

ALT = ("Three horizontal bars of the same width, for q = 3, 5 and 7, with total lengths 48, 480 and 2016. Each bar is "
       "split into four parts: linear characters, twisted Steinberg characters, principal series and cuspidal "
       "characters. For q = 3 the parts are 2, 18, 16 and 12; for q = 5 they are 4, 100, 216 and 160; for q = 7 "
       "they are 6, 294, 960 and 756. A legend names the four parts.")
COLS = ["series1", "series2", "series3", "series4"]
NAMES = ["linear", "twisted Steinberg", "principal series", "cuspidal"]


@figure("a8-mck-gl2-degrees", size=(FULL, 2.0), alt=ALT)
def degrees(c):
    w, h, gap, x0 = 10.0, 0.7, 0.45, 1.6
    for row, q in enumerate(QS):
        y = -row * (h + gap)
        total = sum(PARTS[q])
        c.label((x0 - 0.3, y + h / 2), "q = %d" % q, pos="left", size="footnotesize")
        x = x0
        for i, v in enumerate(PARTS[q]):
            x1 = x + w * v / total
            c.polygon([(x, y), (x1, y), (x1, y + h), (x, y + h)], color="ink", width=0.4, fill=tint(COLS[i], 0.7))
            if v / total > 0.06:
                c.label(((x + x1) / 2, y + h / 2), str(v), pos="center", size="footnotesize")
            x = x1
        c.label((x0 + w + 0.3, y + h / 2), "%d" % total, pos="right", size="footnotesize")
    ly = -len(QS) * (h + gap) + 0.1
    lx = x0
    for i in range(4):
        c.polygon([(lx, ly), (lx + 0.35, ly), (lx + 0.35, ly + 0.3), (lx, ly + 0.3)], color="ink", width=0.4,
                  fill=tint(COLS[i], 0.7))
        c.text((lx + 0.5, ly + 0.15), NAMES[i], pos="right", size="footnotesize")
        lx += [1.6, 3.1, 2.9, 0][i]
