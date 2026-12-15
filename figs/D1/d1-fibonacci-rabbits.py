"""D1, Chapter 6, fig:rec-rabbits. The rabbits of Leonardo of Pisa for the first six months.

A row is a month. A hollow dot is a young pair and a filled dot is a pair old enough to breed. A grey line joins a
pair to itself one month later, and an accent line joins a breeding pair to the young pair it has that month. The
method: the program grows the list of pairs month by month by the rule of the text, keeps each young pair next to
its parent, and checks that month n has F_n pairs, of which F_{n-1} breed.
"""

from mhb.figlib import WIDE, figure, style

MONTHS = 6
ROWS = [[("young", None)]]          # a pair is (age, index of the same pair in the month before)
for m in range(1, MONTHS):
    row = []
    for i, (age, _) in enumerate(ROWS[-1]):
        row.append(("adult", i))
        if age == "adult":
            row.append(("young", -1 - i))   # a negative index marks a newborn, with its parent
    ROWS.append(row)

F = [0, 1]
while len(F) < MONTHS + 2:
    F.append(F[-1] + F[-2])
for m, row in enumerate(ROWS, start=1):
    assert len(row) == F[m]
    assert sum(1 for a, _ in row if a == "adult") == F[m - 1]

DX, DY = 0.42, 0.34

ALT = ("Six rows of dots for months 1 to 6, with 1, 1, 2, 3, 5 and 8 dots. Hollow dots are young pairs and filled "
       "dots are breeding pairs. Lines go down from each pair to the same pair and to its newborn pair in the next "
       "row. The counts are written on the right.")


@figure("d1-fibonacci-rabbits", size=(WIDE, 2.2), alt=ALT)
def rabbits(c):
    xs = []
    for m, row in enumerate(ROWS):
        xs.append([(k - (len(row) - 1) / 2) * DX for k in range(len(row))])
    for m in range(1, MONTHS):
        for k, (age, j) in enumerate(ROWS[m]):
            if j >= 0:
                c.segment((xs[m - 1][j], -(m - 1) * DY), (xs[m][k], -m * DY), color="muted", width=style.CTRL)
            else:
                c.segment((xs[m - 1][-1 - j], -(m - 1) * DY), (xs[m][k], -m * DY), color="accent",
                          width=style.VECTOR)
    for m, row in enumerate(ROWS):
        for k, (age, _) in enumerate(row):
            c.point((xs[m][k], -m * DY), r=2.2, hollow=(age == "young"))
        c.text((-4 * DX - 0.25, -m * DY), f"month {m + 1}", pos="left", size="footnotesize")
        c.label((4 * DX + 0.25, -m * DY), rf"F_{m + 1} = {len(row)}", pos="right", size="footnotesize")
