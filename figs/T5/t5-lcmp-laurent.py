"""T5, Chapter 2, fig:lcmp-laurent. The first 24 coefficients of 1/(1 - t - t^2) over F_2, F_3 and F_5.

They are the Fibonacci numbers modulo p. The program finds the smallest period of each row.
"""

from mhb.figlib import FULL, figure, tint

N = 24


def coefficients(p, n):
    a = [1, 1]
    while len(a) < n:
        a.append((a[-1] + a[-2]) % p)
    return a


ROWS = []
for p in (2, 3, 5):
    long = coefficients(p, 200)
    period = next(m for m in range(1, 100) if all(long[i] == long[i + m] for i in range(100)))
    ROWS.append((p, long[:N], period))
assert [r[2] for r in ROWS] == [3, 8, 20]
assert ROWS[0][1][:6] == [1, 1, 0, 1, 1, 0]

ALT = ("Three rows of 24 cells with the digits of the series over F_2, F_3 and F_5. A darker cell has a larger digit. "
       "The row for 2 repeats 1, 1, 0, the row for 3 repeats 1, 1, 2, 0, 2, 2, 1, 0, and the row for 5 has a period "
       "of 20 cells. A bracket over each row marks the first period.")


@figure("t5-lcmp-laurent", size=(FULL, 2.0), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.0, 24.1, -4.7, 2.1)
    for k, (p, row, period) in enumerate(ROWS):
        y = -2.25 * k
        c.label((-0.4, y + 0.5), rf"\mathbb{{F}}_{p}", pos="left", size="small", gap=0)
        for i, d in enumerate(row):
            c.polygon([(i, y), (i + 1, y), (i + 1, y + 1), (i, y + 1)], color="muted", width=0.4,
                      fill=tint("accent", 1 - 0.6 * d / (p - 1)) if d else None)
            c.label((i + 0.5, y + 0.5), str(d), pos="center", size="scriptsize", gap=0)
        c.path([(0.05, y + 1.1), (0.05, y + 1.35), (period - 0.05, y + 1.35), (period - 0.05, y + 1.1)],
               color="ink", width=0.8)
        c.label((period / 2, y + 1.62), str(period), pos="center", size="scriptsize", gap=0, halo=True)
