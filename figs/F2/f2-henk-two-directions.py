"""F2, Chapter 7, fig:henk-two-directions. The two relations T derives sigma and T entails sigma, with soundness
from left to right and completeness from right to left, and below them form (B): T is consistent exactly when T has
a model. In the lower row completeness goes from left to right and soundness from right to left.
"""

from mhb.figlib import FULL, figure

ALT = ("Two rows of two boxes. Upper row: the left box says T derives sigma, a finite tree; the right box says T "
       "entails sigma, true in all models. An arrow from left to right is labelled soundness, Chapter 6, and an arrow "
       "from right to left, in colour, is labelled completeness, this chapter. Lower row: the left box says T is "
       "consistent, T does not derive falsum; the right box says T has a model. Here the arrow from left to right, in "
       "colour, is labelled completeness, form B, and the arrow from right to left is labelled soundness.")

H_IN = 1.5


@figure("f2-henk-two-directions", size=(FULL, H_IN), alt=ALT)
def two_directions(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    bw, bh = 3.9, 1.35
    lx, rx = 0.3, W - bw - 0.3
    rows = [
        (H - 0.05 - bh, r"T \vdash \sigma", r"\text{a finite tree}", r"T \models \sigma", r"\text{true in all models}",
         (r"\text{soundness (Chapter 6)}", "muted"), (r"\text{completeness}", "accent")),
        (0.05, r"T \nvdash \bot", r"T \text{ is consistent}", r"\mathfrak{A} \models T", r"T \text{ has a model}",
         (r"\text{completeness, form (B)}", "accent"), (r"\text{soundness}", "muted")),
    ]
    for y, lt, lw, rt, rw, right, left in rows:
        for x, t, w in ((lx, lt, lw), (rx, rt, rw)):
            c.rounded_rect(x, y, x + bw, y + bh, 0.2, color="muted", width=0.5)
            c.label((x + bw / 2, y + bh - 0.45), t, pos="center", size="small")
            c.label((x + bw / 2, y + 0.38), w, pos="center", size="footnotesize", color="muted")
        ya, yb = y + bh / 2 + 0.22, y + bh / 2 - 0.22
        c.arrow((lx + bw + 0.1, ya), (rx - 0.1, ya), color=right[1], label=right[0], pos="above", at=0.5)
        c.arrow((rx - 0.1, yb), (lx + bw + 0.1, yb), color=left[1], label=left[0], pos="below", at=0.5)
