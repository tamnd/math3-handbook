"""A4, Chapter 11, fig:noeth-artinian. The descending chain 2Z > 4Z > 8Z > 16Z, drawn on the integers 0 to 32.

Row k marks the multiples of 2^k. The program checks that each row is a proper subset of the row above, and that
row k has 32 / 2^k + 1 marks.
"""

from mhb.figlib import FULL, figure

N = 32
ROWS = [[n for n in range(N + 1) if n % 2 ** k == 0] for k in range(1, 5)]
for k, row in enumerate(ROWS, start=1):
    assert len(row) == N // 2 ** k + 1
for upper, lower in zip(ROWS, ROWS[1:]):
    assert set(lower) < set(upper)

ALT = ("Four rows of the integers 0 to 32, labelled 2Z, 4Z, 8Z and 16Z from top to bottom. Row 2Z marks the even "
       "numbers, row 4Z the multiples of 4, row 8Z the multiples of 8, and row 16Z the numbers 0, 16 and 32.")


@figure("a4-noeth-artinian", size=(FULL, 1.8), aspect="auto", alt=ALT)
def artinian(c):
    for k, row in enumerate(ROWS, start=1):
        y = -0.9 * k
        c.number_line(0, N, 1, y=y, labels=False, arrows="->", over=0.8)
        for n in row:
            c.point((n, y), color="accent", r=1.9)
        c.label((-1.6, y), f"{2 ** k}\\mathbb{{Z}}", pos="left", size="footnotesize")
    for n in range(0, N + 1, 8):
        c.label((n, -0.9 * 4), str(n), pos="below", size="scriptsize", gap=3)
