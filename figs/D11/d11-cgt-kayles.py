"""D11, Chapter 12, fig:cgt-kayles. The Grundy values of Kayles.

Top: a row of 11 pins; the move shown knocks down the pins 4 and 5 and leaves rows of 3 and 6 pins. Bottom: the
values K(n) for n = 0 to 83 in rows of 12, so that K(n) and K(n + 12) are one above the other. From n = 71 on, each
value equals the value 12 places before it. The shaded cells are the values that differ from the value of the same
column in the last row; the last of them is n = 70. The method: the program computes the values by the mex rule up
to n = 2000 and checks the period and the last exception.
"""

from mhb.figlib import FULL, figure, tint

M = 2000
K = [0] * M
for n in range(1, M):
    reach = {K[a] ^ K[n - t - a] for t in (1, 2) for a in range(n - t + 1)}
    m = 0
    while m in reach:
        m += 1
    K[n] = m
assert K[:12] == [0, 1, 2, 3, 1, 4, 3, 2, 1, 4, 2, 6]
assert all(K[n] == K[n + 12] for n in range(71, M - 12)) and K[70] != K[82]
assert max(K) == 8
TAIL = {n % 12: K[n] for n in range(72, 84)}
ODD = [n for n in range(84) if K[n] != TAIL[n % 12]]
assert ODD[-1] == 70
assert K[3] ^ K[6] == 0 and K[11] == 6

ALT = ("Top: eleven pins in a row; the fourth and fifth are knocked over. Bottom: a table of 7 rows and 12 columns "
       "with the values of Kayles from 0 to 83; the first row is 0 1 2 3 1 4 3 2 1 4 2 6 and the last row is 4 1 2 8 "
       "1 4 7 2 1 8 2 7. The cells whose value differs from the last row of their column are shaded; there are "
       f"{len(ODD)} of them, the last at 70.")


@figure("d11-cgt-kayles", size=(FULL, 3.0), alt=ALT)
def kayles(c):
    s = 0.42
    for k in range(11):
        x = 1.17 + k * 0.3
        down = k in (3, 4)
        if down:
            c.polygon([(x - 0.06, 0.15), (x + 0.06, 0.15), (x + 0.2, 0.22), (x + 0.08, 0.22)], color="ink", width=0.4,
                      fill=tint("ink", 0.6))
        else:
            c.polygon([(x - 0.05, 0.15), (x + 0.05, 0.15), (x + 0.05, 0.45), (x - 0.05, 0.45)], color="ink",
                      width=0.4, fill=tint("ink", 0.6))
            c.circle((x, 0.5), 0.05, color="ink", width=0.4, fill=tint("ink", 0.6))
    for n in range(84):
        i, j = divmod(n, 12)
        x0, y0 = j * s, -i * s * 0.8
        f = tint("accent", 0.55) if n in ODD else None
        c.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 - s * 0.8), (x0, y0 - s * 0.8)], color="muted", width=0.4,
                  fill=f)
        c.label((x0 + s / 2, y0 - s * 0.4), str(K[n]), pos="center", size="scriptsize")
    for i in range(7):
        c.label((-0.05, -i * s * 0.8 - s * 0.4), str(12 * i), pos="left", size="tiny", color="muted")
