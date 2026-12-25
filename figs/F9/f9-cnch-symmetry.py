"""F9, Chapter 6, fig:cnch-symmetry. The rows of new reals, a support with two rows, and an exchange of two rows."""

from mhb.figlib import FULL, figure, tint

ROWS, COLS = 7, 9
E = {0, 1}
PI = {3: 5, 5: 3}                               # all other rows stay
assert not E & set(PI) and all(PI[PI[k]] == k for k in PI)
DX, DY = 0.62, 0.42

ALT = ("Seven rows of empty cells with the labels 0 to 6, and dots below. The rows 0 and 1 are shaded and have the "
       "label E. A curved arrow with two tips joins the right ends of the rows 3 and 5 and has the label pi.")


@figure("f9-cnch-symmetry", size=(FULL * 0.9, 2.2), alt=ALT)
def symmetry(c):
    for r in range(ROWS):
        y = -r * DY
        moved = r in PI
        for k in range(COLS):
            x0, x1, y0, y1 = (k - 0.5) * DX, (k + 0.5) * DX, y - 0.15, y + 0.15
            c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent" if moved else "muted",
                      width=0.8 if moved else 0.4, fill=tint("muted", 0.72) if r in E else None)
        c.label((-0.7, y), str(r), pos="center", size="footnotesize", color="accent" if moved else "ink")
        c.label((COLS * DX, y), r"\cdots", pos="center", size="scriptsize", color="muted")
    c.label((-0.7, -ROWS * DY), r"\vdots", pos="center", size="scriptsize", color="muted")
    c.label((4 * DX, -ROWS * DY), r"\vdots", pos="center", size="scriptsize", color="muted")
    c.segment((-1.05, 0.15), (-1.05, -DY - 0.15), color="ink", width=1.0)
    c.label((-1.05, -DY / 2), "E", pos="left", size="footnotesize", gap=4)
    x, a, b = COLS * DX + 0.35, -3 * DY, -5 * DY
    pts = [(x + 0.6 * 4 * t * (1 - t), a + (b - a) * t) for t in (i / 30 for i in range(31))]
    c.polyline(pts, color="accent", width=1.0, arrow="<->")
    c.label((x + 0.6, (a + b) / 2), r"\pi", pos="right", size="footnotesize", color="accent", gap=4)
