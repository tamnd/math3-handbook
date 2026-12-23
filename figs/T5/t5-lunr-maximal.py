"""T5, Chapter 6, fig:lunr-maximal. The tower K, K^ur, the maximal tame extension, and the algebraic closure.

A schematic figure: four levels, with the value group and the residue field of each field.
"""

from mhb.figlib import FULL, figure

ROWS = [("K", r"\mathbb{Z}", r"\mathbb{F}_q"),
        (r"K^{ur} = K(\zeta_m : p \nmid m)", r"\mathbb{Z}", r"\bar{\mathbb{F}}_q"),
        (r"K^{ur}(\sqrt[m]{\pi} : p \nmid m)", r"\{\frac am : p \nmid m\}", r"\bar{\mathbb{F}}_q"),
        (r"\bar K", r"\mathbb{Q}", r"\bar{\mathbb{F}}_q")]
STEPS = ["unramified", "tame, totally ramified", "degrees are powers of $p$"]
CHANGE = [2, 1, 1]
for i, col in enumerate(CHANGE):
    assert ROWS[i][col] != ROWS[i + 1][col] and ROWS[i][3 - col] == ROWS[i + 1][3 - col]

ALT = ("A tower of four fields. At the bottom K, with the value group Z and the residue field F_q. Above it K^ur, "
       "with the value group Z and the algebraic closure of F_q. Above it the field with all roots of pi of order "
       "prime to p, whose value group is the set of the fractions a/m with m prime to p. At the top the algebraic "
       "closure of K, with the value group Q. The steps have the words unramified, tame and totally ramified, and "
       "degrees are powers of p.")


@figure("t5-lunr-maximal", size=(FULL, 2.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.0, 11.2, -0.45, 7.2)
    c.text((5.6, 6.85), "value group", size="footnotesize", color="muted", gap=0)
    c.text((9.3, 6.85), "residue field", size="footnotesize", color="muted", gap=0)
    for i, (name, value, residue) in enumerate(ROWS):
        y = 2.0 * i
        c.label((0, y), name, pos="center", size="small", gap=0)
        new = CHANGE[i - 1] if i else 0
        c.label((5.6, y), value, pos="center", size="small", color="accent" if new == 1 else "ink", gap=0)
        c.label((9.3, y), residue, pos="center", size="small", color="accent" if new == 2 else "ink", gap=0)
        if i < 3:
            c.segment((0, y + 0.5), (0, y + 1.5), color="ink", width=0.9)
            c.text((0.12, y + 1.0), STEPS[i], pos="right", size="footnotesize", color="muted")
