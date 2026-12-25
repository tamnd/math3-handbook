"""A10, Chapter 12, fig:dcat-opening. The group Z/2 and three of its resolutions, with the degrees."""

from mhb.figlib import FULL, figure

ALT = ("Four complexes side by side, with the degrees minus 1, 0 and 1 from bottom to top. P prime is Z plus Z in degree "
       "minus 1 with an arrow, 2 plus 1, to Z plus Z in degree 0. P is Z with an arrow, 2, to Z. The third one is Z/2 in "
       "degree 0 only. I is Q/Z in degree 0 with an arrow, 2, to Q/Z in degree 1. Horizontal arrows in degree 0 lead from "
       "each complex to the next one. The first of them is black, and the other two are colored.")
NAMES = ("P'", "P", r"\mathbb{Z}/2", "I")
TERMS = {(0, -1): r"\mathbb{Z} \oplus \mathbb{Z}", (0, 0): r"\mathbb{Z} \oplus \mathbb{Z}", (1, -1): r"\mathbb{Z}",
         (1, 0): r"\mathbb{Z}", (2, 0): r"\mathbb{Z}/2", (3, 0): r"\mathbb{Q}/\mathbb{Z}", (3, 1): r"\mathbb{Q}/\mathbb{Z}"}
MAPS = {(0, -1): r"2 \oplus 1", (1, -1): "2", (3, 0): "2"}
HALF = (0.75, 0.3, 0.45, 0.5)
DX, DY = 3.1, 1.25


@figure("a10-dcat-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    for n in (-1, 0, 1):
        c.label((-1.9, n * DY), f"{n}", pos="center", color="muted", size="small")
        c.segment((-1.5, n * DY - 0.62), (3 * DX + 0.9, n * DY - 0.62), color="light", width=0.6)
    for (k, n), t in TERMS.items():
        c.label((k * DX, n * DY), t, pos="center")
    for (k, n), t in MAPS.items():
        c.arrow((k * DX, n * DY + 0.28), (k * DX, (n + 1) * DY - 0.28), color="ink", width=0.9)
        c.label((k * DX, (n + 0.5) * DY), t, pos="right", size="small", gap=4)
    for k in range(3):
        c.arrow((k * DX + HALF[k], 0), ((k + 1) * DX - HALF[k + 1], 0), color="accent" if k else "ink", width=1.1)
    for k, t in enumerate(NAMES):
        c.label((k * DX, -2.05), t, pos="center", size="small", color="muted")
