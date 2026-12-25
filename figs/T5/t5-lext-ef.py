"""T5, Chapter 5, fig:lext-ef. The basis w_i Pi^j of the integers of Q_2(cbrt 2, zeta) as a table with e = 3 and f = 2.

The program checks that x^2 + x + 1 has no root modulo 2, so that 1 and zeta are a basis of the residue field.
"""

from mhb.figlib import FULL, figure, tint

assert all((x * x + x + 1) % 2 for x in range(2))
E, F = 3, 2
assert E * F == 6

CELLS = [["1", r"\zeta"], [r"\sqrt[3]2", r"\zeta\sqrt[3]2"], [r"\sqrt[3]4", r"\zeta\sqrt[3]4"], ["2", r"2\zeta"]]
LEVEL = ["0", r"\frac13", r"\frac23", "1"]

ALT = ("A table with two columns for the classes of 1 and zeta and three rows for the levels 0, 1/3 and 2/3. The entries "
       "are 1 and zeta, then the cube root of 2 and zeta times it, then the cube root of 4 and zeta times it. A dashed "
       "fourth row at the level 1 has 2 and 2 zeta.")


@figure("t5-lext-ef", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.6, 8.8, -4.15, 1.25)
    for r, row in enumerate(CELLS):
        inside = r < E
        for i, name in enumerate(row):
            x0, y1 = 2.6 * i, -r - (0.0 if inside else 0.12)
            c.polygon([(x0, y1 - 1), (x0 + 2.6, y1 - 1), (x0 + 2.6, y1), (x0, y1)], color="accent" if inside else "muted",
                      width=0.9 if inside else 0.6, dash="solid" if inside else "dashed",
                      fill=tint("accent", 0.8) if inside else None)
            c.label((x0 + 1.3, y1 - 0.5), name, pos="center", size="small", color="ink" if inside else "muted")
        c.label((-0.2, y1 - 0.5), "v = " + LEVEL[r], pos="left", size="footnotesize", color="ink" if inside else "muted")
    c.brace((0, 0.1), (5.2, 0.1), "f = 2", size="footnotesize")
    c.brace((5.35, 0), (5.35, -3), "e = 3", size="footnotesize")
    c.label((5.5, -3.62), r"= 2 \cdot \text{first row}", pos="right", size="footnotesize", color="muted")
