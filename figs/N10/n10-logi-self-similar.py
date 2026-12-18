"""N10, Chapter 7, fig:logi-self-similar. The bifurcation diagram of the logistic family near mu_inf at two zooms.

(a) The diagram for mu from 3 to mu_inf = 3.5699456, around the critical point: 0.2 <= x <= 0.95. (b) The diagram
for mu from mu_inf - (mu_inf - 3)/delta = 3.4479 to mu_inf, and for x within (0.95 - 1/2)/alpha above and
(1/2 - 0.2)/alpha below 1/2, stretched by delta = 4.6692 across and by alpha = 2.5029 up and turned upside down.
The two pictures nearly agree: this is the scaling of thm:logi-feigenbaum. The program checks that the branch of
(b) through 1/2 has the same shape as the whole of (a), by comparing the two pictures cell by cell: at least
85 percent of the marked cells of each have a marked cell of the other within two cells.
"""

from logikit import MU_INF, diagram, draw_diagram

from mhb.figlib import FULL, figure

DELTA, ALPHA = 4.669201609102990, 2.502907875095892
W = MU_INF - 3.0
LO, HI = 0.2, 0.95
NX, NY = 150, 110
COLS_A = diagram(3.0, MU_INF, LO, HI, NX, NY, keep=3000)
B0 = MU_INF - W / DELTA
BLO, BHI = 0.5 - (HI - 0.5) / ALPHA, 0.5 + (0.5 - LO) / ALPHA     # in x; flipped it is [1 - BHI, 1 - BLO]
COLS_B = diagram(B0, MU_INF, 1 - BHI, 1 - BLO, NX, NY, keep=3000, flip=True)
assert abs((1 - BLO) - 0.5 - (HI - 0.5) / ALPHA) < 1e-12


def cells(cols):
    return {(i, j) for i, runs in enumerate(cols) for j0, j1, _ in runs for j in range(j0, j1)}


CA, CB = cells(COLS_A), cells(COLS_B)
near = lambda s, t: sum(1 for (i, j) in s if any((i + di, j + dj) in t for di in range(-2, 3) for dj in range(-2, 3)))
assert near(CA, CB) >= 0.85 * len(CA) and near(CB, CA) >= 0.85 * len(CB), (near(CA, CB), len(CA))
SX = 1.6      # the canvas stretches mu by SX / W so that both panels have the width SX

ALT = ("Two bifurcation diagrams side by side that look nearly the same: a branch that splits in two, each half "
       "splitting again, faster and faster, up to the right edge. Left: mu from 3 to the limit of the cascade. "
       "Right: mu from 3.448 to the same limit, magnified by delta across and by alpha up and turned upside "
       "down.")


@figure("n10-logi-self-similar", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def self_similar(a, b):
    for c, cols, m0, y0, y1, sx, sy, oy, ticks, cap in [
            (a, COLS_A, 3.0, LO, HI, SX / W, 1.0, 0.0, ["3", r"\mu_\infty"], r"$3 \le \mu \le \mu_\infty$"),
            (b, COLS_B, B0, 1 - BHI, 1 - BLO, SX / (W / DELTA), ALPHA, 0.5 * (1 - ALPHA), ["3.448", r"\mu_\infty"],
             r"magnified by $\delta$ and $\alpha$")]:
        ox = -sx * m0
        c.view(-0.08, SX + 0.12, LO - 0.1, HI + 0.08)
        draw_diagram(c, cols, m0, MU_INF, y0, y1, NY, sx=sx, sy=sy, ox=ox, oy=oy)
        c.axes(0, SX, LO, HI, xlabel=r"\mu", ylabel="", xticks=[0, SX], xticklabels=ticks, yticks=[0.5],
               yticklabels=[r"\frac{1}{2}"], origin=(0, LO), zero="", over=0.05)
        c.caption = cap
