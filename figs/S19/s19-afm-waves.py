"""S19, Chapter 9, fig:afm-waves (04-afm-one-wave.md).

y = 3 sin x and y = 4 cos x (dotted), and the sum 3 sin x + 4 cos x = 5 sin(x + phi), phi = atan2(4, 3) = 0.927;
the top at x = pi/2 - phi = 0.644.
"""
import math

from mhb.figlib import FULL, figure

phi = math.atan2(4, 3)
top = math.pi / 2 - phi
s = lambda x: 3 * math.sin(x) + 4 * math.cos(x)
assert all(abs(s(x) - 5 * math.sin(x + phi)) < 1e-12 for x in (0, 1, 2, 3, 4, 5, 6))
assert abs(s(top) - 5) < 1e-12 and abs(top - 0.6435) < 1e-4


@figure("s19-afm-waves", size=(FULL, 2.5), aspect="auto", alt="Three waves over one period, from 0 to 2 pi. The dotted waves y = 3 sin x and y = 4 cos x reach 3 and 4. The solid wave, their sum, reaches 5 at x about 0.64 and -5 half a period later.")
def waves(c):
    c.axes(-0.3, 2 * math.pi + 0.5, -5.6, 5.6, xticks=[math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi],
           xticklabels=["\\tfrac{\\pi}{2}", "\\pi", "\\tfrac{3\\pi}{2}", "2\\pi"], yticks=[-5, -3, 3, 4, 5])
    c.function(lambda x: 3 * math.sin(x), 0, 2 * math.pi, color="muted", dash="dotted")
    c.function(lambda x: 4 * math.cos(x), 0, 2 * math.pi, color="muted", dash="dotted")
    c.function(s, 0, 2 * math.pi, color="accent")
    c.point((top, 5), "(0.64, 5)", pos="above right", color="accent", size="footnotesize")
    c.label((math.pi / 2, 3), "3\\sin x", pos="above right", color="muted", size="footnotesize")
    c.label((math.pi, -4), "4\\cos x", pos="below left", color="muted", size="footnotesize")
