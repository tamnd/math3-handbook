"""D12, Chapter 1, fig:amz-counter. The bits flipped by 16 increments of a binary counter.

Column i shows the five bits of the counter after the i-th increment, bit 0 at the bottom. A shaded cell is a bit
that the i-th increment flipped. The number under the column is the count of flips. Bit j flips at every 2^j-th
increment, so the row of bit j has floor(16 / 2^j) shaded cells, and the total is 16 + 8 + 4 + 2 + 1 = 31 = 2 * 16 - 1
(Theorem amz-counter). The program runs the counter and checks these counts.
"""

from mhb.figlib import FULL, figure, tint

N, B = 16, 5
bits = [0] * B
STATES, FLIPPED = [], []
for i in range(1, N + 1):
    j, f = 0, set()
    while bits[j] == 1:
        bits[j] = 0
        f.add(j)
        j += 1
    bits[j] = 1
    f.add(j)
    STATES.append(bits[:])
    FLIPPED.append(f)
    assert sum(b << k for k, b in enumerate(bits)) == i
for j in range(B):
    assert sum(j in f for f in FLIPPED) == N // 2 ** j
assert sum(len(f) for f in FLIPPED) == 31 == 2 * N - bin(N).count("1")

ALT = ("A grid with 16 columns, one for each increment, and 5 rows, for bits 0 to 4 with bit 0 at the bottom. Each "
       "cell holds the bit after the increment, and the cells that the increment flipped are shaded. Every cell of "
       "the row of bit 0 is shaded, every second cell of the row of bit 1, every fourth of bit 2, and so on. Under the "
       "columns are the counts of flips: 1, 2, 1, 3, 1, 2, 1, 4, 1, 2, 1, 3, 1, 2, 1, 5, with the total 31.")


@figure("d12-amz-counter", size=(FULL, 2.0), alt=ALT, aspect="auto")
def counter(c):
    for i in range(N):
        for j in range(B):
            fill = tint("accent", 0.7) if j in FLIPPED[i] else "white"
            c.polygon([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], fill=fill, width=0.4)
            c.text((i + 0.5, j + 0.5), str(STATES[i][j]), pos="center", size="scriptsize")
        c.text((i + 0.5, B), str(i + 1), pos="above", size="scriptsize", color="muted")
        c.text((i + 0.5, -0.05), str(len(FLIPPED[i])), pos="below", size="scriptsize", color="accent")
    for j in range(B):
        c.text((-0.1, j + 0.5), f"bit {j}", pos="left", size="scriptsize")
    c.text((-0.1, B + 0.3), "increment", pos="left", size="scriptsize", color="muted")
    c.text((-0.1, -0.45), "flips", pos="left", size="scriptsize", color="accent")
    c.text((N + 0.1, -0.45), "total 31", pos="right", size="scriptsize", color="accent")
