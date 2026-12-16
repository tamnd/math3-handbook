"""F2, Chapter 10, fig:pa-induction-schema. The induction schema as a column of axioms, one for each formula, each
pointing at the set that its formula defines; the definable sets are a few dots among all subsets of the model.

The program checks that each axiom in the column points at a distinct dot inside the box of subsets.
"""

from mhb.figlib import FULL, figure

FORMULAS = [r"x = x", r"0 + x = x", r"y + x = x + y", r"\exists z \, (x = z + z) \vee \dots"]
TARGETS = [(9.2, 2.7), (10.4, 2.1), (8.8, 1.4), (11.3, 0.9)]
BOX = (7.4, 0.35, 12.9, 3.3)
assert len(set(TARGETS)) == len(FORMULAS)
assert all(BOX[0] < x < BOX[2] and BOX[1] < y < BOX[3] for x, y in TARGETS)

ALT = ("Left: a column of induction axioms I phi for the formulas x = x, 0 + x = x, y + x = x + y, and a fourth "
       "formula, followed by vertical dots. Each axiom has an arrow to an accent dot inside a box on the right, "
       "labelled all subsets of M. The box also holds many grey dots for the subsets that no formula defines.")

H_IN = 1.45
GREY = [(8.0, 0.8), (8.3, 2.3), (9.7, 0.7), (9.9, 2.55), (10.9, 2.8), (11.8, 2.2), (12.3, 1.4), (10.1, 1.5),
        (12.4, 2.9), (7.9, 1.8), (11.0, 1.6), (12.1, 0.6)]
assert all(BOX[0] < x < BOX[2] and BOX[1] < y < BOX[3] for x, y in GREY)


@figure("f2-pa-induction-schema", size=(FULL, H_IN), alt=ALT)
def induction_schema(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    c.rounded_rect(*BOX, 0.3, color="muted", width=0.5)
    c.text((0.5 * (BOX[0] + BOX[2]), BOX[3]), "all subsets of M", pos="below", size="footnotesize",
           color="muted")
    for p in GREY:
        c.point(p, color="light", r=1.3)
    for i, (f, t) in enumerate(zip(FORMULAS, TARGETS)):
        y = 2.95 - 0.62 * i
        c.label((0.1, y), rf"\mathrm{{I}}_\varphi,\ \varphi: {f}", pos="right", size="footnotesize", gap=0)
        c.arrow((4.3, y), (t[0] - 0.12, t[1]), color="muted", width=0.5)
        c.point(t, color="accent", r=1.6)
    c.label((1.0, 0.3), r"\vdots", pos="center", size="footnotesize")
