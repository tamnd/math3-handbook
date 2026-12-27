"""F8, Chapter 3, fig:ulpr-opening. The fields F_p for the first eight primes, with the lists 1, 1 + 1, h and s.

The program computes h and s from their definitions and checks in every row that h times 1 + 1 is 1 except for p = 2,
and that s squared is -1 exactly in the shaded rows, which are the rows where -1 is a square.
"""

from mhb.figlib import FULL, figure, tint

PRIMES = [p for p in range(2, 20) if all(p % d for d in range(2, p))]
assert len(PRIMES) == 8

TWO = {p: 2 % p for p in PRIMES}
H = {p: next((x for x in range(p) if x * TWO[p] % p == 1), 0) for p in PRIMES}
S = {p: next((x for x in range(p) if (x * x + 1) % p == 0), 0) for p in PRIMES}
SHADED = [p for p in PRIMES if any((x * x + 1) % p == 0 for x in range(p))]
assert [p for p in PRIMES if H[p] * TWO[p] % p != 1] == [2] and H[2] == 0
assert SHADED == [2, 5, 13, 17] == [p for p in PRIMES if (S[p] ** 2 + 1) % p == 0]
assert all(S[p] == 0 for p in PRIMES if p not in SHADED)

COLUMNS = (("1", {p: 1 for p in PRIMES}), ("1 + 1", TWO), ("h", H), ("s", S))
ALT = ("A table with one row for each field with p elements, p = 2, 3, 5, 7, 11, 13, 17, 19, and dots below. The "
       "columns are lists of residues. The list 1 is 1 in each row. The list 1 + 1 is 0 in the first row and 2 in the "
       "others. The list h is 0, 2, 3, 4, 6, 7, 9, 10. The list s is 1, 0, 2, 0, 0, 5, 4, 0. The rows of 2, 5, 13 and "
       "17 are shaded.")


@figure("f8-ulpr-opening", size=(FULL * 0.95, 2.75), alt=ALT)
def opening(c):
    h, w, x0 = 0.62, 2.35, 2.1
    right = x0 + 4 * w
    for k, p in enumerate(PRIMES):
        y = -h * (k + 1)
        if p in SHADED:
            c.rounded_rect(0.0, y - h / 2 + 0.03, right, y + h / 2 - 0.03, 0.08, color=None, fill=tint("accent", 0.85))
        c.label((x0 / 2, y), rf"\mathbb{{F}}_{{{p}}}", pos="center", size="small")
        for j, (_, values) in enumerate(COLUMNS):
            c.label((x0 + (j + 0.5) * w, y), str(values[p]), pos="center", size="small")
    c.segment((0, -h / 2), (right, -h / 2), color="ink", width=0.8)
    c.segment((x0, h / 2), (x0, -h * 9.35), color="muted", width=0.6)
    for j, (name, _) in enumerate(COLUMNS):
        c.label((x0 + (j + 0.5) * w, 0), name, pos="center", size="small", color="accent")
    for x in [x0 / 2] + [x0 + (j + 0.5) * w for j in range(4)]:
        c.label((x, -h * 9.05), r"\vdots", pos="center", size="footnotesize", color="muted")
