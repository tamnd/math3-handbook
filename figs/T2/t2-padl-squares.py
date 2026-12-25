"""T2, Chapter 11, fig:padl-squares. The classes of units in Z_7 and Z_2 that consist of squares.

The program squares all units modulo 7^4 and modulo 2^10 and checks that a class either contains all or none of them.
"""

from mhb.figlib import FULL, figure, tint


def square_classes(p, k, n):
    """The classes modulo p^k of units that are squares modulo p^n; every class must be full or empty."""
    q = p ** n
    squares = {x * x % q for x in range(q) if x % p}
    full = []
    for a in range(p ** k):
        if a % p:
            cls = set(range(a, q, p ** k))
            assert cls <= squares or not cls & squares
            if cls <= squares:
                full.append(a)
    return full


SEVEN, TWO = square_classes(7, 1, 4), square_classes(2, 3, 10)
assert SEVEN == [1, 2, 4] and TWO == [1]

ALT = ("Two bars. The upper bar has six cells for the units of the 7-adic integers with the first digit 1 to 6, and "
       "the cells 1, 2 and 4 are filled. The lower bar has four cells for the units of the 2-adic integers of the "
       "classes 1, 3, 5 and 7 modulo 8, with the digits 1 0 0, 1 1 0, 1 0 1 and 1 1 1, and only the first is filled.")


@figure("t2-padl-squares", size=(FULL, 1.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.6, 12.1, -2.75, 1.1)
    for y, cells, good, name in ((0, range(1, 7), SEVEN, r"p = 7"), (-2.0, (1, 3, 5, 7), TWO, r"p = 2")):
        w = 12 / len(cells)
        for i, a in enumerate(cells):
            c.polygon([(i * w, y), (i * w + w, y), (i * w + w, y + 1), (i * w, y + 1)], color="ink", width=0.7,
                      fill=tint("accent", 0.7) if a in good else None)
            c.label((i * w + w / 2, y + 0.5), str(a), pos="center", size="footnotesize")
            if y:
                d = r",\,".join(str(a >> j & 1) for j in range(3))
                c.label((i * w + w / 2, y), d, pos="below", size="scriptsize", color="muted")
        c.label((-0.3, y + 0.75), name, pos="left", size="footnotesize")
        c.label((-0.3, y + 0.32), r"\text{mod }" + ("8" if y else "7"), pos="left", size="scriptsize", color="muted")
    c.text((-0.3, -2.2), "digits", pos="left", size="scriptsize", color="muted")
