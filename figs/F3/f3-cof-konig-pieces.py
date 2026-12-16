"""F3, Chapter 8, fig:cof-konig-pieces. A singular cardinal as a union of fewer, smaller pieces.

The bar stands for ℵ_ω. It is the union of the pieces A_n = ℵ_n, for n < ω: there are ω pieces, and each has size
below ℵ_ω. The widths shrink only so that the bar fits; the figure does not show sizes.
"""

from mhb.figlib import FULL, figure, tint

N = 5
WIDTHS = [1.2 * 0.75 ** n for n in range(N)]
STARTS = [sum(WIDTHS[:n]) for n in range(N)]
assert all(a > b for a, b in zip(WIDTHS, WIDTHS[1:]))

ALT = ("A long bar split into pieces A 0, A 1, A 2, A 3, A 4 and dots, of shrinking width. A brace over the whole bar "
       "says aleph omega. Under the pieces: A n has size aleph n, below aleph omega, and there are omega pieces.")


@figure("f3-cof-konig-pieces", size=(FULL * 0.75, 1.5), alt=ALT)
def konig_pieces(c):
    end = STARTS[-1] + WIDTHS[-1] + 0.6
    for n in range(N):
        x0 = STARTS[n]
        c.rounded_rect(x0, 0, x0 + WIDTHS[n] - 0.04, 0.4, 0.05, color="ink", width=0.5,
                       fill=tint("accent", 0.6 + 0.07 * n))
        c.label((x0 + WIDTHS[n] / 2, 0.2), rf"A_{n}", pos="center", size="scriptsize")
    c.label((end - 0.3, 0.2), r"\dots", pos="center", size="scriptsize")
    c.brace((0, 0.48), (end, 0.48), r"\aleph_\omega", size="footnotesize")
    c.label((end / 2, -0.3), r"|A_n| = \aleph_n < \aleph_\omega \text{ for each } n < \omega", pos="center", size="scriptsize")
