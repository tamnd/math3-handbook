"""D5, Chapter 2, fig:lcod-systematic. Row reduction of a 4 x 7 binary matrix to the form [I | A], step by step.

The matrix is that of ex:lcod-systematic. The program runs alg:lcod-systematic over F_2: for i = 1, ..., 4 it finds
the first column from i on with a 1 in row i or below, swaps that column into place i, and clears the rest of the
column. It records the matrix after each step, and the swap of columns 4 and 5 as a stage of its own. It checks that
the last matrix is [I | A] and that only this swap occurs. The finished columns are tinted; in the stage of the swap
the two columns that moved have a thick frame.
"""

from mhb.figlib import FULL, figure, tint

G = ["1100100", "1010010", "0000111", "1001110"]
m = [[int(b) for b in r] for r in G]
STAGES = [([r[:] for r in m], 0, "the matrix G", None)]
SWAPS = []
for i in range(4):
    r, j = next((r, j) for j in range(i, 7) for r in range(i, 4) if m[r][j])
    if j != i:
        SWAPS.append((i + 1, j + 1))
        for row in m:
            row[i], row[j] = row[j], row[i]
        STAGES.append(([q[:] for q in m], i, f"columns {i + 1} and {j + 1} swapped", (i, j)))
        r, _ = next((r, j) for j in range(i, 7) for r in range(i, 4) if m[r][j])
    m[i], m[r] = m[r], m[i]
    for t in range(4):
        if t != i and m[t][i]:
            m[t] = [a ^ b for a, b in zip(m[t], m[i])]
    STAGES.append(([q[:] for q in m], i + 1, f"column {i + 1} cleared", None))
assert SWAPS == [(4, 5)] and len(STAGES) == 6
assert ["".join(map(str, r)) for r in m] == ["1000101", "0100110", "0010111", "0001011"]
STAGES[-1] = (*STAGES[-1][:2], "the form [I | A]", None)

ALT = ("Six matrices of bits with 4 rows and 7 columns, in two rows of three. The first is G. In the next three, the "
       "columns 1, 2 and 3 become columns of the identity matrix one after another and are tinted. In the fifth, "
       "columns 4 and 5, with a thick frame, have changed places. In the last, the first four columns are the "
       "identity matrix, all tinted.")


@figure("d5-lcod-systematic", size=(FULL, 2.9), alt=ALT)
def systematic(c):
    for s, (mat, done, words, swap) in enumerate(STAGES):
        x0, y0 = 8.7 * (s % 3), -6.0 * (s // 3)
        for i, row in enumerate(mat):
            for j, b in enumerate(row):
                x, y = x0 + j, y0 - i
                c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="light", width=0.4,
                          fill=tint("accent", 0.75) if j < done else "white")
                c.label((x + 0.5, y + 0.5), str(b), pos="center", size="scriptsize", gap=0)
        for j in swap or ():
            c.polygon([(x0 + j, y0 - 3), (x0 + j + 1, y0 - 3), (x0 + j + 1, y0 + 1), (x0 + j, y0 + 1)], color="ink",
                      width=1.0)
        c.text((x0 + 3.5, y0 - 3.2), f"{s + 1}. {words}", pos="below", size="scriptsize", color="ink")
