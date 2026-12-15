"""S13, Chapter 8, fig:frq-die60. Leo's 60 rolls of a die: the frequency of each face, and the line at 10, a sixth of
60."""

from mhb.figlib import FILL, FULL, figure
from _s13 import histogram, plane

COUNTS = [8, 11, 9, 12, 7, 13]


@figure("s13-frq-die60", size=(FULL, 1.9), alt="A bar graph of Leo's 60 rolls of a die. The faces 1 to 6 have the frequencies 8, 11, 9, 12, 7 and 13. A dashed line at 10 marks one sixth of 60.")
def die60(c):
    assert sum(COUNTS) == 60
    P = plane(c, 0, 7, 0, 14, ux=0.55, uy=0.11, ystep=2, yevery=1, names=("face", "frequency"), grid=False,
              numbers=False, at=(1.0, 0.0))
    for k in range(1, 7):
        c.label(P((k, 0)), str(k), pos="below", size="scriptsize", gap=2)
    for k in range(2, 15, 2):
        c.label(P((0, k)), str(k), pos="left", size="scriptsize", gap=2)
    c.path([P((0, 10)), P((7, 10))], color="accent", width=0.9, dash="dashed", layer=FILL)
    total = histogram(c, P, [k + 0.5 for k in range(0, 7)], COUNTS, k=0.75)
    for k, n in enumerate(COUNTS, start=1):
        c.label(P((k, n)), str(n), pos="below", size="scriptsize", gap=2)
    assert total == 60
    c.text(P((7.1, 10)), "a sixth of 60", pos="right", size="scriptsize")
