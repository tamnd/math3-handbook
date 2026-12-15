"""S14, Chapter 10, fig:mdl-profit. The cost C = 3n + 120 and the income R = 8n of the bracelets, meeting at the
break-even point (24, 192), with the loss to the left and the profit to the right."""

from mhb.figlib import FILL, FULL, figure, tint
from _s14 import dot, line, meet, plane

BOX = (0, 40, 0, 320)


@figure("s14-mdl-profit", size=(FULL * 0.65, 2.8), alt="A coordinate plane with the number of bracelets across, from 0 to 40, and the amount up, from 0 to 320. The cost line C = 3n + 120 starts at 120 and rises slowly. The income line R = 8n starts at the origin and rises steeply. They cross at the break-even point (24, 192). The thin region between the lines to the left of the crossing is marked loss, and the region between them to the right is marked profit.")
def profit(c):
    M = meet(3, 120, 8, 0)
    assert M == (24, 192)
    P = plane(c, *BOX, ux=0.08, uy=0.01, xstep=4, ystep=40, xevery=2, yevery=2, names=("bracelets", "amount"))
    c.polygon([P((0, 0)), P((0, 120)), P(M)], fill=tint("muted", 0.8), color=None, layer=FILL)
    c.polygon([P(M), P((40, 240)), P((40, 320))], fill=tint("accent", 0.8), color=None, layer=FILL)
    line(c, P, 3, 120, BOX, color="ink", arrow="->", label="C = 3n + 120", at=32, pos="below right")
    line(c, P, 8, 0, BOX, arrow="->", label="R = 8n", at=38, pos="left")
    dot(c, P, M, label="(24, 192)", pos="below right", color="ink", check=(8, 0))
    c.text(P((7, 100)), "loss", size="footnotesize")
    c.text(P((35, 265)), "profit", size="footnotesize")
