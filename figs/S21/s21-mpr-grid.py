"""S21, Chapter 1, fig:mpr-grid. The 12 outfits of 4 shirts and 3 pairs of trousers as a rectangle of dots: one
row for each shirt, one column for each pair of trousers."""

from mhb.figlib import FULL, figure

SHIRTS = ["white", "blue", "green", "red"]
TROUSERS = ["black", "grey", "brown"]


@figure("s21-mpr-grid", size=(FULL * 0.8, 1.9), alt="A rectangle of 12 dots in 4 rows and 3 columns. The rows are labelled with the shirts white, blue, green and red, and the columns with the trousers black, grey and brown. A brace on the right says 4 rows and a brace below says 3 columns.")
def grid(c):
    pts = [(1.2 * j, -0.5 * i) for i in range(len(SHIRTS)) for j in range(len(TROUSERS))]
    assert len(pts) == len(SHIRTS) * len(TROUSERS) == 12
    for p in pts:
        c.point(p, color="accent", r=2.2)
    for i, s in enumerate(SHIRTS):
        c.text((-0.5, -0.5 * i), s, pos="left", size="footnotesize")
    for j, t in enumerate(TROUSERS):
        c.text((1.2 * j, 0.45), t, pos="center", size="footnotesize")
    c.brace((2.75, 0.1), (2.75, -1.6), label=r"4\ \text{rows}", size="footnotesize")
    c.brace((2.5, -1.85), (-0.1, -1.85), label=r"3\ \text{columns}", size="footnotesize")
