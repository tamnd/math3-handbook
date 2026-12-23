"""T5, Chapter 4, fig:lcdv-equal. The digits 3, 4 and 4, 3 added in F_5((t)) and in Q_5.

The program adds with and without carries and checks the result 23 + 19 = 42 = 2 + 3*5 + 1*25.
"""

from mhb.figlib import FULL, figure, tint

A, B = [3, 4], [4, 3]
PLAIN = [(a + b) % 5 for a, b in zip(A, B)]
CARRY, TOTAL, c0 = [], [], 0
for a, b in zip(A + [0], B + [0]):
    CARRY.append(c0)
    c0, d = divmod(a + b + c0, 5)
    TOTAL.append(d)
assert PLAIN == [2, 2] and TOTAL == [2, 3, 1] and CARRY == [0, 1, 1] and c0 == 0
assert sum(d * 5 ** i for i, d in enumerate(TOTAL)) == 23 + 19 == 42

ALT = ("Two additions of digits, lowest digit first. Left the columns are 1 and t: 3, 4 plus 4, 3 gives 2, 2. Right the "
       "columns are 1, 5 and 25: 3, 4 plus 4, 3 gives 2, 3, 1. Two arrows lead from a column to the carry 1 in the next "
       "column.")


@figure("t5-lcdv-equal", size=(FULL * 0.85, 2.0), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.0, 11.3, -4.6, 1.5)

    def cell(x, y, d, filled=False):
        c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="muted", width=0.5,
                  fill=tint("accent", 0.72) if filled else None)
        c.label((x + 0.5, y + 0.5), str(d), pos="center", size="small")

    for x0, heads, total, name in ((0.6, ["1", "t"], PLAIN, r"\mathbb{F}_5((t))"),
                                   (6.6, ["1", "5", "5^2"], TOTAL, r"\mathbb{Q}_5")):
        n = len(heads)
        c.label((x0 + n / 2, 1.1), name, pos="center", size="footnotesize")
        for i, h in enumerate(heads):
            c.label((x0 + i + 0.5, 0.28), h, pos="center", size="scriptsize", color="muted")
        for i in range(2):
            cell(x0 + i, -1.1, A[i])
            cell(x0 + i, -2.1, B[i])
        c.label((x0 - 0.35, -1.6), "+", pos="center", size="small")
        c.segment((x0 - 0.2, -3.3), (x0 + n + 0.2, -3.3), color="ink", width=1.0)
        for i, d in enumerate(total):
            cell(x0 + i, -4.5, d, True)
        if n == 3:
            for i in (1, 2):
                c.arrow((x0 + i - 0.62, -2.25), (x0 + i + 0.28, -2.68), color="accent", width=1.0)
                c.label((x0 + i + 0.5, -2.72), str(CARRY[i]), pos="center", size="small", color="accent")
            c.text((x0 + 3.2, -2.72), "carry", pos="right", size="scriptsize", color="muted")
