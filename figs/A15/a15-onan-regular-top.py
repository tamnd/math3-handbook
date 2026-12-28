"""A15, Chapter 10, fig:onan-regular-top. The five diagonals under a translation and under y_1 -> 2 y_1.

The program checks that after the translation points with equal marks lie on one diagonal, and that after the other map no two
points with equal marks do."""

from mhb.figlib import figure

PTS = [(x, y) for x in range(5) for y in range(5)]
MARK = {p: (p[0] - p[1]) % 5 for p in PTS}


def moved(f):
    """The marks after the permutation f: the mark of p is now at f(p)."""
    return {f(p): MARK[p] for p in PTS}


SHIFT, TWICE = moved(lambda p: ((p[0] + 1) % 5, p[1])), moved(lambda p: (2 * p[0] % 5, p[1]))
assert len(SHIFT) == len(TWICE) == 25
for m in range(5):
    assert len({MARK[p] for p in PTS if SHIFT[p] == m}) == 1
    assert len({MARK[p] for p in PTS if TWICE[p] == m}) == 5

ALT = ("Two square arrays of 25 digits. Left, the rows from the bottom to the top are 4 0 1 2 3, then 3 4 0 1 2, then 2 3 4 0 1, "
       "then 1 2 3 4 0, then 0 1 2 3 4. The shaded digits 0 lie on one diagonal, which is broken at the edge. Right, the rows "
       "from the bottom to the top are 0 3 1 4 2, then 4 2 0 3 1, then 3 1 4 2 0, then 2 0 3 1 4, then 1 4 2 0 3. The shaded "
       "digits 0 do not lie on one diagonal.")
for table, rows in ((SHIFT, "40123 34012 23401 12340 01234"), (TWICE, "03142 42031 31420 20314 14203")):
    assert ["".join(str(table[x, y]) for x in range(5)) for y in range(5)] == rows.split()


@figure("a15-onan-regular-top", size=(4.8, 2.3), panels=2, alt=ALT)
def regular(a, b):
    a.caption, b.caption = r"$(y_1, y_2) \mapsto (y_1 + 1, y_2)$", r"$(y_1, y_2) \mapsto (2y_1, y_2)$"
    for c, table in ((a, SHIFT), (b, TWICE)):
        for (x, y), m in table.items():
            if m == 0:
                c.region([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)], k=0.7)
            c.label((x, y), str(m), pos="center", size="footnotesize")
        for k in range(6):
            c.segment((-0.5, k - 0.5), (4.5, k - 0.5), color="muted", width=0.5)
            c.segment((k - 0.5, -0.5), (k - 0.5, 4.5), color="muted", width=0.5)
