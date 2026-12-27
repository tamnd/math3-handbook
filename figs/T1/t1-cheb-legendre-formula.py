"""T1, Chapter 10, fig:cheb-legendre-formula. Legendre's formula for v_2(30!).

Each n from 1 to 30 gets a column of v_2(n) boxes: the box in row j is there when 2^j divides n. Row j then holds
floor(30/2^j) boxes, 15, 7, 3 and 1, and the columns hold v_2(1) + ... + v_2(30). Both counts give v_2(30!) = 26.
"""

from mhb.figlib import FULL, figure

N = 30


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


ROWS = [N // 2 ** j for j in range(1, 5)]
assert ROWS == [15, 7, 3, 1] and sum(ROWS) == sum(v2(n) for n in range(1, N + 1)) == 26

ALT = ("Thirty columns, one for each n from 1 to 30. Column n has a stack of boxes, one for each power of 2 that "
       "divides n. The bottom row has 15 boxes (the even numbers), the next 7 (multiples of 4), then 3 (multiples of "
       "8) and 1 (16). Labels at the right give the counts 15, 7, 3 and 1, which add up to 26.")

COLORS = ["series1", "series2", "series3", "series4"]


@figure("t1-cheb-legendre-formula", size=(FULL, 1.6), aspect="auto", alt=ALT)
def plot(c):
    for n in range(1, N + 1):
        c.label((n, 0), str(n), pos="below", size="tiny", math=False)
        for j in range(1, v2(n) + 1):
            x0, y0 = n - 0.42, j - 0.92
            c.region([(x0, y0), (x0 + 0.84, y0), (x0 + 0.84, y0 + 0.84), (x0, y0 + 0.84)], color=COLORS[j - 1],
                     k=0.45, edge=COLORS[j - 1])
    for j, r in enumerate(ROWS, start=1):
        c.label((N + 0.8, j - 0.5), rf"\lfloor 30/{2 ** j} \rfloor = {r}", pos="right", size="scriptsize",
                color=COLORS[j - 1])
    c.segment((0.4, 0), (N + 0.6, 0), color="muted", width=0.4)
