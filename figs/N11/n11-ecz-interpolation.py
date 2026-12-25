"""N11, Chapter 7, fig:ecz-interpolation. The way through the exponents on the line of 1/p."""

from mhb.figlib import FULL, figure

HALF, REFLECT = 0.5, (lambda s: 1 - s)
assert REFLECT(HALF) == HALF and REFLECT(1) == 0 and abs(REFLECT(1 / 1.5) - 1 / 3) < 1e-12

ALT = ("A horizontal segment from 0 to 1 for the number 1/p. A full dot at 1/2, an open circle at 1 and a cross "
       "at 0. The right half is a thick line with the word interpolation, the left half is a thick line too. An arrow "
       "goes in an arc over the dot from the right half to the left half, with the word duality.")


@figure("n11-ecz-interpolation", size=(FULL * 0.85, 1.6), aspect="auto", alt=ALT)
def draw(c):
    c.view(-0.09, 1.13, -0.6, 0.85)
    c.segment((0, 0), (1.06, 0), color="muted", width=0.7)
    c.segment((0.5, 0), (0.985, 0), color="accent", width=2.4)
    c.segment((0.015, 0), (0.5, 0), color="accent!50", width=2.4)
    for a, b in ((-0.012, -0.075), (-0.012, 0.075)):
        c.segment((a, b), (-a, -b), color="ink", width=1.1)
    c.point((0.5, 0), color="ink", r=2.6)
    c.point((1, 0), color="ink", hollow=True, r=2.6)
    arc = [(0.75 - 0.5 * i / 40, 0.12 + 0.36 * (1 - (i / 20 - 1) ** 2)) for i in range(41)]
    c.path(arc, color="ink", width=0.9, arrow="->")
    c.text((0.5, 0.66), "duality")
    c.text((0.75, -0.17), "interpolation", size="footnotesize")
    c.label((1.1, 0), r"\frac1p", pos="center")
    for x, s, w in ((0, "0", "no bound"), (0.5, r"\frac12", "Plancherel"), (1, "1", "weak bound")):
        c.label((x, -0.2), s, pos="center", size="footnotesize")
        c.text((x, -0.45), w, size="footnotesize")
