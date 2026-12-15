"""S17, Chapter 6, fig:finv-socks (05-finv-rules.md).

Above: x -> [f] -> f(x) -> [g] -> z = g(f(x)). Below, arrows to the left: z -> [g^{-1}] -> f(x) -> [f^{-1}] -> x.
"""
from mhb.figlib import FULL, figure

f = lambda x: x + 1
g = lambda x: 2 * x
finv = lambda y: y - 1
ginv = lambda z: z / 2
for x in range(-3, 4):
    assert finv(ginv(g(f(x)))) == x


@figure("s17-finv-socks", size=(FULL, 2.4), aspect="auto", alt="Upper row: x enters a box f, f(x) passes to a box g, and z = g(f(x)) leaves on the right. Lower row, with all arrows pointing to the left: z enters a box g inverse placed under g, f(x) passes to a box f inverse placed under f, and x leaves on the left.")
def socks(a):
    a.rounded_rect(4, 3.6, 7, 6, 0.4, color="ink")
    a.label((5.5, 4.8), "f", pos="center")
    a.rounded_rect(11, 3.6, 14, 6, 0.4, color="ink")
    a.label((12.5, 4.8), "g", pos="center")
    a.arrow((1.5, 4.8), (4, 4.8), color="ink")
    a.label((1.5, 4.8), "x", pos="left")
    a.arrow((7, 4.8), (11, 4.8), color="ink")
    a.label((9, 4.8), "f(x)", pos="above", size="footnotesize")
    a.arrow((14, 4.8), (16.5, 4.8), color="ink")
    a.label((16.5, 4.8), "z = g(f(x))", pos="right")
    a.rounded_rect(4, 0.2, 7, 2.6, 0.4, color="accent")
    a.label((5.5, 1.4), "f^{-1}", pos="center", color="accent")
    a.rounded_rect(11, 0.2, 14, 2.6, 0.4, color="accent")
    a.label((12.5, 1.4), "g^{-1}", pos="center", color="accent")
    a.arrow((16.5, 1.4), (14, 1.4), color="accent")
    a.label((16.5, 1.4), "z", pos="right", color="accent")
    a.arrow((11, 1.4), (7, 1.4), color="accent")
    a.label((9, 1.4), "f(x)", pos="above", color="accent", size="footnotesize")
    a.arrow((4, 1.4), (1.5, 1.4), color="accent")
    a.label((1.5, 1.4), "x", pos="left", color="accent")
    a.text((-0.5, 6.4), "forward", size="footnotesize", color="muted")
    a.text((-0.5, 3.0), "backward", size="footnotesize", color="muted")
