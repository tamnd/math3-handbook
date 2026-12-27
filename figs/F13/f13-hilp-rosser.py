"""F13, Chapter 1, fig:hilp-rosser. The search of Rosser along the list of proofs. The program runs the search on two
small lists: in the first one a proof of A comes first, in the second one A is 0 = 1 and a proof of not A stands at the
place k. It draws the lists that it checked.
"""

from mhb.figlib import FULL, figure, tint

# what each place of the list proves: "A", "not A", or None for something else (or for a number that codes no proof)
UPPER = [None, None, None, None, "A", None, None, None]
LOWER = [None, None, None, None, None, "not A", None, None]


def search(row):
    """The first place with a proof of A or of not A, and what it proves."""
    for i, s in enumerate(row):
        if s:
            return i, s
    return None


assert search(UPPER) == (4, "A")
K = search(LOWER)[0]
assert search(LOWER) == (K, "not A") and "A" not in LOWER[:K]

HI = 2.05
ALT = ("Two rows of eight cells, each cell a possible proof, with the codes 0, 1, 2, 3 and so on over the cells. In the "
       "upper row the cell with the code 4 is dark and has the letter A. An arrow runs along the row and stops there: A "
       "has a Rosser proof. In the lower row A is the equation 0 = 1. The cell with the code k has a proof of not A, "
       "and the arrow stops there. The cells before it have a cross: PA checks that they are no proofs of 0 = 1. So "
       "0 = 1 has no Rosser proof.")


@figure("f13-hilp-rosser", size=(FULL, HI), alt=ALT)
def rosser(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, d, h = 1.7, 0.92, 0.62
    for row, y, title, stop in ((UPPER, 2.95, "any $A$", 4), (LOWER, 0.75, "$A$ is $0 = 1$", K)):
        c.text((0.02, y + h / 2), title, pos="right", size="footnotesize", gap=0)
        for i, s in enumerate(row):
            x = x0 + i * d
            hit = s is not None
            c.polygon([(x, y), (x + d, y), (x + d, y + h), (x, y + h)], color="muted", width=0.5,
                      fill=tint("accent", 0.75) if hit else "white")
            if hit:
                c.label((x + d / 2, y + h / 2), "A" if s == "A" else r"\neg A", pos="center", size="small")
            elif row is LOWER and i < stop:
                c.label((x + d / 2, y + h / 2), r"\times", pos="center", size="small", color="muted")
            lab = "k" if row is LOWER and i == K else str(i)
            if row is UPPER or i < 3 or i == K:
                c.label((x + d / 2, y + h), lab, pos="above", size="scriptsize", color="muted", gap=1.5)
            elif i == 3:
                c.label((x + d, y + h + 0.17), r"\cdots", pos="center", size="scriptsize", color="muted")
        end = x0 + len(row) * d
        c.label((end + 0.25, y + h / 2), r"\cdots", pos="center", size="small", color="muted")
        c.arrow((x0, y - 0.17), (x0 + (stop + 0.5) * d, y - 0.17), color="accent", width=1.0)
        c.text((x0 + (stop + 0.6) * d, y - 0.17), "stop", pos="right", size="scriptsize", color="accent")
    end = x0 + len(UPPER) * d + 0.65
    c.text((end, 2.95 + h / 2 + 0.2), "$A$ has a", pos="right", size="footnotesize", gap=0)
    c.text((end, 2.95 + h / 2 - 0.2), "Rosser proof", pos="right", size="footnotesize", gap=0)
    c.text((end, 0.75 + h / 2 + 0.2), "$0 = 1$ has no", pos="right", size="footnotesize", gap=0)
    c.text((end, 0.75 + h / 2 - 0.2), "Rosser proof", pos="right", size="footnotesize", gap=0)
    c.brace((x0 + K * d - 0.03, 0.45), (x0 + 0.03, 0.45), "", amplitude=3)
    c.text((x0 + K * d / 2, 0.3), "$\\mathsf{PA}$ checks: no proof of $0 = 1$", pos="below", size="scriptsize", gap=0)
