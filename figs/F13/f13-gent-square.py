"""F13, Chapter 4, fig:gent-square. Single cases and all cases together, for transfinite induction and for consistency.
"""

from mhb.figlib import FULL, figure, tint

COLS = [("transfinite induction", 5.65), ("consistency", 10.95)]
ROWS = [
    ("each single case", r"$\mathsf{PA}$ proves it", 3.05,
     [(r"$\mathrm{TI}(\alpha, A)$ for each", r"$\alpha < \varepsilon_0$ and each $A$"),
      (r"$p$ is not a proof of $0 = 1$,", r"for each number $p$")]),
    ("all in one sentence", r"$\mathsf{PA}$ does not prove it", 0.85,
     [(r"the descent principle for $d$,", r"and $\mathrm{TI}(\varepsilon_0, D)$"), (r"$\mathrm{Con}_{\mathsf{PA}}$", "")]),
]
HALF, TALL = 2.15, 0.62

HI = 1.85
ALT = ("A table with two columns, transfinite induction and consistency, and two rows. Upper row, each single case, PA proves "
       "it: TI(alpha, A) for each alpha below epsilon 0 and each A; and p is not a proof of 0 = 1, for each number p. Lower "
       "row, all in one sentence, PA does not prove it: the descent principle for d and TI(epsilon 0, D); and Con PA. An "
       "arrow leads from the left box of the lower row to the right one.")


@figure("f13-gent-square", size=(FULL, HI), alt=ALT)
def square(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    for s, x in COLS:
        c.text((x, H - 0.22), s, size="small")
    for r, (left, verdict, y, cells) in enumerate(ROWS):
        c.text((0.1, y + 0.2), left, pos="right", size="small", gap=0)
        c.text((0.1, y - 0.24), verdict, pos="right", size="footnotesize", color="accent" if r == 0 else "muted", gap=0)
        for (_, x), (s, t) in zip(COLS, cells):
            c.rounded_rect(x - HALF, y - TALL, x + HALF, y + TALL, 0.12, color="muted", width=0.8,
                           fill=tint("accent", 0.8) if r == 0 else "white")
            c.text((x, y + (0.22 if t else 0)), s, size="small")
            if t:
                c.text((x, y - 0.24), t, size="small")
    y = ROWS[1][2]
    c.arrow((COLS[0][1] + HALF + 0.06, y), (COLS[1][1] - HALF - 0.06, y), color="accent", width=1.2)
    c.label(((COLS[0][1] + COLS[1][1]) / 2, y + 0.3), r"\mathsf{PRA}", pos="center", size="footnotesize", color="accent")
    assert COLS[1][1] + HALF < W
