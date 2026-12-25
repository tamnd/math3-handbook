"""A10, Chapter 2, fig:lexh-cone. The cone of f: the row A[1] above the row B, with the arrows f between them.

The program checks d d = 0 with the signs of the figure for multiplication by 3 on the complex Z -2-> Z -0-> Z, and
that the sign - on the upper row is needed.
"""

from mhb.figlib import FULL, figure

d, f = [2, 0], 3                          # the same complex for A and B, with f = 3 in each degree


def square(s):
    """The component A^{i+1} -> B^{i+2} of d d, when the upper row has the sign s."""
    return [f * s * x + x * f for x in d]


assert square(-1) == [0, 0] and any(square(1))

ALT = ("Two rows of three terms. The upper row has A^{i+1}, A^{i+2} and A^{i+3} with arrows named -d. The lower row "
       "has B^i, B^{i+1} and B^{i+2} with arrows named d. Colored arrows named f go from the first two terms of the "
       "upper row down to the next term of the lower row.")
DX, DY = 1.8, 1.05


@figure("a10-lexh-cone", size=(FULL, 2.3), alt=ALT)
def cone(c):
    up = lambda n: "i" if n == 0 else f"i+{n}"
    for k in range(3):
        c.label((k * DX, DY), f"A^{{{up(k + 1)}}}", pos="center")
        c.label((k * DX, 0), f"B^{{{up(k)}}}", pos="center")
        c.label((k * DX, -0.42), rf"\text{{degree }} {up(k)}", pos="center", color="muted", size="footnotesize")
        if k < 2:
            c.arrow((k * DX + 0.32, DY), ((k + 1) * DX - 0.34, DY), label="-d", pos="above", at=0.5)
            c.arrow((k * DX + 0.32, 0), ((k + 1) * DX - 0.34, 0), label="d", pos="below", at=0.5)
            c.arrow((k * DX + 0.26, DY - 0.17), ((k + 1) * DX - 0.28, 0.17), color="accent", width=1.1, label="f",
                    pos="above right", at=0.5)
    for y, name in ((DY, "A[1]"), (0, "B")):
        c.label((-0.85, y), name, pos="center", color="muted")
