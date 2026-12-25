"""T2, Chapter 6, fig:fcls-cubic. The primes over 2, 3, 5 and 7 of Q(cube root of 7), sorted by class.

With t = cube root of 7 the program finds the roots of x^3 - 7 modulo p. A class is a number k modulo 3 for c^k with
c = [p2]. The norms of t - 1, t + 1, t + 2 and the products of the rows give the classes, and the program checks them.
"""

from mhb.figlib import WIDE, figure


def norm(a, b, c=0):
    return a ** 3 + 7 * b ** 3 + 49 * c ** 3 - 21 * a * b * c


ROOTS = {p: [x for x in range(p) if (x ** 3 - 7) % p == 0] for p in (2, 3, 5, 7)}
assert ROOTS == {2: [1], 3: [1], 5: [3], 7: [0]}
assert (norm(-1, 1), norm(1, 1), norm(2, 1), norm(0, 1)) == (6, 8, 15, 7)
assert {a ** 3 % 7 for a in range(7)} == {0, 1, 6}               # no element has the norm 2 or -2
CLASS = {"2": 1}                                                 # p2 = c, and p2^3 = (1 + t)
CLASS["3"] = -CLASS["2"] % 3                                     # (t - 1) = p2 p3
CLASS["5"] = -CLASS["3"] % 3                                     # (t + 2) = p3 p5
CLASS["4"] = -CLASS["2"] % 3                                     # (2) = p2 p4
CLASS["25"] = -CLASS["5"] % 3                                    # (5) = p5 p25
CLASS["7"] = 0                                                   # (t)
ROWS = {2: [("2", 1), ("4", 1)], 3: [("3", 3)], 5: [("5", 1), ("25", 1)], 7: [("7", 3)]}
for p, row in ROWS.items():
    assert sum(CLASS[n] * e for n, e in row) % 3 == 0
    size = 1
    for n, e in row:
        size *= int(n) ** e
    assert size == p ** 3
assert CLASS == {"2": 1, "3": 2, "5": 1, "4": 2, "25": 2, "7": 0}

ALT = ("A table with the columns 1, c and c^2 and the rows 2, 3, 5, 7. Row 2: p2 in the column c and p4 in the column "
       "c^2. Row 3: p3 with exponent 3 in the column c^2. Row 5: p5 in the column c and, with a dashed frame, p25 in "
       "the column c^2. Row 7: the prime (theta) with exponent 3 in the column 1.")
W, S = 2.3, 0.85


@figure("t2-fcls-cubic", size=(WIDE, 2.2), alt=ALT)
def plot(c):
    top = 0.5 * S
    for k, name in enumerate(("1", "c", "c^2")):
        c.label((k * W, top), name, pos="above")
    c.segment((-1.9, top), (2.5 * W, top), color="ink", width=0.6)
    for i, (p, row) in enumerate(ROWS.items()):
        y = -i * S
        c.label((-1.5, y), str(p), pos="center")
        c.segment((-1.9, y - S / 2), (2.5 * W, y - S / 2), color="light", width=0.5)
        for n, e in row:
            x = CLASS[n] * W
            far = n == "25"
            c.rounded_rect(x - 0.8, y - 0.3, x + 0.8, y + 0.3, 0.12, color="muted" if far else "accent", width=0.8,
                           dash="dashed" if far else "solid")
            name = r"(\theta)" if n == "7" else rf"\mathfrak{{p}}_{{{n}}}"
            c.label((x, y), name + (rf"\ \ e = {e}" if e > 1 else ""), pos="center", size="footnotesize")
    c.segment((-1.05, top + 0.45), (-1.05, -3.5 * S), color="ink", width=0.6)
