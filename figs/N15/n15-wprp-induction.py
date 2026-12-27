"""N15, Chapter 7, fig:wprp-induction. The steps from n - 1 to n variables in the proof of thm:wprp-noetherian."""

from mhb.figlib import FULL, figure

ALT = ("Six boxes in two rows and three columns with arrows from the left to the right. The columns are the ring for "
       "n - 1 variables, the polynomials in z_n over it, and the ring for n variables. The upper boxes "
       "say Noetherian, and the lower ones say factorial. The second arrow of each row has the word division.")
H = 0.42
COLUMNS = ((0.0, 1.35), (1.95, 3.35), (4.05, 5.25))


@figure("n15-wprp-induction", size=(FULL, 1.8), alt=ALT)
def draw(c):
    for (x0, x1), head in zip(COLUMNS, (r"\mathcal{O}_{n - 1}", r"\mathcal{O}_{n - 1}[z_n]", r"\mathcal{O}_n")):
        c.label(((x0 + x1) / 2, 1.62), head, pos="center")
    for y, word in ((1.2, "Noetherian"), (0.42, "factorial")):
        for k, (x0, x1) in enumerate(COLUMNS):
            c.rounded_rect(x0, y - H / 2, x1, y + H / 2, 0.07, color="accent" if k == 2 else "ink", width=0.8)
            c.text(((x0 + x1) / 2, y), word, pos="center", size="footnotesize")
        c.arrow((COLUMNS[0][1] + 0.05, y), (COLUMNS[1][0] - 0.05, y))
        c.arrow((COLUMNS[1][1] + 0.05, y), (COLUMNS[2][0] - 0.05, y))
        c.text(((COLUMNS[1][1] + COLUMNS[2][0]) / 2, y), "division", pos="above", size="footnotesize", gap=4)
