"""S10, Chapter 4, fig:isb-heights. A gull flies at 12 m above sea level and a fish swims at 9 m below it. The
distance between them is |12 - (-9)| = 21 m."""

from mhb.figlib import HALF, figure
from s10kit_bz import vline

U = 0.11
GULL, FISH = 12, -9


@figure("s10-isb-heights", size=(HALF, 3.0), alt="A vertical scale of heights from -12 to 15 metres, with 0 at sea level. A dot at 12 is marked gull and a dot at -9 is marked fish. A brace beside the scale from -9 to 12 is marked 21 m.")
def heights(c):
    n0 = len(c.items)
    Y = vline(c, -12, 15, unit=U, x=0, step=3, every=1, side="left")
    for it in c.items[n0:]:  # the sea level line passes behind the number 0
        if it["kind"] == "label" and it["text"] == "$0$":
            it["halo"] = True
    c.path([(-0.9, Y(0)), (2.5, Y(0))], color="muted", width=0.5, dash="dashed")
    c.text((2.15, Y(0) - 0.05), "sea level", pos="below", size="scriptsize")
    for v, name in [(GULL, "gull"), (FISH, "fish")]:
        c.point((0, Y(v)), color="accent", r=2.4)
        c.text((0.15, Y(v)), name, pos="right", size="footnotesize")
    d = abs(GULL - FISH)
    assert d == 21
    c.brace((0.95, Y(GULL)), (0.95, Y(FISH)), r"21\text{ m}", size="footnotesize")
