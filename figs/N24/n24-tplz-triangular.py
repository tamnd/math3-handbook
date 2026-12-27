"""N24, Chapter 10, fig:tplz-triangular. The three factors of the proof of the strong limit theorem.

A picture without computed numbers. Each square is the visible part of an infinite matrix with 8 rows, and the corner has
the size n = 5. The matrices go on to the right and below.
"""

from mhb.figlib import FULL, figure, tint

S, N = 8, 5

ALT = ("Three matrices side by side, each without a border at the right and at the bottom. The left one is tinted below the diagonal, "
       "the middle one everywhere, and the right one above the diagonal. The other halves carry the number 0. In each "
       "matrix a thick square in the upper left corner has the size n. In the left matrix the first n rows are tinted only inside "
       "this square, and in the right matrix the first n columns are tinted only inside it.")


@figure("n24-tplz-triangular", size=(FULL * 0.95, 1.9), panels=3, alt=ALT)
def triangular(a, b, d):
    top, low = S, S - N
    shapes = ((a, [(0, S), (0, 0), (S, 0)], [(0, S), (0, low), (N, low)], (5.6, 5.6), "T(a_+^{-1})"),
              (b, [(0, S), (0, 0), (S, 0), (S, S)], [(0, S), (0, low), (N, low), (N, S)], None, "T(a)"),
              (d, [(0, S), (S, S), (S, 0)], [(0, S), (N, S), (N, low)], (2.2, 1.6), "T(a_-^{-1})"))
    for c, whole, corner, zero, name in shapes:
        c.polygon(whole, fill=tint("series1", 0.86), color=None)
        c.polygon(corner, fill=tint("series1", 0.55), color=None)
        c.polyline([(0, 0), (0, S), (S, S)], color="muted", width=0.6)
        c.polygon([(0, low), (N, low), (N, top), (0, top)], color="ink", width=1.4)
        c.label((N / 2, top), "n", pos="above", size="footnotesize", gap=3)
        c.label((0, (low + top) / 2), "n", pos="left", size="footnotesize", gap=3)
        if zero:
            c.label(zero, "0", pos="center", size="footnotesize")
        c.label((S / 2, 0), name, pos="below", size="footnotesize", gap=4)
