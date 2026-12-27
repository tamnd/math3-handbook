"""F13, Chapter 5, fig:ptot-table. The values of the first functions of the fast-growing hierarchy. A value is computed if it
is small. For the other cells the program shows that the number of digits has more than twenty digits.
"""

import math

from mhb.figlib import FULL, figure, tint

COLS = range(6)
W1 = "w + 1"
ROWS = [(0, "F_0"), (1, "F_1"), (2, "F_2"), (3, "F_3"), (4, "F_4"), ("w", r"F_\omega"),
        (W1, r"F_{\omega + 1}")]
HUGE = 10 ** 21       # the cells with a value above 2 ** (4 * HUGE) are dark


def f2(n):
    return 2 ** (n + 1) * (n + 1) - 1


def value(a, n):
    """F_a(n), or None if log2 of the value is above 4 * HUGE."""
    if a == 0:
        return n + 1
    if a == 1:
        return 2 * n + 1
    if a == 2:
        if n + 1 > 4 * HUGE:
            return None
        return f2(n) if n < 100 else ("log2", n + 1 + math.log2(n + 1))
    if a == "w":
        return value(n + 1, n)
    below = "w" if a == W1 else a - 1
    v = n
    for _ in range(n + 1):
        if not isinstance(v, int):
            return None                      # one more F_2 or more, above a number that is itself too long to write
        v = value(below, v)
        if v is None:
            return None
    return v


TABLE = {(a, n): value(a, n) for a, _ in ROWS for n in COLS}
WRITTEN = {k: v for k, v in TABLE.items() if isinstance(v, int)}
LONG = [k for k, v in TABLE.items() if isinstance(v, tuple)]
assert LONG == [(3, 2), ("w", 2)]
assert all(math.floor(TABLE[k][1] * math.log10(2)) + 1 == 121210695 for k in LONG)
assert all(len(str(v)) <= 10 for v in WRITTEN.values()) and all(TABLE[a, 0] == 1 for a, _ in ROWS)
assert WRITTEN[3, 1] == 2047 and WRITTEN["w", 1] == 7
# F_3(3) = F_2(F_2(2^70 - 1)): its number of digits is above 2^(2^70) / 4, which has more than 20 digits.
assert f2(f2(3)) == 2 ** 70 - 1 and TABLE[3, 3] is None and 2 ** 70 > 100
# F_4(1) = F_3(2047), and each other dark cell is at least F_3(3) or F_3(2047).
DARK = [k for k, v in TABLE.items() if v is None]
assert DARK == [(3, 3), (3, 4), (3, 5)] + [(4, n) for n in range(1, 6)] + [("w", 3), ("w", 4), ("w", 5)] + [
    (W1, n) for n in range(1, 6)]

HI = 2.55
ALT = ("A table with seven rows for the functions with the indices 0, 1, 2, 3, 4, omega and omega + 1, and six columns for "
       "the arguments 0 to 5. The first three rows are light in all columns. Each row has the value 1 at the argument 0. Row "
       "3 has 2047 at the argument 1, and row omega has 7 there. Both have a shaded cell with the words 121 210 695 digits at "
       "the argument 2. All other cells from row 3 on are dark: rows 3 and omega from the argument 3 on, rows 4 and omega + 1 "
       "from the argument 1 on.")


@figure("f13-ptot-table", size=(FULL, HI), alt=ALT)
def table(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx, dy, top = 1.5, 1.93, 0.79, H - 0.5
    for n in COLS:
        c.label((x0 + dx * (n + 0.5), top + 0.27), f"n = {n}", pos="center", size="footnotesize")
    for i, (a, name) in enumerate(ROWS):
        y = top - dy * (i + 1)
        c.label((x0 - 0.2, y + dy / 2), name, pos="left", size="small", gap=0)
        for n in COLS:
            v, x = TABLE[a, n], x0 + dx * n
            fill = "muted" if v is None else "white" if isinstance(v, int) else tint("accent", 0.75)
            c.polygon([(x, y), (x + dx, y), (x + dx, y + dy), (x, y + dy)], fill=fill, color="light" if v is None else "muted",
                      width=0.5)
            mid = (x + dx / 2, y + dy / 2)
            if isinstance(v, int):
                c.label(mid, str(v), pos="center", size="small")
            elif v:
                c.label((mid[0], mid[1] + 0.17), r"121\,210\,695", pos="center", size="scriptsize", gap=0)
                c.text((mid[0], mid[1] - 0.17), "digits", size="scriptsize", gap=0)
