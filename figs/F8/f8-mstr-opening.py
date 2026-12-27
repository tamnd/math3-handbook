"""F8, Chapter 1, fig:mstr-opening. The order of the even integers above the order of all integers.

The program checks that 0 and 2 are neighbors in the even integers, that 1 lies between them in the integers, and that
halving is an isomorphism of the two orders on the part that is drawn.
"""

from mhb.figlib import FULL, figure, tint

LO, HI = -4, 6
ALL = list(range(LO, HI + 1))
EVEN = [n for n in ALL if n % 2 == 0]


def between(points, x, y):
    return [z for z in points if x < z < y]


assert between(EVEN, 0, 2) == [] and between(ALL, 0, 2) == [1]
assert [n // 2 for n in EVEN] == list(range(LO // 2, HI // 2 + 1))
assert all((x < y) == (x // 2 < y // 2) for x in EVEN for y in EVEN)

ALT = ("Two horizontal rows of points. The upper row has the even integers from -4 to 6, the lower row has all "
       "integers from -4 to 6. Dashed vertical lines join each even number to itself. The part between 0 and 2 is "
       "shaded: it is empty in the upper row, and it contains the point 1 in the lower row.")


@figure("f8-mstr-opening", size=(FULL * 0.95, 1.7), alt=ALT)
def opening(c):
    top, low = 1.5, 0.0
    c.polygon([(0.18, low - 0.3), (1.82, low - 0.3), (1.82, top + 0.3), (0.18, top + 0.3)], fill=tint("accent", 0.88),
              color=tint("accent", 0.88), width=0)
    for y in (top, low):
        c.segment((LO - 0.7, y), (HI + 0.7, y), color="muted", width=0.7)
    for n in EVEN:
        c.segment((n, low), (n, top), color="muted", width=0.6, dash="dashed")
        c.point((n, top), r=2.2)
        c.label((n, top), str(n), pos="above", size="footnotesize", gap=4)
    for n in ALL:
        c.point((n, low), r=2.2, color="accent" if n == 1 else "ink")
        c.label((n, low), str(n), pos="below", size="footnotesize", gap=4, color="accent" if n == 1 else "ink")
    c.label((LO - 0.8, top), r"2\mathbb{Z}", pos="left", size="footnotesize", gap=2)
    c.label((LO - 0.8, low), r"\mathbb{Z}", pos="left", size="footnotesize", gap=2)
