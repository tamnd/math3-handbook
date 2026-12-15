"""D1, Chapter 15, fig:bayes-test. The medical test of ex:dp-test on 10000 people, as a table of counts.

The rows are ill and healthy, the columns a positive and a negative result. The method: the program derives the
counts from the share 0.01 of the ill, the rate 0.95 of positive results among the ill and 0.05 among the healthy,
checks that the counts add up to 10000, and checks that 95/590 equals the value of Bayes's rule.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure, style, tint

N = 10000
ILL = N // 100
POS_ILL = ILL * 95 // 100
POS_OK = (N - ILL) * 5 // 100
TABLE = [[POS_ILL, ILL - POS_ILL], [POS_OK, N - ILL - POS_OK]]
assert TABLE == [[95, 5], [495, 9405]] and sum(map(sum, TABLE)) == N
bayes = F(95, 100) * F(1, 100) / (F(95, 100) * F(1, 100) + F(5, 100) * F(99, 100))
assert bayes == F(TABLE[0][0], TABLE[0][0] + TABLE[1][0]) == F(95, 590)

W, H = 1.5, 0.62
X0, Y0 = 1.4, 0.0

ALT = ("A table with two rows, ill and healthy, and two columns, positive and negative. Ill: 95 positive, 5 negative, "
       "100 in all. Healthy: 495 positive, 9405 negative, 9900 in all. The positive column is shaded and its total, "
       "590, is written under it; 95 of the 590 are ill.")


def num(k):
    return f"{k:,}".replace(",", r"\,")


@figure("d1-bayes-test", size=(WIDE, 1.9), alt=ALT)
def table(c):
    rows = ["ill", "healthy"]
    cols = ["positive", "negative"]
    for i in range(2):
        for j in range(2):
            x, y = X0 + j * W, Y0 - i * H
            fill = tint("accent", 0.55 if i == 0 else 0.8) if j == 0 else None
            c.polygon([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], fill=fill, color="ink", width=style.AXIS)
            c.label((x + W / 2, y + H / 2), num(TABLE[i][j]), pos="center", size="small")
        c.text((X0 - 0.1, Y0 - i * H + H / 2), rows[i], pos="left", size="small")
        c.label((X0 + 2 * W + 0.1, Y0 - i * H + H / 2), num(sum(TABLE[i])), pos="right", size="small", color="muted")
    for j in range(2):
        c.text((X0 + j * W + W / 2, Y0 + H + 0.05), cols[j], pos="above", size="small")
    c.label((X0 + W / 2, Y0 - H - 0.05), num(TABLE[0][0] + TABLE[1][0]), pos="below", size="small")
    c.label((X0 + 1.5 * W, Y0 - H - 0.05), num(TABLE[0][1] + TABLE[1][1]), pos="below", size="small", color="muted")
    c.label((X0 + 2 * W + 0.1, Y0 - H - 0.05), num(N), pos="below right", size="small", color="muted")
    c.label((X0 - 0.05, Y0 - 1.75 * H), r"\mathbb{P}(I \mid T) = 95/590 \approx 0.161", pos="right",
            size="footnotesize")
