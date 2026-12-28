"""F13, Chapter 12, fig:impd-accessible. An order whose accessible part is the set of the even numbers.
"""

from mhb.figlib import FULL, figure

EVEN, ODD = [0, 2, 4, 6], [7, 5, 3, 1]


def below(x, y):
    """The order of the example: first the even numbers going up, then the odd numbers going down."""
    return x < y if x % 2 == y % 2 == 0 else x > y if x % 2 == y % 2 == 1 else x % 2 == 0


assert all(below(a, b) for a, b in zip(EVEN + ODD, (EVEN + ODD)[1:]))
STAGE = {x: x // 2 for x in EVEN}
assert all(STAGE[x] == sum(below(y, x) for y in range(100)) for x in EVEN)

HI = 1.25
ALT = ("One horizontal line with numbers. On the left half are the colored points 0, 2, 4, 6 and then dots, with a brace above them that says accessible part. Below them stand their stages 0, 1, 2, 3 and dots. "
       "On the right half are first dots and then the white points 7, 5, 3, 1, with 1 at the right end. Curved arrows above them lead to the left, from 1 to 3, from 3 to 5, from 5 to 7 and from 7 into the dots. Below them stands: no stage.")


@figure("f13-impd-accessible", size=(FULL, HI), alt=ALT)
def accessible(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    y, dx = 1.75, 1.2
    left = {n: 1.35 + dx * i for i, n in enumerate(EVEN)}
    right = {n: w - 0.4 - dx * i for i, n in enumerate(reversed(ODD))}
    d1, d2 = left[EVEN[-1]] + dx, right[ODD[0]] - dx
    c.segment((left[0], y), (d1 - 0.35, y), color="muted", width=0.6)
    c.segment((d2 + 0.35, y), (right[1], y), color="muted", width=0.6)
    for x in (d1, d2):
        c.label((x, y), r"\cdots", pos="center", size="small", color="muted")
    for n, x in left.items():
        c.point((x, y), color="accent", r=2.4)
        c.label((x, y - 0.42), str(n), pos="center", size="small")
        c.label((x, 0.42), str(STAGE[n]), pos="center", size="small", color="accent")
    c.label((d1, 0.42), r"\cdots", pos="center", size="small", color="accent")
    for n, x in right.items():
        c.point((x, y), hollow=True, r=2.4)
        c.label((x, y - 0.42), str(n), pos="center", size="small")
        c.path([(x - 0.1, y + 0.16), (x - 0.35, y + 0.42), (x - dx / 2, y + 0.5), (x - dx + 0.35, y + 0.42), (x - dx + 0.12, y + 0.17)], color="ink", width=0.8, arrow="->", smooth=True)
    c.brace((left[0] - 0.15, y + 0.25), (d1 + 0.3, y + 0.25), "accessible part", math=False, color="accent", size="small")
    c.segment((0.05, 0.83), (w - 0.05, 0.83), color="light", width=0.8)
    c.text((0.05, 0.42), "stage", pos="right", size="footnotesize", color="muted", gap=0)
    c.text(((d2 + right[1]) / 2, 0.42), "no stage", size="footnotesize", color="muted")
