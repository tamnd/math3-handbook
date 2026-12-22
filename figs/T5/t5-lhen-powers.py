"""T5, Chapter 3, fig:lhen-powers. The squares among the units modulo 16 and the cubes among the units modulo 27.

A class is filled if all its elements are m-th powers modulo a much higher power of p. The program checks that each
class is full or empty, and that the classes of the disc |u - 1| < |m|^2 are full.
"""

from mhb.figlib import FULL, figure, tint


def powers(p, m, k, n):
    q, step = p ** n, p ** k
    good = {pow(x, m, q) for x in range(q) if x % p}
    full = []
    for a in range(step):
        if a % p:
            cls = set(range(a, q, step))
            assert cls <= good or not cls & good
            if cls <= good:
                full.append(a)
    return full


SQUARES, CUBES = powers(2, 2, 4, 12), powers(3, 3, 3, 8)
assert SQUARES == [1, 9] and CUBES == [1, 8, 10, 17, 19, 26]
DISC2 = [a for a in range(1, 16, 2) if (a - 1) % 8 == 0]
DISC3 = [a for a in range(1, 27) if a % 3 and (a - 1) % 27 == 0]
assert DISC2 == [1, 9] and DISC3 == [1]
assert set(DISC2) <= set(SQUARES) and set(DISC3) <= set(CUBES)

ALT = ("Two bars. The first has eight cells for the odd classes modulo 16. The cells 1 and 9 are filled, and both have "
       "a heavy frame. The second has eighteen cells for the units modulo 27. The cells 1, 8, 10, 17, 19 and 26 are "
       "filled, and only the cell 1 has a heavy frame.")


@figure("t5-lhen-powers", size=(FULL, 1.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.4, 18.2, -2.2, 1.2)
    rows = ((0.0, [a for a in range(16) if a % 2], SQUARES, DISC2, "16", r"p = 2,\ m = 2"),
            (-2.0, [a for a in range(27) if a % 3], CUBES, DISC3, "27", r"p = 3,\ m = 3"))
    for y, cells, good, disc, q, name in rows:
        for heavy in (False, True):
            for i, a in enumerate(cells):
                if (a in disc) != heavy:
                    continue
                c.polygon([(i, y), (i + 1, y), (i + 1, y + 1), (i, y + 1)], color="ink" if heavy else "muted",
                          width=2.0 if heavy else 0.5, fill=tint("accent", 0.65) if a in good else None)
        for i, a in enumerate(cells):
            c.label((i + 0.5, y + 0.5), str(a), pos="center", size="footnotesize")
        c.label((-0.3, y + 0.75), name, pos="left", size="scriptsize")
        c.label((-0.3, y + 0.25), r"\text{mod }" + q, pos="left", size="scriptsize", color="muted")
