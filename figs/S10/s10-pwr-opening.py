"""S10, Chapter 10, fig:pwr-opening. A cell splits in two every hour. After n hours there are 2^n cells: 2, 4, 8,
16 and 32, drawn as grids of dots, each grid twice the one before."""

from mhb.figlib import FULL, figure

S = 0.17            # the distance between two dots
SHAPES = [(1, 2), (2, 2), (2, 4), (4, 4), (4, 8)]
GAP = 0.55


@figure("s10-pwr-opening", size=(FULL, 1.6), alt="Five groups of dots, for 1 to 5 hours. The groups have 2, 4, 8, 16 and 32 dots, in grids of 1 by 2, 2 by 2, 2 by 4, 4 by 4 and 4 by 8. Under them: 2, 2 squared is 4, 2 cubed is 8, 2 to the 4 is 16, 2 to the 5 is 32.")
def opening(c):
    x = 0.0
    for n, (rows, cols) in enumerate(SHAPES, start=1):
        assert rows * cols == 2 ** n
        for i in range(cols):
            for j in range(rows):
                c.circle((x + i * S, j * S), 0.055, fill="accent", color="accent", width=0.3)
        mid = x + (cols - 1) * S / 2
        lab = "2" if n == 1 else f"2^{{{n}}} = {2 ** n}"
        c.label((mid, -0.12), lab, pos="below", size="small")
        hours = "1 hour" if n == 1 else f"{n} hours"
        c.text((mid, 3 * S + 0.18), hours, pos="above", size="footnotesize")
        x += (cols - 1) * S + GAP
