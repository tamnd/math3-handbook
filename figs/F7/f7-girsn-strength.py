"""F7, Chapter 6, fig:girsn-strength. Two normalization theorems and the theories that cannot prove them.

Two columns, System T with Peano arithmetic PA and System F with second-order arithmetic PA2. Each column has the
same three rows: the theory proves the normalization of each single term; it proves that the normalization of all
terms implies its own consistency; so, by Gödel's second incompleteness theorem, it does not prove the normalization
of all terms. The program builds both columns from one template.
"""

from mhb.figlib import FULL, figure

COLUMNS = [("System T", r"\mathsf{PA}"), ("System F", r"\mathsf{PA}_2")]
ROWS = [
    (r"{P} \vdash \text{each term is SN}", "ink"),
    (r"{P} \vdash \text{all terms SN} \Rightarrow \mathrm{Con}({P})", "ink"),
    (r"{P} \nvdash \text{all terms SN}", "series1"),
]


def row(template, theory):
    return template.replace("{P}", theory)


assert row(ROWS[1][0], COLUMNS[1][1]).count(r"\mathsf{PA}_2") == 2
H = 1.9
CW = 2.45
ALT = ("Two columns. Left, System T: Peano arithmetic proves that each term is strongly normalizing; it proves that "
       "if all terms are strongly normalizing, then Peano arithmetic is consistent; an arrow marked Goedel II leads "
       "to the last row: Peano arithmetic does not prove that all terms are strongly normalizing. Right, the same "
       "three rows for System F and second-order arithmetic.")


@figure("f7-girsn-strength", size=(FULL, H), alt=ALT)
def strength(c):
    c.view(0, FULL, 0, H)
    ys = [H - 0.55, H - 1.0, 0.25]
    for j, (name, theory) in enumerate(COLUMNS):
        x0 = 0.05 + j * (CW + 0.3)
        xm = x0 + CW / 2
        c.text((xm, H - 0.15), name, pos="center", size="footnotesize")
        for (template, col), y in zip(ROWS, ys):
            c.rounded_rect(x0, y - 0.16, x0 + CW, y + 0.16, 0.05, color=col if col != "ink" else "muted",
                           width=0.5)
            c.label((xm, y), row(template, theory), pos="center", size="scriptsize", color=col)
        c.arrow((xm, ys[1] - 0.18), (xm, ys[2] + 0.18), width=0.6)
        c.text((xm + 0.08, (ys[1] + ys[2]) / 2), "Gödel II", pos="right", size="scriptsize", color="muted")
