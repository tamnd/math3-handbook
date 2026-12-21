"""P2, Chapter 8, fig:perm-rank-sum (04-perm-rank-sum.md). The bus waits of Lan and Minh and their pooled ranks.

The data are those of ex:boot-two-sample in Chapter 9 (exponential samples, seed 88), in units of 10 minutes. The
top row places the 27 values on a scale from 0 to 6.5; the bottom row places their ranks 1 to 27 at equal steps, and
a thin line joins each value to its rank. The program checks that there are no ties, the rank sum W = 252 of Minh's
values and the count U = 132 of pairs with Lan's wait shorter.
"""

from mhb.figlib import FULL, figure, style

X = [0.29, 2.66, 0.59, 0.11, 0.49, 0.02, 0.60, 0.21, 0.42, 0.05, 0.88, 1.09]
Y = [1.45, 0.38, 0.81, 0.46, 3.20, 1.10, 0.66, 2.16, 0.01, 6.39, 1.14, 3.66, 1.21, 0.12, 0.75]
POOL = sorted([(v, 0) for v in X] + [(v, 1) for v in Y])
assert len({v for v, _ in POOL}) == 27
W = sum(r + 1 for r, (v, g) in enumerate(POOL) if g == 1)
U = sum(x < y for x in X for y in Y)
assert W == 252 and U == 132
SCALE = 6.5 / 27

ALT = ("Two rows. The top row is a scale of waits from 0 to 6.5 with 27 dots, hollow for Lan and filled for Minh; "
       "most dots crowd below 1.5, and the far right holds only filled dots at 2.16, 3.20, 3.66 and 6.39, with Lan's "
       "hollow 2.66 among them. The bottom row places the ranks 1 to 27 at equal steps, joined to the values by thin "
       "lines. The hollow dots fill most of the low ranks and the filled dots most of the high ranks.")


@figure("p2-perm-rank-sum", size=(FULL, 1.7), aspect="auto", alt=ALT)
def ranks(a):
    a.number_line(0, 6, step=1, y=2.0, over=0.4, arrows="->", labels=False)
    for x in range(7):
        a.label((x, 2.0), str(x), pos="below", size="footnotesize", gap=3, halo=True)
    a.label((6.5, 2.0), r"\text{wait}", pos="right", size="footnotesize")
    a.segment((0, 0), (6.5, 0), color="ink", width=style.AXIS)
    for r in (1, 5, 10, 15, 20, 25, 27):
        a.tick(((r - 0.5) * SCALE, 0), (0, 1))
        a.label(((r - 0.5) * SCALE, 0), str(r), pos="below", size="footnotesize", gap=2.6)
    a.label((6.5, 0), r"\text{rank}", pos="right", size="footnotesize")
    for r, (v, g) in enumerate(POOL):
        q = ((r + 0.5) * SCALE, 0.25)
        a.segment((v, 1.8), q, color="muted", width=style.GRID)
        a.point((v, 2.0), color="accent" if g else "ink", hollow=not g, r=1.8)
        a.point(((r + 0.5) * SCALE, 0.0), color="accent" if g else "ink", hollow=not g, r=1.8)
