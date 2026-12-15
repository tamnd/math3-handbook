"""S18, Chapter 7, fig:logd-fifths (05-logd-estimate.md).

The exponents t_m = m log2(3/2) of m fifths (m = 0..12) above a line, the octaves 0..7 below. t_12 ~ 7.02 > 7.
"""
import math

from mhb.figlib import FULL, figure

STEP = math.log2(1.5)
T = [m * STEP for m in range(13)]
assert abs(STEP - 0.585) < 5e-4
assert 3 ** 12 > 2 ** 19 and 7 < T[12] < 7.03
assert abs(1.5 ** 12 - 129.746) < 1e-3


@figure("s18-logd-fifths", size=(FULL, 1.1), aspect="auto", alt="A horizontal line from 0 to 7.2. Above it, thirteen marks labelled 0 to 12 stand at equal steps of about 0.585: the exponents of 0 to 12 fifths. Below it, eight marks labelled 0 to 7 stand at the whole numbers: the octaves. The mark 12 above the line lies a little to the right of the octave 7 below it.")
def fig(c):
    c.path([(-0.1, 0), (7.3, 0)], color="ink", width=0.6)
    for m, t in enumerate(T):
        col = "accent" if m == 12 else "ink"
        c.tick((t, 0), direction=(0, 1), length=7, color=col)
        c.label((t, 0), str(m), pos="above", color=col, size="scriptsize", gap=5)
    for k in range(8):
        c.tick((k, 0), length=5, color="ink")
        c.label((k, 0), str(k), pos="below", size="scriptsize", gap=4)
    c.text((-0.25, 0.12), "fifths", pos="left", size="scriptsize", color="ink")
    c.text((-0.25, -0.12), "octaves", pos="left", size="scriptsize")
    c.view(-1.3, 7.5, -0.6, 0.6)
