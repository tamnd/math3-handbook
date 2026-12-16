"""P2, Chapter 6, fig:hyt-duality (08-hyt-duality.md). The acceptance belt of the variance test.

For a normal sample of size 10, the test of H0: sigma^2 = sigma0^2 at the level 0.05 accepts when s^2 lies between
sigma0^2 chi^2_{9,0.975}/9 = 0.300 sigma0^2 and sigma0^2 chi^2_{9,0.025}/9 = 2.114 sigma0^2. The belt between the two
lines holds these pairs (sigma^2, s^2). The vertical cut at sigma0^2 = 2 is the acceptance set [0.600, 4.227] of a
test; the horizontal cut at s^2 = 1.513 (the sleep differences) is the confidence interval [0.716, 5.042] of Chapter 5.
The program asserts the ends.
"""

from mhb.figlib import FULL, figure, style

LOWQ, HIGHQ = 2.7003895 / 9, 19.0227678 / 9
S2 = 13.616 / 9
assert round(2 * LOWQ, 3) == 0.600 and round(2 * HIGHQ, 3) == 4.227
assert round(S2 / HIGHQ, 3) == 0.716 and round(S2 / LOWQ, 3) == 5.042

ALT = ("The plane with sigma squared on the horizontal axis from 0 to 6 and s squared on the vertical axis from 0 to 5. "
       "A shaded wedge lies between two lines through the origin with slopes 0.30 and 2.11. A vertical segment at "
       "sigma squared 2 crosses the wedge from 0.60 to 4.23; a horizontal segment at s squared 1.513 crosses it from "
       "0.716 to 5.042.")


@figure("p2-hyt-duality", size=(FULL, 2.4), aspect="auto", alt=ALT)
def duality(a):
    a.axes(0, 6, 0, 5, xlabel=r"\sigma^2", ylabel="s^2", xticks=[0, 2, 4, 6], yticks=[1, 2, 3, 4, 5], zero="0",
           over=0.3)
    top = 5 / HIGHQ
    a.region([(0, 0), (top, 5), (6, 5), (6, 6 * LOWQ)], color="muted", k=style.REGION)
    a.segment((0, 0), (top, 5), color="ink", width=style.VECTOR)
    a.segment((0, 0), (6, 6 * LOWQ), color="ink", width=style.VECTOR)
    a.segment((2, 2 * LOWQ), (2, 2 * HIGHQ), color="ink", width=2.0)
    a.label((2, 2 * HIGHQ), "4.23", pos="right", size="footnotesize")
    a.label((2, 2 * LOWQ), "0.60", pos="below right", size="footnotesize")
    a.segment((S2 / HIGHQ, S2), (S2 / LOWQ, S2), color="accent", width=2.0)
    a.label((S2 / HIGHQ, S2), "0.716", pos="left", size="footnotesize", color="accent")
    a.label((S2 / LOWQ, S2), "5.042", pos="above", size="footnotesize", color="accent")
    a.label((5.2, 3.5), r"\text{belt}", pos="center", size="footnotesize")
