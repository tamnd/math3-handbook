"""A4, Chapter 9, fig:snf-two-forms-table. From the elementary divisors 2, 2, 4, 3, 3, 5 to the invariant factors.

Each prime gets a row with its powers sorted and pushed to the right, empty places count as 1, and the column
products are the invariant factors. The program builds the table from the list, checks that the products are 2, 6
and 60, that each divides the next, and that the product of all of them is 720.
"""

from math import prod

from mhb.figlib import FULL, figure

ED = {2: [2, 2, 4], 3: [3, 3], 5: [5]}
N = max(len(v) for v in ED.values())
ROWS = {p: [1] * (N - len(v)) + sorted(v) for p, v in ED.items()}
COLS = [prod(ROWS[p][j] for p in ROWS) for j in range(N)]
assert COLS == [2, 6, 60]
assert all(COLS[j + 1] % COLS[j] == 0 for j in range(N - 1))
assert prod(COLS) == 720 == prod(x for v in ED.values() for x in v)

ALT = ("A table with three rows and three columns. The row p = 2 holds 2, 2, 4. The row p = 3 holds an empty place, "
       "then 3, 3. The row p = 5 holds two empty places, then 5. Under the columns are their products 2, 6 and 60, "
       "the invariant factors.")

S = 0.42


@figure("a4-snf-two-forms-table", size=(FULL * 0.6, 1.75), alt=ALT)
def table(c):
    for i, p in enumerate(ROWS):
        y = -(i + 1) * S
        c.label((-0.1, y + S / 2), f"p = {p}", pos="left", size="footnotesize")
        for j, v in enumerate(ROWS[p]):
            x = j * S
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4)
            if v != 1:
                c.label((x + S / 2, y + S / 2), str(v), pos="center", size="footnotesize", gap=0)
    y = -3 * S - 0.12
    c.segment((0, y), (N * S, y), color="ink", width=0.6)
    for j, v in enumerate(COLS):
        c.label((j * S + S / 2, y - 0.04), str(v), pos="below", size="footnotesize", color="accent")
    c.label((-0.1, y - 0.15), r"\text{product}", pos="left", size="footnotesize")
