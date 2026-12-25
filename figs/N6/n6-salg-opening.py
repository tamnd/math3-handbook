"""N6, Chapter 2, fig:salg-opening. Eight points in three cells, and the eight unions of cells.

Left: the set {1, ..., 8} cut into the cells A = {1, 2, 3}, B = {4, 5} and C = {6, 7, 8}. Right: the unions of
cells, ordered by inclusion as the corners of a cube: the empty set at the bottom, then A, B, C, then the unions of
two cells, then the whole set. These eight sets are the sigma-algebra that the three cells generate.

The program checks that the eight unions are closed under complement and union, and that each line of the diagram
joins a set to a set with one more cell.
"""

from itertools import combinations

from mhb.figlib import FILL, FULL, figure, tint

CELLS = {"A": {1, 2, 3}, "B": {4, 5}, "C": {6, 7, 8}}
OMEGA = set(range(1, 9))
UNIONS = {}
for k in range(4):
    for names in combinations("ABC", k):
        UNIONS["".join(names)] = frozenset().union(*(CELLS[n] for n in names))
FAMILY = set(UNIONS.values())
assert len(FAMILY) == 8
assert all(frozenset(OMEGA - s) in FAMILY for s in FAMILY)
assert all(s | t in FAMILY for s in FAMILY for t in FAMILY)

POS = {"": (0, 0), "A": (-1.2, 1), "B": (0, 1), "C": (1.2, 1), "AB": (-1.2, 2), "AC": (0, 2), "BC": (1.2, 2),
       "ABC": (0, 3)}
NAME = {"": r"\emptyset", "A": "A", "B": "B", "C": "C", "AB": r"A \cup B", "AC": r"A \cup C",
        "BC": r"B \cup C", "ABC": r"X"}
EDGES = [(s, t) for s in POS for t in POS if len(t) == len(s) + 1 and set(s) <= set(t)]
assert len(EDGES) == 12
DOTS = {1: (0.0, 0.6), 2: (0.5, 1.0), 3: (0.3, 0.1), 4: (1.3, 0.8), 5: (1.6, 0.2), 6: (2.4, 1.0), 7: (2.9, 0.5),
        8: (2.5, 0.0)}
BOX = {"A": (-0.35, -0.3, 0.85, 1.35), "B": (1.0, -0.15, 1.95, 1.15), "C": (2.1, -0.35, 3.25, 1.35)}
ALT = ("(a) Rounded boxes A with the points 1, 2, 3, B with 4, 5, and C with 6, 7, 8. (b) A cube-shaped diagram: "
       "the empty set at the bottom, A, B, C above it, then A union B, A union C, B union C, and X at the top, "
       "joined by lines.")


OPTS = dict(size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="equal", ratios=(1.0, 1.0))


@figure("n6-salg-opening", alt=ALT, **OPTS)
def opening(a, b):
    for name, (x0, y0, x1, y1) in BOX.items():
        a.rounded_rect(x0, y0, x1, y1, 0.3, color="accent", width=0.6, fill=tint("accent", 0.88), layer=FILL)
        a.label(((x0 + x1) / 2, y1), name, pos="above", color="accent")
    for k, p in DOTS.items():
        a.point(p, str(k), pos="right", size="footnotesize")
    a.caption = r"$X$ in three cells"
    for s, t in EDGES:
        b.segment(POS[s], POS[t], color="muted", width=0.5)
    for key, p in POS.items():
        b.label(p, NAME[key], pos="center", size="footnotesize", halo=True)
    b.caption = "the unions of cells"
