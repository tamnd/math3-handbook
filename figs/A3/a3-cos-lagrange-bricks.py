"""A3, Chapter 2, fig:cos-lagrange-bricks. Z/12 cut into the cosets of a subgroup, two ways.

The twelve elements of Z/12 are laid out as a wall. Each row is one coset a + H, and all rows have |H| cells, so the
number of rows is the index [G : H] = 12/|H|. On the left H = <4> = {0, 4, 8}, with four cosets of three elements; on
the right H = <3> = {0, 3, 6, 9}, with three cosets of four elements. The program forms the cosets and checks that
they cover Z/12 without overlap.
"""

from mhb.figlib import FULL, figure, tint

N = 12


def cosets(k):
    h = sorted({k * i % N for i in range(N)})
    out = []
    for a in range(N):
        c = sorted((a + x) % N for x in h)
        if c not in out:
            out.append(c)
    return h, out


WALLS = [cosets(4), cosets(3)]
for h, cs in WALLS:
    assert sorted(x for c in cs for x in c) == list(range(N)) and len(cs) * len(h) == N

ALT = ("Two walls of numbered cells. The left wall has four rows of three cells: 0 4 8, 1 5 9, 2 6 10, 3 7 11, with "
       "the first row shaded as the subgroup. The right wall has three rows of four cells: 0 3 6 9, 1 4 7 10, 2 5 8 "
       "11. A line beside each wall marks the number of rows as the index, and a line above it marks the length of a "
       "row as the order of the subgroup.")


def wall(c, h, cs):
    w, r = len(h), len(cs)
    for i, co in enumerate(cs):
        y = r - 1 - i
        fill = tint("series1", 0.6) if i == 0 else tint("series1", 0.88 if i % 2 else 0.94)
        for j, x in enumerate(co):
            c.polygon([(j, y), (j + 1, y), (j + 1, y + 1), (j, y + 1)], fill=fill, color="white", width=1.2)
            c.label((j + 0.5, y + 0.5), str(x), pos="center", size="footnotesize")
        name = "H" if i == 0 else f"{co[0]} + H"
        c.label((w + 0.15, y + 0.5), name, pos="right", size="footnotesize")
    c.segment((-0.25, 0), (-0.25, r), color="muted", width=0.5)
    c.label((-0.3, r / 2), f"[G : H] = {r}", pos="left", size="footnotesize")
    c.segment((0, r + 0.2), (w, r + 0.2), color="muted", width=0.5)
    c.label((w / 2, r + 0.25), rf"\lvert H\rvert = {w}", pos="above", size="footnotesize")


@figure("a3-cos-lagrange-bricks", size=(FULL, 2.0), panels=2, alt=ALT)
def bricks(a, b):
    wall(a, *WALLS[0])
    a.caption = r"$H = \langle 4\rangle$"
    wall(b, *WALLS[1])
    b.caption = r"$H = \langle 3\rangle$"
