"""T1, Chapter 4, fig:rcp-table. The Legendre symbols (p/q) for the odd primes up to 47.

Row p and column q hold (p/q), dark for +1 and light for -1, with the diagonal left blank. A cell whose primes are both
3 modulo 4 has an outline. Quadratic reciprocity says the table is symmetric except at the outlined cells, where the
two entries (p/q) and (q/p) are opposite. The program computes the table with Euler's criterion and checks this.
"""

from mhb.figlib import FULL, figure, tint

PR = [p for p in range(3, 48) if all(p % d for d in range(2, p))]
assert len(PR) == 14


def leg(a, p):
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


for p in PR:
    for q in PR:
        if p != q:
            sign = -1 if p % 4 == 3 and q % 4 == 3 else 1
            assert leg(p, q) == sign * leg(q, p)

ALT = ("A 14 by 14 grid with the odd primes 3 to 47 along the rows and the columns. The cell in row p and column q "
       "is dark blue when p is a square modulo q and pale when it is not; the diagonal is blank. Cells where both "
       "primes are 3 modulo 4 are outlined in orange. Away from the outlined cells the grid is symmetric about the "
       "diagonal; at the outlined cells a dark cell faces a pale one.")


@figure("t1-rcp-table", size=(FULL * 0.62, FULL * 0.62), alt=ALT)
def table(c):
    s = 0.22
    n = len(PR)
    for i, p in enumerate(PR):
        y = -i * s
        c.label((-0.05, y), str(p), pos="left", size="tiny", color="muted")
        c.label((i * s, 0.12), str(p), pos="above", size="tiny", color="muted")
        for j, q in enumerate(PR):
            x = j * s
            if p == q:
                continue
            fill = tint("series1", 0.15) if leg(p, q) == 1 else tint("series1", 0.88)
            out = "series2" if p % 4 == 3 and q % 4 == 3 else "light"
            wd = 0.7 if out == "series2" else 0.2
            c.polygon([(x - s / 2 + 0.01, y - s / 2 + 0.01), (x + s / 2 - 0.01, y - s / 2 + 0.01),
                       (x + s / 2 - 0.01, y + s / 2 - 0.01), (x - s / 2 + 0.01, y + s / 2 - 0.01)],
                      fill=fill, color=out, width=wd)
    c.text(((n - 1) * s / 2, 0.55), r"column $q$", pos="center", size="scriptsize")
    c.text((-0.55, -(n - 1) * s / 2), r"row $p$", pos="center", size="scriptsize")
