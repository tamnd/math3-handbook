"""G14, Chapter 2, fig:cech-line. The powers of t in the sections of O(m) over the two pieces of the line.

Over U_0 the exponent e is at least 0, and over U_1 it is at most m. The program checks the numbers of powers that
belong to both sets and to neither.
"""

from mhb.figlib import FULL, figure

LOW, HIGH = -6, 5
CASES = (2, -1, -4)
COUNT = {2: (3, 0), -1: (0, 0), -4: (0, 3)}
for m in CASES:
    both = [e for e in range(-20, 21) if 0 <= e <= m]
    neither = [e for e in range(-20, 21) if m < e < 0]
    assert (len(both), len(neither)) == COUNT[m]

ALT = ("Three pairs of rows of dots over the exponents from -6 to 5, for m = 2, m = -1 and m = -4. The upper row of a "
       "pair is filled for e at least 0, the lower row for e at most m. For m = 2 the columns 0, 1 and 2 are filled in "
       "both rows. For m = -1 each column is filled in one row. For m = -4 the columns -3, -2 and -1 are empty. "
       "Three small dots at both ends of each row show that it goes on.")


@figure("g14-cech-line", size=(FULL, 2.5), alt=ALT)
def line(c):
    for k, m in enumerate(CASES):
        y = -2.0 * k
        for e in range(LOW, HIGH + 1):
            both, neither = 0 <= e <= m, m < e < 0
            if both or neither:
                c.region([(e - 0.42, y - 0.95), (e + 0.42, y - 0.95), (e + 0.42, y + 0.4), (e - 0.42, y + 0.4)],
                         color="series1" if both else "series2", k=0.82)
            for row, filled in ((0, e >= 0), (1, e <= m)):
                p = (e, y - 0.6 * row)
                if filled:
                    c.point(p, color="ink", r=2.3)
                else:
                    c.point(p, color="muted", hollow=True, r=1.6)
        c.label((LOW - 1.45, y), "U_0", pos="left", size="small")
        c.label((LOW - 1.45, y - 0.6), "U_1", pos="left", size="small")
        c.label((LOW - 2.7, y - 0.3), f"m = {m}", pos="left")
        for row in (0, 1):
            c.label((HIGH + 0.6, y - 0.6 * row), r"\cdots", pos="right", size="small", color="muted")
            c.label((LOW - 0.6, y - 0.6 * row), r"\cdots", pos="left", size="small", color="muted")
    for e in range(LOW, HIGH + 1):
        c.label((e, 0.45), f"t^{{{e}}}", pos="above", size="footnotesize")
