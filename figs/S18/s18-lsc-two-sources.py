"""S18, Chapter 11, fig:lsc-two-sources (02-lsc-decibels.md).

A source of 60 dB together with a second source of level L from 40 to 80 dB. The total is
T(L) = 10 log(10^6 + 10^(L/10)). Dashed: the louder of the two, max(60, L). Points at L = 50, 60, 70.
"""
import math

from mhb.figlib import FULL, figure

T = lambda L: 10 * math.log10(10 ** 6 + 10 ** (L / 10))
assert abs(T(60) - 63.01) < 0.005 and abs(T(70) - 70.41) < 0.005 and abs(T(50) - 60.41) < 0.005
assert all(max(60, L) < T(L) <= max(60, L) + 3.0103 for L in range(40, 81))


@figure("s18-lsc-two-sources", size=(FULL, 1.5), aspect="auto", alt="A graph of the total level against the level L of the second source, from 40 to 80 dB. The curve starts at 60 dB, rises slowly, passes 63 dB at L = 60 and then follows the dashed line T = L closely. Points mark 60.4 at L = 50, 63.0 at L = 60 and 70.4 at L = 70.")
def fig(c):
    c.axes(40, 80, 55, 82, xlabel="L", ylabel="T", xticks=[40, 50, 60, 70, 80], yticks=[60, 70, 80],
           origin=(40, 55), zero="", over=1.5)
    c.path([(40, 60), (60, 60), (80, 80)], color="muted", dash="dashed", width=0.6)
    c.function(T, 40, 80, color="accent")
    for L in (50, 60, 70):
        c.point((L, T(L)), color="accent")
        c.label((L, T(L)), f"{T(L):.1f}", pos="above left", size="scriptsize")
    c.view(37, 84, 53, 84)
