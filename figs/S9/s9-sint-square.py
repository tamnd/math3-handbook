"""S9, Chapter 8, fig:sint-square. Two years of compound interest as an area: a square of side 1 + r is 1 (the
principal), two strips r (the interest on the principal in each year) and a small square r times r (the interest on
the first interest). Drawn with r = 0.3 so that the small square shows."""

from mhb.figlib import FULL, figure
from s9kit_sint import INTEREST, ON_INTEREST, PRINCIPAL

R = 0.3
S = 2.6


@figure("s9-sint-square", size=(FULL, 1.9), alt="A square of side 1 plus r cut into a unit square, two strips of 1 by r, and a small corner square of r by r.")
def square(c):
    s, r = S, R * S
    rect = lambda x0, y0, x1, y1, f: c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.8, fill=f)  # noqa: E731
    rect(0, 0, s, s, PRINCIPAL)
    rect(s, 0, s + r, s, INTEREST)
    rect(0, s, s, s + r, INTEREST)
    rect(s, s, s + r, s + r, ON_INTEREST)
    c.label((s / 2, s / 2), "1", size="normalsize")
    c.label((s + r / 2, s / 2), "r", size="small")
    c.label((s / 2, s + r / 2), "r", size="small")
    c.label((s + r / 2, s + r / 2 - 0.06), "r^2", size="small")  # a little low, so the exponent clears the top edge
    c.brace((s, -0.15), (0, -0.15), "1", size="small")
    c.brace((s + r, -0.15), (s, -0.15), "r", size="small")
    c.brace((s + r + 0.15, s), (s + r + 0.15, 0), "1", size="small")
    c.brace((s + r + 0.15, s + r), (s + r + 0.15, s), "r", size="small")
