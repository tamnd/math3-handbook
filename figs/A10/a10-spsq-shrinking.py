"""A10, Chapter 8, fig:spsq-shrinking. The chain of the B_r and Z_r inside the object of the first page at one place."""

from mhb.figlib import FULL, figure

Z = [4.0, 3.4, 2.8, 2.8, 2.5]
B = [0.0, 0.0, 0.6, 1.2, 1.2]
assert all(a >= b for a, b in zip(Z, Z[1:])) and all(a <= b for a, b in zip(B, B[1:])) and B[-1] < Z[-1]
NAME = ["a", "a+1", "a+2", "a+3", r"\infty"]

ALT = ("Five vertical bars of the same height for the pages a, a plus 1, a plus 2, a plus 3 and infinity. In the first bar "
       "everything is colored. In the later bars the colored part is a band in the middle. Its upper end, Z, moves down, "
       "and its lower end, B, moves up. In the last bar a smaller band is left.")


@figure("a10-spsq-shrinking", size=(FULL, 2.6), alt=ALT)
def shrinking(c):
    w = 1.3
    for i, (z, b, n) in enumerate(zip(Z, B, NAME)):
        x = 2.0 * i + (0.7 if i == 4 else 0)
        c.region([(x, b), (x + w, b), (x + w, z), (x, z)], k=0.75)
        c.polygon([(x, 0), (x + w, 0), (x + w, 4), (x, 4)], color="muted", width=0.7)
        for y in (z, b):
            c.segment((x, y), (x + w, y), color="accent", width=1.2)
        c.label((x + w / 2, (z + b) / 2), f"E_{{{n}}}", pos="center")
        if i:
            c.label((x + w / 2, z + 0.28), f"Z_{{{n}}}", pos="center", size="footnotesize")
        if b:
            c.label((x + w / 2, b - 0.3), f"B_{{{n}}}", pos="center", size="footnotesize")
    c.label((8.0, 2.0), r"\cdots", pos="center")
