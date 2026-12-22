"""P4, Chapter 8, fig:brp-map. The chapter in one diagram: three cases of the mean m, and three parts for all cases.

The program checks that the boxes do not overlap.
"""

from mhb.figlib import FULL, figure

W, H, GAP = 4.5, 1.35, 0.35
TOP = [(r"m < 1", "dies fast", r"\mathbb{P}(Z_n > 0) \le m^n"),
       (r"m = 1", "dies slowly", r"\mathbb{P}(Z_n > 0) \approx 2/(\sigma^2 n)"),
       (r"m > 1", "can live forever", r"Z_n \approx W m^n")]
LOW = [("total progeny", r"n \, \mathbb{P}(N = n) = \mathbb{P}(S_n = n - 1)"),
       ("several types", r"\rho(M) \text{ in place of } m"),
       ("epidemics", r"R_0 \text{ in place of } m")]
XS = [i * (W + GAP) for i in range(3)]
assert all(y - x > W for x, y in zip(XS, XS[1:]))

ALT = ("Two rows of three boxes. The top row has the cases m < 1, a line dies fast, m = 1, it dies slowly, and m > 1, "
       "it can live forever, each with a formula for the survival or the size. The bottom row has the boxes total "
       "progeny, several types and epidemics, each with one formula.")


@figure("p4-brp-map", size=(FULL, 2.1), aspect="equal", alt=ALT)
def chapter_map(c):
    y1, y2 = 0.0, -1.95
    c.view(-W / 2 - 0.1, XS[2] + W / 2 + 0.1, y2 - 0.75, 0.8)
    for x, (case, words, formula) in zip(XS, TOP):
        c.rounded_rect(x - W / 2, y1 - H / 2, x + W / 2, y1 + H / 2, 0.12, color="series1", width=0.6)
        c.text((x, y1 + 0.3), f"${case}$: {words}", size="footnotesize")
        c.label((x, y1 - 0.28), formula, pos="center", size="footnotesize")
    for x, (words, formula) in zip(XS, LOW):
        c.rounded_rect(x - W / 2, y2 - H / 2, x + W / 2, y2 + H / 2, 0.12, color="series2", width=0.6)
        c.text((x, y2 + 0.3), words, size="footnotesize")
        c.label((x, y2 - 0.28), formula, pos="center", size="footnotesize")
