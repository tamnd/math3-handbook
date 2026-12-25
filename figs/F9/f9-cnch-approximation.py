"""F9, Chapter 6, fig:cnch-approximation. Countable sets F(a) of possible values, and one function f through them."""

from mhb.figlib import FULL, figure, tint

CHOICE = [1, 3, 0, 4, 2, 2, 5, 1]               # the place of f(a) in the set F(a)
SHOWN = 6                                       # drawn elements of each F(a), then dots
MARK = 4                                        # the column with the labels
assert all(0 <= k < SHOWN for k in CHOICE)
assert len(set(CHOICE)) > 1
DX, DY = 1.05, 0.36

ALT = ("Eight points in a row at the bottom, and over each of them a thin column with six dots and more dots above. "
       "One of the columns has the label F(a), and the point below it the label a. In each column one dot is larger "
       "and coloured. A coloured line joins the larger dots from left to right, and it has the label f.")


@figure("f9-cnch-approximation", size=(FULL * 0.9, 2.3), alt=ALT)
def approximation(c):
    base = -0.75
    c.segment((-0.5, base), ((len(CHOICE) - 0.5) * DX, base), color="muted", width=0.6)
    pts = [(i * DX, k * DY) for i, k in enumerate(CHOICE)]
    for i in range(len(CHOICE)):
        x = i * DX
        c.rounded_rect(x - 0.2, -0.22, x + 0.2, SHOWN * DY + 0.2, 0.18, color="muted", width=0.6,
                       fill=tint("muted", 0.88))
        c.point((x, base), r=1.8)
        c.label((x, SHOWN * DY - 0.02), r"\vdots", pos="center", size="scriptsize", color="muted")
    c.polyline(pts, color="accent", width=1.0)
    for i, k in enumerate(CHOICE):
        for j in range(SHOWN):
            if j == k:
                c.point((i * DX, j * DY), r=2.7, color="accent")
            else:
                c.point((i * DX, j * DY), r=1.3, color="ink")
    c.label((MARK * DX, base), "a", pos="below", size="footnotesize", gap=5)
    c.label((MARK * DX, SHOWN * DY + 0.2), "F(a)", pos="above", size="footnotesize", gap=4)
    c.label((pts[-1][0] + 0.25, pts[-1][1]), "f", pos="right", size="footnotesize", color="accent", gap=2)
    c.label((-0.55, base), "A", pos="left", size="footnotesize", gap=3)
