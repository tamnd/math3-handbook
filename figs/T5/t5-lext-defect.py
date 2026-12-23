"""T5, Chapter 5, fig:lext-defect. Levels and residue fields of K = F_3(t, u^3) and L = F_3(t, u): both are equal.

The degree is 3. The index e of the value groups and the degree f of the residue fields are 1, so the defect is 3.
"""

from mhb.figlib import FULL, figure, tint

DEGREE, E, F = 3, 1, 1
assert DEGREE // (E * F) == 3
LEVELS = [-1, 0, 1, 2]
RESIDUES = [0, 1, 2]
ELEMENTS = {-1: "t^{-1}", 0: "1", 1: "t", 2: "t^2"}

ALT = ("Two equal diagrams for the fields K and L. Each has the four levels -1, 0, 1, 2 with the elements 1/t, 1, t and "
       "t squared, and under them a row of three small boxes for the residues 0, 1, 2. An arrow between them has the text "
       "degree 3, e = 1, f = 1.")


@figure("t5-lext-defect", size=(FULL * 0.75, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.1, 11.2, -4.35, 2.0)
    for x0, name in ((0.0, r"K = \mathbb{F}_3(t, u^3)"), (7.0, r"L = \mathbb{F}_3(t, u)")):
        c.label((x0 + 1.8, 1.7), name, pos="center", size="footnotesize")
        for v in LEVELS:
            c.segment((x0, -v), (x0 + 3.6, -v), color="accent", width=1.2)
            c.label((x0 + 1.8, -v - 0.02), ELEMENTS[v], pos="above", size="scriptsize")
            c.label((x0 - 0.15, -v), str(v), pos="left", size="scriptsize", color="muted")
        for r in RESIDUES:
            x = x0 + 0.5 + 1.3 * r
            c.rounded_rect(x - 0.42, -3.85, x + 0.42, -3.05, 0.2, color="ink", width=0.8, fill=tint("ink", 0.9))
            c.label((x, -3.45), str(r), pos="center", size="footnotesize")
    c.arrow((4.2, 0.0), (6.1, 0.0), color="ink", width=1.0)
    c.text((5.1, 0.32), "degree 3", pos="center", size="scriptsize")
    c.label((5.1, -0.5), "e = 1", pos="center", size="scriptsize", color="accent")
    c.label((5.1, -3.45), "f = 1", pos="center", size="scriptsize")
