"""A10, Chapter 10, fig:grss-transgression. The pages over F_2 for a subgroup of order two in the two groups of order four."""

from mhb.figlib import FULL, figure

P, Q = 5, 4


def survivors(split):
    """The places with p + q <= 7 that no differential touches. For C_4 the map d_2 leaves the rows with odd q."""
    if split:
        return {(p, q) for p in range(9) for q in range(9)}
    source = {(p, q) for p in range(9) for q in range(9) if q % 2 == 1}
    target = {(p + 2, q - 1) for p, q in source}
    return {(p, q) for p in range(9) for q in range(9) if (p, q) not in source | target}


for n in range(8):  # the dimensions of H^n(C_4, F_2) and of H^n(C_2 x C_2, F_2)
    assert sum(p + q == n for p, q in survivors(False)) == 1
    assert sum(p + q == n for p, q in survivors(True)) == n + 1

ALT = ("Two grids of places with p from 0 to 4 and q from 0 to 3. Left, for the cyclic group of order 4: colored arrows go "
       "two steps to the right and one step down from every place in the rows q equal to 1 and 3. The places (0, 0), (1, 0), "
       "(0, 2) and (1, 2) are filled, and all others are hollow. Right, for the product of two groups of order 2: there "
       "are no arrows, and all places are filled.")
OX = 6.8


@figure("a10-grss-transgression", size=(FULL, 2.4), alt=ALT)
def transgression(c):
    for ox, split in ((0, False), (OX, True)):
        on = survivors(split)
        if not split:
            for q in (1, 3):
                for p in range(P):
                    end = 0.93 if p + 2 < P else (4.5 - p) / 2
                    a, b = (p + 0.14, q - 0.07), (p + 2 * end, q - end)
                    if p + 2 < P:
                        c.arrow(a, b, color="accent", width=1.0)
                    else:
                        c.segment(a, b, color="accent", width=1.0)
        for p in range(P):
            for q in range(Q):
                c.point((ox + p, q), r=2.5, hollow=(p, q) not in on)
            c.label((ox + p, -0.5), str(p), pos="center", size="footnotesize")
        for q in range(Q):
            c.label((ox - 0.6, q), str(q), pos="center", size="footnotesize")
        c.label((ox + P - 0.3, -0.5), "p", pos="center")
        c.label((ox - 0.6, Q - 0.45), "q", pos="center")
    c.label((2, -1.15), "C_4", pos="center")
    c.label((OX + 2, -1.15), r"C_2 \times C_2", pos="center")
