"""F9, Chapter 9, fig:itma-support. The supports of four conditions form a Delta-system with a root below beta."""

from itertools import combinations

from mhb.figlib import FULL, figure, tint

ROOT, BETA = {1, 3}, 6
SUPP = [{1, 3, 4, 8}, {1, 3, 7, 11}, {1, 3, 5, 10, 13}, {1, 3, 9, 12}]
assert all(a & b == ROOT for a, b in combinations(SUPP, 2)) and max(ROOT) < BETA
DX, DY = 0.82, 0.62

ALT = ("Four rows of small open circles, one row for each condition. The filled circles are the support. In all four "
       "rows the places 1 and 3 are filled, and two shaded columns mark them as the root R. A dashed vertical line, "
       "beta, stands to the right of the root. The other filled circles are in different columns in different rows. A "
       "solid line, alpha, stands at the right end.")


@figure("f9-itma-support", size=(FULL * 0.95, 2.0), alt=ALT)
def support(c):
    for r in ROOT:
        c.polygon([(r * DX - 0.24, 0.35), (r * DX + 0.24, 0.35), (r * DX + 0.24, -3 * DY - 0.35),
                   (r * DX - 0.24, -3 * DY - 0.35)], color=None, width=0, fill=tint("accent", 0.82))
    for k, s in enumerate(SUPP):
        y = -k * DY
        c.label((-0.5, y), rf"p_{{\xi_{k + 1}}}", pos="left", size="footnotesize")
        for n in range(14):
            if n in s:
                c.point((n * DX, y), r=3.2, color="accent" if n in ROOT else "ink")
            else:
                c.point((n * DX, y), r=1.3, hollow=True, color="muted")
        c.label((14 * DX, y), r"\cdots", pos="center", size="scriptsize", color="muted")
    x = (BETA - 0.5) * DX
    c.segment((x, 0.5), (x, -3 * DY - 0.5), color="ink", width=0.9, dash="dashed")
    c.label((x, 0.55), r"\beta", pos="above", size="footnotesize")
    c.label((2 * DX, 0.45), "R", pos="above", size="footnotesize", color="accent")
    c.label((14.4 * DX, 0.55), r"\alpha", pos="above", size="footnotesize")
    c.segment((14.4 * DX, 0.5), (14.4 * DX, -3 * DY - 0.5), color="ink", width=0.9)
