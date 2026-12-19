"""P3, Chapter 1, fig:pspace-partition. The σ-algebra of a variable with three values, drawn as a partition.

Two dice give 36 outcomes (i, j). (a) X = sign(i - j) takes the values -1, 0 and 1, and its cells are the 15
outcomes below the diagonal (i > j gives X = 1), the 6 on it and the 15 above it. σ(X) has the 2^3 = 8 unions of
cells. (b) |X| merges the two outer cells, so σ(|X|) has 4 events, all in σ(X). The program counts the cells.
"""

from mhb.figlib import FULL, figure, tint

CELLS = {v: [(i, j) for i in range(1, 7) for j in range(1, 7) if (i > j) - (i < j) == v] for v in (-1, 0, 1)}
assert [len(CELLS[v]) for v in (-1, 0, 1)] == [15, 6, 15]

ALT = ("Two panels, each a six by six grid of the outcomes of two dice, the first die across and the second up. "
       "(a) The cells of the diagonal are in the accent, the cells below it are shaded grey and the cells above "
       "it are white; they are labelled X = 0, X = 1 and X = -1. (b) The same grid with the diagonal in the accent "
       "and all the other cells grey, labelled |X| = 0 and |X| = 1.")

FILL = {"accent": tint("accent", 0.7), "grey": tint("muted", 0.75), "white": "white"}


def grid(c, colour_of):
    for i in range(1, 7):
        for j in range(1, 7):
            col = FILL[colour_of(i, j)]
            c.polygon([(i - 1, j - 1), (i, j - 1), (i, j), (i - 1, j)], fill=col, color="ink", width=0.3)
    for k in range(1, 7):
        c.label((k - 0.5, 0), str(k), pos="below", size="footnotesize", gap=2)
        c.label((0, k - 0.5), str(k), pos="left", size="footnotesize", gap=2)


@figure("p3-pspace-partition", size=(FULL, 2.2), panels=2, alt=ALT)
def partition(a, b):
    grid(a, lambda i, j: "accent" if i == j else ("grey" if i > j else "white"))
    a.text((4.6, 1.3), "$X = 1$", size="footnotesize", halo=True)
    a.text((1.4, 4.7), "$X = -1$", size="footnotesize", halo=True)
    a.text((7.3, 6.5), "$X = 0$", pos="right", size="footnotesize", halo=True)
    a.arrow((7.2, 6.5), (5.7, 5.7), width=0.5)
    a.caption = r"$\sigma(X)$: three cells"
    grid(b, lambda i, j: "accent" if i == j else "grey")
    b.text((4.6, 1.3), "$|X| = 1$", size="footnotesize", halo=True)
    b.text((1.4, 4.7), "$|X| = 1$", size="footnotesize", halo=True)
    b.text((7.3, 6.5), "$|X| = 0$", pos="right", size="footnotesize", halo=True)
    b.arrow((7.2, 6.5), (5.7, 5.7), width=0.5)
    b.caption = r"$\sigma(|X|)$: two cells"
