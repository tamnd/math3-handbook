"""T5, Chapter 12, fig:lhmk-three-squares. The numbers up to 256 that are not sums of three squares, by a search."""

from mhb.figlib import FULL, figure

LAST = 256
SUMS = {x * x + y * y + z * z for x in range(17) for y in range(17) for z in range(17)}
LEFT_OUT = [n for n in range(1, LAST + 1) if n not in SUMS]


def special(n):
    while n % 4 == 0:
        n //= 4
    return n % 8 == 7


assert LEFT_OUT == [n for n in range(1, LAST + 1) if special(n)] and len(LEFT_OUT) == 42
assert all(n % 8 in (0, 4, 7) for n in LEFT_OUT)

ALT = ("Four blocks with eight rows of eight cells, for the numbers 1 to 64, 65 to 128, 129 to 192 and 193 to 256. In each "
       "block the seventh column is filled. In the fourth column the cells of 28, 60, 92, 124, 156, 188, 220 and 252 are "
       "filled, and in the last column the cells of 112 and 240.")


@figure("t5-lhmk-three-squares", size=(FULL, 1.75), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.5, 41.6, -0.2, 9.4)
    for b in range(4):
        x0 = 10.6 * b
        for r in range(8):
            c.label((x0 - 0.2, 7.5 - r), str(64 * b + 8 * r + 1), pos="left", size="tiny", color="muted", gap=0)
            for k in range(8):
                n = 64 * b + 8 * r + k + 1
                if n in LEFT_OUT:
                    c.region([(x0 + k, 7 - r), (x0 + k + 1, 7 - r), (x0 + k + 1, 8 - r), (x0 + k, 8 - r)], color="accent",
                             k=0.2)
        for k in range(9):
            c.segment((x0 + k, 0), (x0 + k, 8), color="muted", width=0.4)
            c.segment((x0, k), (x0 + 8, k), color="muted", width=0.4)
        for k in (4, 7, 8):
            c.label((x0 + k - 0.5, 8.7), str(k), pos="center", size="tiny", gap=0)
