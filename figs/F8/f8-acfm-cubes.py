"""F8, Chapter 5, fig:acfm-cubes. The map x -> x^3 on F_5, F_7 and F_11.

The program computes the three tables of cubes. It checks that the map is a bijection on F_5 and F_11, where 3 does not
divide p - 1, and that on F_7 the values are 0, 1 and 6 and four elements have no preimage.
"""

from mhb.figlib import FULL, figure

TABLES = {p: [pow(a, 3, p) for a in range(p)] for p in (5, 7, 11)}
assert TABLES[5] == [0, 1, 3, 2, 4] and TABLES[7] == [0, 1, 1, 6, 1, 6, 6]
for p in (5, 11):
    assert sorted(TABLES[p]) == list(range(p)) and (p - 1) % 3 != 0
assert set(TABLES[7]) == {0, 1, 6} and 7 - len(set(TABLES[7])) == 4

ALT = ("Three panels. In each, two columns of dots numbered 0 to p - 1 and an arrow from a on the left to a^3 on the "
       "right. For p = 5 and p = 11 each right dot gets one arrow. For p = 7 the arrows go only to 0, 1 and 6, and the "
       "right dots 2, 3, 4 and 5 are hollow.")


@figure("f8-acfm-cubes", size=(FULL * 0.95, 3.0), panels=3, alt=ALT)
def cubes(*cs):
    for c, (p, table) in zip(cs, TABLES.items()):
        dy = 0.32
        hit = set(table)
        for a in range(p):
            y = -dy * a
            c.point((0, y), r=1.8)
            c.label((0, y), str(a), pos="left", size="scriptsize", gap=3)
            c.point((1.6, y), r=1.8, color="accent", hollow=a not in hit)
            c.label((1.6, y), str(a), pos="right", size="scriptsize", gap=3, color="accent")
        for a, v in enumerate(table):
            c.arrow((0.08, -dy * a), (1.52, -dy * v), color="accent", width=0.5)
        c.point((0.8, -dy * 10.5), r=0.1, color="white")
        c.caption = rf"$\mathbb{{F}}_{{{p}}}$"
