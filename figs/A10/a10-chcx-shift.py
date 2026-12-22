"""A10, Chapter 1, fig:chcx-shift. A complex C and its shift C[1] over one axis of degrees.

The columns are the degrees from -1 to 3. The term C^i stands in column i of the upper row and in column i - 1 of the
lower row, and the maps of the lower row have the opposite sign. The program builds the shift from its definition and
checks the positions and that H^i(C[1]) = H^{i+1}(C) in dimensions for a sample complex.
"""

from mhb.figlib import FULL, figure

LO, HI = 0, 3                                     # C^0, ..., C^3
shift = {i: i + 1 for i in range(LO - 1, HI)}     # C[1]^i = C^{i+1}
assert shift == {-1: 0, 0: 1, 1: 2, 2: 3}
dims, ranks = [2, 5, 4, 1], [1, 3, 0]             # a complex of vector spaces
h = [dims[i] - (ranks[i] if i < 3 else 0) - (ranks[i - 1] if i else 0) for i in range(4)]
h1 = {i: dims[shift[i]] - (ranks[shift[i]] if shift[i] < 3 else 0) - (ranks[shift[i] - 1] if shift[i] else 0)
      for i in shift}
assert all(h1[i] == h[i + 1] for i in shift)

ALT = ("Five columns for the degrees from minus 1 to 3. The upper row has the terms of C from degree 0 to degree 3, "
       "joined by arrows d. The lower row has the same terms one column further to the left, joined by arrows minus "
       "d. Coloured dashed lines join equal terms.")

DX = 1.25
YA, YB, YD = 1.2, 0.0, 1.85
G = 0.32


@figure("a10-chcx-shift", size=(FULL, 2.1), alt=ALT)
def shifted(c):
    for i in range(-1, 4):
        c.label((i * DX, YD), str(i), pos="center", size="footnotesize", color="muted")
    c.label((-1 * DX - 0.85, YA), "C", pos="center")
    c.label((-1 * DX - 0.85, YB), "C[1]", pos="center")
    for i in range(LO, HI + 1):
        c.label((i * DX, YA), f"C^{i}", pos="center")
        if i < HI:
            c.arrow((i * DX + G, YA), ((i + 1) * DX - G, YA), color="ink", width=0.7, label="d", pos="above", at=0.5)
    for i, j in shift.items():
        c.label((i * DX, YB), f"C^{j}", pos="center", color="accent")
        c.segment((j * DX - 0.2, YA - 0.22), (i * DX + 0.2, YB + 0.22), color="accent", width=0.5, dash="dashed")
        if i + 1 in shift:
            c.arrow((i * DX + G, YB), ((i + 1) * DX - G, YB), color="accent", width=0.7, label="-d", pos="below",
                    at=0.5)
