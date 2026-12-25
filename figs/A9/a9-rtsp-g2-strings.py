"""A9, Chapter 6, fig:rtsp-g2-strings. The 12 roots of G_2 in rows parallel to the short root alpha_1.

The program builds the roots from the Cartan matrix, and splits the roots different from alpha_1 and -alpha_1 into
strings along alpha_1. It checks the lengths 1, 4, 4, 1.
"""

import math

from mhb.figlib import FULL, figure

A = [[2, -1], [-3, 2]]                                    # the entry (i, j) is alpha_i(h_(alpha_j))
S = [(1.0, 0.0), (-1.5, math.sqrt(3) / 2)]


def value(b, i):
    return b[0] * A[0][i] + b[1] * A[1][i]


ROOTS = {(1, 0), (0, 1)}
while True:
    new = {(b[0] - value(b, 0), b[1]) for b in ROOTS} | {(b[0], b[1] - value(b, 1)) for b in ROOTS}
    if new <= ROOTS:
        break
    ROOTS |= new
ROWS = {n: sorted(b for b in ROOTS if b[1] == n) for n in (2, 1, 0, -1, -2)}
assert [len(ROWS[n]) for n in (2, 1, -1, -2)] == [1, 4, 4, 1] and ROWS[0] == [(-1, 0), (1, 0)]
for n in (1, -1):
    assert [b[0] - ROWS[n][0][0] for b in ROWS[n]] == [0, 1, 2, 3]


def vector(b):
    return (b[0] * S[0][0] + b[1] * S[1][0], b[0] * S[0][1] + b[1] * S[1][1])


def name(b):
    out = ""
    for m, a in zip(b, (r"\alpha_1", r"\alpha_2")):
        if m:
            sign = "-" if m < 0 else ("+" if out else "")
            out += sign + (str(abs(m)) if abs(m) > 1 else "") + a
    return out


ALT = ("Twelve points in five rows. The top row has one point, 3 alpha_1 + 2 alpha_2. The second row has four points on a "
       "line, from alpha_2 to 3 alpha_1 + alpha_2. The middle row has -alpha_1 and alpha_1 and between them an open "
       "circle for 0, on a dashed line. The fourth row has four points on a line, and the bottom row has one point.")


@figure("a9-rtsp-g2-strings", size=(FULL, 2.7), alt=ALT)
def g2_strings(c):
    for n, row in ROWS.items():
        p, q = vector(row[0]), vector(row[-1])
        if len(row) > 1:
            c.segment(p, q, color="muted" if n == 0 else "accent", width=1.0, dash="dashed" if n == 0 else "solid")
        for b in row:
            c.point(vector(b), r=2.4, color="muted" if n == 0 else "accent")
            c.label(vector(b), name(b), pos="above" if n >= 0 else "below", size="scriptsize")
    c.point((0, 0), r=2.2, color="ink", hollow=True)
    c.label((0, 0), "0", pos="above", size="scriptsize")
