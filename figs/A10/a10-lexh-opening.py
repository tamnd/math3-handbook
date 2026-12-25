"""A10, Chapter 2, fig:lexh-opening. The homology of 0 -> Z -2-> Z -0-> Z -> 0 and of its reduction modulo 2.

The program finds both homologies from the two entries of the differential, and the arrows show the short exact
sequence 0 -> H_i(C)/2 -> H_i(C/2C) -> 2-torsion of H_{i-1}(C) -> 0.
"""

from mhb.figlib import FULL, figure

D = {2: 2, 1: 0}         # d: C_i -> C_{i-1}, all three terms are Z


def homology(i):
    """(rank, order of the torsion) of H_i(C)."""
    cycles = 1 if D.get(i, 0) == 0 else 0
    image = D.get(i + 1, 0)
    return (cycles, 1) if image == 0 else (0, abs(image))


H = {i: homology(i) for i in range(3)}
assert H == {0: (1, 1), 1: (0, 2), 2: (0, 1)}
DIM = {i: 1 - (D.get(i, 0) % 2) - (D.get(i + 1, 0) % 2) for i in range(3)}
assert DIM == {0: 1, 1: 1, 2: 1}
own = {i for i, (r, t) in H.items() if r or t % 2 == 0}
above = {i + 1 for i, (r, t) in H.items() if t % 2 == 0}
assert own == {0, 1} and above == {2}

NAME = {(1, 1): r"\mathbb{Z}", (0, 2): r"\mathbb{Z}/2", (0, 1): "0"}
ALT = ("Two columns of groups in the degrees 0, 1 and 2. The left column is the homology of C: Z, Z/2 and 0. The right "
       "column is the homology of C/2C: Z/2 in each degree. Arrows go from Z to Z/2 in degree 0 and from Z/2 to Z/2 "
       "in degree 1. A colored arrow goes from Z/2 in degree 1 of the left column up to the colored group Z/2 in "
       "degree 2 of the right column.")
W, DY = 3.0, 0.62


@figure("a10-lexh-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    c.label((0, 3 * DY - 0.05), "H_i(C)", pos="center")
    c.label((W, 3 * DY - 0.05), "H_i(C/2C)", pos="center")
    for i in range(3):
        y = i * DY
        c.label((-1.0, y), f"i = {i}", pos="center", color="muted")
        c.label((0, y), NAME[H[i]], pos="center", color="muted" if H[i] == (0, 1) else "ink")
        c.label((W, y), r"\mathbb{Z}/2", pos="center", color="accent" if i in above else "ink")
        if i in own:
            c.arrow((0.35, y), (W - 0.4, y), width=0.7)
        if i in above:
            c.arrow((0.35, y - DY + 0.06), (W - 0.4, y - 0.04), color="accent", width=1.0)
