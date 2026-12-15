"""S17, Chapter 6, fig:finv-opening (index.md).

Two rows. Above, the machine f takes the time 20 to the volume 200 + 15 * 20 = 500.
Below, the backward machine takes 500 to (500 - 200) / 15 = 20, with the arrows pointing to the left.
"""
from mhb.figlib import FULL, figure

f = lambda t: 200 + 15 * t
finv = lambda v: (v - 200) / 15
assert f(20) == 500 and finv(500) == 20


@figure("s17-finv-opening", size=(FULL, 2.4), aspect="auto", alt="Two rows of a machine. In the upper row the time 20 enters a box f that computes 200 + 15t, and the volume 500 leaves on the right. In the lower row the volume 500 enters from the right a box that computes (V - 200)/15, and the time 20 leaves on the left.")
def opening(a):
    a.rounded_rect(6, 3.6, 12, 6, 0.4, color="ink")
    a.label((9, 5.2), "f", pos="center")
    a.label((9, 4.3), "200 + 15t", pos="center", size="footnotesize")
    a.arrow((2.5, 4.8), (6, 4.8), color="ink")
    a.label((2.5, 4.8), "t = 20", pos="left")
    a.arrow((12, 4.8), (15.5, 4.8), color="ink")
    a.label((15.5, 4.8), "V = 500", pos="right")
    a.rounded_rect(6, 0.2, 12, 2.6, 0.4, color="accent")
    a.label((9, 1.8), "f^{-1}", pos="center", color="accent")
    a.label((9, 0.9), "\\frac{V - 200}{15}", pos="center", color="accent", size="footnotesize")
    a.arrow((15.5, 1.4), (12, 1.4), color="accent")
    a.label((15.5, 1.4), "V = 500", pos="right", color="accent")
    a.arrow((6, 1.4), (2.5, 1.4), color="accent")
    a.label((2.5, 1.4), "t = 20", pos="left", color="accent")
    a.text((-0.3, 6.4), "time", size="footnotesize", color="muted")
    a.text((18.2, 6.4), "volume", size="footnotesize", color="muted")
