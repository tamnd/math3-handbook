"""N11, Chapter 4, fig:edq-cutoff. The cutoff function between two balls, from above and in a section.

The radii are 1/2 and 1. The section is 1 - 3 t^2 + 2 t^3 with t = (r - 1/2) / (1/2). The program checks that its slope
is at most 2 / (R - rho) = 4.
"""

from mhb.figlib import FULL, figure

RHO, R = 0.5, 1.0


def zeta(x):
    t = min(max((abs(x) - RHO) / (R - RHO), 0), 1)
    return 1 - 3 * t * t + 2 * t ** 3


XS = [i / 100 for i in range(-125, 126)]
assert max(abs(zeta(x + 1e-4) - zeta(x)) / 1e-4 for x in XS) < 2 / (R - RHO)
assert zeta(0.5) == 1 and zeta(1) == 0

ALT = ("(a) Two circles with one center. The ring between them is shaded, and the inner disc is white. (b) A curve "
       "that is 0 outside the interval from -R to R, 1 between -rho and rho, and falls smoothly in between; the two "
       "intervals where it falls are shaded.")


@figure("n11-edq-cutoff", size=(FULL * 0.95, 1.75), panels=2, share=False, aspect="auto", ratios=[1, 1.7], alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    one.circle((0, 0), R, fill="accent!15", color="accent", width=1.0)
    one.circle((0, 0), RHO, fill="white", color="accent", width=1.0)
    one.arrow((0, 0), (RHO * 0.8, RHO * 0.6), color="ink", width=0.8)
    one.label((0.16, 0.22), r"\rho", pos="center", size="footnotesize")
    one.arrow((0, 0), (-R * 0.6, -R * 0.8), color="ink", width=0.8)
    one.label((-0.52, -0.42), "R", pos="center", size="footnotesize")
    one.point((0, 0), color="ink", r=1.5)
    one.label((0, 0), "x_0", pos="below right", size="footnotesize")
    for s in (-1, 1):
        two.polygon([(s * RHO, 0), (s * R, 0), (s * R, 1.0), (s * RHO, 1.0)], fill="accent!15", color="accent!15",
                    width=0.2, layer=0)
    two.axes(-1.25, 1.25, 0, 1.15, xlabel=None, ylabel=r"\zeta", xticks=[-R, -RHO, RHO, R], yticks=[],
             xticklabels=["-R", r"-\rho", r"\rho", "R"], over=0.08)
    two.label((0, 1), "1", pos="above right", size="footnotesize", gap=3)
    two.path([(x, zeta(x)) for x in XS], color="accent", width=1.5)
