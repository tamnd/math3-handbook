"""A4, Chapter 5, fig:pring-long-division. Long division of x^4 + 3x + 1 by x^2 - x + 2 in Z[x].

Each row is a polynomial, with one column for each power of x from x^4 down to 1. The rows alternate between a
remainder and the multiple of g that removes its leading term. The quotient terms x^2, x and -1 stand beside the
multiples. The program runs the division, records the rows, and checks that f = (x^2 + x - 1) g + 3.
"""

from mhb.figlib import FULL, figure, tint

F = [1, 0, 0, 3, 1]      # x^4 + 3x + 1, leading coefficient first
G = [1, -1, 2]           # x^2 - x + 2

rows = [("f", F[:], None)]
r = F[:]
quot = []
for shift in range(len(F) - len(G), -1, -1):
    lead = r[len(F) - len(G) - shift]
    quot.append(lead)
    m = [0] * len(F)
    for i, gi in enumerate(G):
        m[len(F) - len(G) - shift + i] = lead * gi
    r = [a - b for a, b in zip(r, m)]
    rows.append(("m", m, (lead, shift)))
    rows.append(("r", r[:], None))
assert quot == [1, 1, -1] and r == [0, 0, 0, 0, 3]


def polymul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


assert [a + b for a, b in zip(polymul(quot, G), r)] == F

QLAB = {(1, 2): "x^2", (1, 1): "x", (-1, 0): "-1"}

ALT = ("Seven rows of five cells under the powers x^4, x^3, x^2, x and 1. The rows read: f = 1 0 0 3 1; x^2 g = 1 -1 "
       "2 0 0; then 1 -2 3 1 from x^3 on; x g = 1 -1 2 0 from x^3 on; then -1 1 1 from x^2 on; -g = -1 1 -2; and the "
       "remainder 3 in the last column. Beside the three multiples of g stand the quotient terms x^2, x and -1, and "
       "a line under each multiple marks a subtraction.")

S = 0.55


@figure("a4-pring-long-division", size=(FULL, 2.9), alt=ALT)
def long_division(c):
    for i, name in enumerate(["x^4", "x^3", "x^2", "x", "1"]):
        c.label(((i + 0.5) * S, 0.05), name, pos="above", size="footnotesize", color="muted")
    started = 0
    for k, (kind, coeffs, q) in enumerate(rows):
        y = -(k + 1) * S
        first = next((i for i, v in enumerate(coeffs) if v), len(coeffs) - 1)
        if kind == "r":
            started = first
        lo = 0 if k == 0 else started if kind == "r" else first
        for i in range(lo, len(coeffs)):
            x = i * S
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4,
                   fill=tint("accent", 0.3) if kind == "m" else None)
            c.label((x + S / 2, y + S / 2), str(coeffs[i]), pos="center", size="footnotesize", gap=0)
        if kind == "m":
            lead, shift = q
            c.label((5 * S + 0.3, y + S / 2), QLAB[(lead, shift)] + r"\cdot g", pos="right", size="footnotesize",
                    color="accent")
            c.label((-0.1, y + S / 2), "-", pos="left", size="footnotesize")
            c.segment((lo * S, y - 0.02), (5 * S, y - 0.02), color="ink", width=0.8)
        elif k == 0:
            c.label((-0.1, y + S / 2), "f", pos="left", size="footnotesize")
    c.label((5 * S + 0.3, -(len(rows)) * S + S / 2), r"\text{remainder } 3", pos="right", size="footnotesize")
