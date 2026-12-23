"""N13, Chapter 11, fig:hrs-knapp. The cap of radius delta = 1/2 on the unit circle and its dual tube."""

import math

from mhb.figlib import FULL, figure

D = 0.5
A = 2 * math.asin(D / 2)
assert abs(math.hypot(1 - math.cos(A), math.sin(A)) - D) < 1e-12
assert abs((1 - math.cos(A)) - D * D / 2) < 1e-12 and D * D / 2 == 1 / 8
W, L = 1 / D, 1 / D**2
assert (W, L) == (2, 4)

ALT = ("Left: a unit circle. A thick arc on its right side is the cap around the point xi_0, and a thin tall box around it has "
       "the width delta squared over 2. Right: a box around 0 that is twice as long as high. Its long side is horizontal.")


@figure("n13-hrs-knapp", size=(FULL * 0.95, 1.9), panels=2, share=False, ratios=(1.0, 1.25), alt=ALT)
def knapp(c, t):
    c.view(-1.1, 1.75, -1.1, 1.1)
    x, y = math.cos(A), math.sin(A)
    c.region([(x, -y), (1, -y), (1, y), (x, y)], color="accent", k=0.8, edge="muted", width=0.5)
    c.circle((0, 0), 1, color="ink", width=0.7)
    c.arc((0, 0), 1, -math.degrees(A), math.degrees(A), color="accent", width=2.0)
    c.point((0, 0))
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    c.point((1, 0))
    c.label((1, 0), r"\xi_0", pos="right", size="footnotesize", gap=4)
    c.label((1, y), r"S_\delta", pos="above right", size="footnotesize", gap=3)
    c.segment((x, -y), (x, -0.98), color="muted", width=0.5, dash="dashed")
    c.segment((1, -y), (1, -0.98), color="muted", width=0.5, dash="dashed")
    c.label((1, -0.8), r"\tfrac{\delta^2}{2}", pos="right", size="footnotesize", gap=3)
    c.caption = "the cap"
    t.view(-2.7, 2.7, -1.6, 1.6)
    t.region([(-L / 2, -W / 2), (L / 2, -W / 2), (L / 2, W / 2), (-L / 2, W / 2)], color="accent", k=0.8, edge="accent")
    t.arrow((-L / 2, 0), (2.6, 0), color="muted", width=0.5)
    t.label((2.6, 0), r"\xi_0", pos="above", size="footnotesize", gap=3)
    t.point((0, 0))
    t.label((0, 0), "0", pos="below", size="footnotesize", gap=4)
    t.brace((-L / 2, W / 2 + 0.06), (L / 2, W / 2 + 0.06), r"\delta^{-2}", size="footnotesize")
    t.brace((-L / 2 - 0.06, -W / 2), (-L / 2 - 0.06, W / 2), r"\delta^{-1}", size="footnotesize")
    t.caption = "the dual tube"
