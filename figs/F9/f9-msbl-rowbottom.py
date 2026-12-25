"""F9, Chapter 10, fig:msbl-rowbottom. The sets H_alpha, their diagonal intersection X and the last step H."""

from mhb.figlib import FULL, figure

N = 10
OUT = {(0, 2), (1, 2), (1, 5), (4, 5), (2, 7), (3, 7), (6, 7)}     # the pairs (alpha, beta) with beta not in H_alpha
COLOR = [1, 0, 1, 1, 0, 1, 1, 0, 1, 1]                             # the color c(alpha) of each row
X = [b for b in range(N) if all((a, b) not in OUT for a in range(b))]
H = [b for b in X if COLOR[b] == 1]
assert X == [0, 1, 3, 4, 6, 8, 9] and H == [0, 3, 6, 8, 9]

ALT = ("A table with ten rows and ten columns, numbered from 0 to 9. In the row alpha there is a dot in each column beta "
       "above alpha. The dot is filled if beta is in H_alpha, and seven dots are hollow: two in column 2, two in column "
       "5 and three in column 7. A square to the right of each row shows its color. It is white for the rows 1, 4 and "
       "7 and black for the others. Two more rows below show the diagonal intersection X with the points 0, 1, 3, 4, 6, "
       "8, 9 and the set H with the points 0, 3, 6, 8, 9.")


@figure("f9-msbl-rowbottom", size=(FULL * 0.9, 3.0), alt=ALT)
def rowbottom(c):
    w, h = 1.25, 0.82
    for b in range(N):
        c.label((b * w, 0.75), str(b), pos="center", size="scriptsize", color="accent" if b in X else "muted")
        c.segment((b * w, 0.35), (b * w, -(N - 1) * h - 0.3), color="muted", width=0.25)
    c.label((-1.3, 0.75), r"\alpha", pos="center", size="footnotesize")
    c.label((N * w - 0.5, 0.75), r"\beta", pos="center", size="footnotesize")
    c.label((N * w + 1.0, 0.75), r"c(\alpha)", pos="center", size="footnotesize")
    for a in range(N):
        y = -a * h
        c.label((-1.3, y), str(a), pos="center", size="scriptsize")
        for b in range(a + 1, N):
            gone = (a, b) in OUT
            c.point((b * w, y), color="muted" if gone else "accent", hollow=gone, r=2.0)
        x, s = N * w + 1.0, 0.2
        c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color="ink", width=0.7,
                  fill="ink" if COLOR[a] else None)
    y = -N * h - 0.25
    c.segment((-1.7, y + 0.5), (N * w + 1.5, y + 0.5), color="muted", width=0.5)
    for name, s, yy in (("X", X, y), ("H", H, y - h)):
        c.label((-1.3, yy), name, pos="center", size="footnotesize")
        for b in s:
            c.point((b * w, yy), color="ink", r=2.3)
