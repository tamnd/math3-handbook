"""S24, Chapter 11, fig:fit-kepler (03-fit-power-laws.md).

A log-log plot of the planets: log a across (a in astronomical units) and log T up (T in years). The six planets
known to Kepler lie on the line log T = 1.5 log a, the line with slope 3/2 through the origin, and so do Uranus and
Neptune (hollow dots), which were found later. So T = a^{3/2}, Kepler's third law.
"""
import math

from mhb.figlib import WIDE, figure

PLANETS = (("Mercury", 0.387, 0.241), ("Venus", 0.723, 0.615), ("Earth", 1.000, 1.000), ("Mars", 1.524, 1.881),
           ("Jupiter", 5.203, 11.862), ("Saturn", 9.537, 29.457))
LATER = (("Uranus", 19.19, 84.01), ("Neptune", 30.07, 164.8))
for _, a, T in PLANETS + LATER:
    assert abs(math.log10(T) - 1.5 * math.log10(a)) < 0.003

ALT = ("Axes with log a from minus 0.5 to 1.5 across and log T from minus 0.7 to 2.3 up. Six filled dots, Mercury, "
       "Venus, Earth, Mars, Jupiter and Saturn, and two hollow dots, Uranus and Neptune, all on a straight line through "
       "the origin with slope 1.5.")


@figure("s24-fit-kepler", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def kepler(c):
    c.axes(-0.6, 1.62, -0.8, 2.35, xlabel="\\log a", ylabel="\\log T", xticks=[-0.5, 0, 0.5, 1, 1.5],
           yticks=[-0.5, 0, 0.5, 1, 1.5, 2], over=0.08, origin=(-0.6, -0.8), zero="")
    c.curve([(-0.55 + 0.025 / 1.5, -0.8), (1.56, 2.34)], width=0.8)   # starts on the x axis
    for name, a, T in PLANETS:
        p = (math.log10(a), math.log10(T))
        c.point(p, r=1.9)
        low = name == "Mercury"   # little room above the x axis: set it out to the right
        c.label(p, name, pos="right" if low else "below right", size="footnotesize", math=False,
                gap=7 if low else 4)   # off the rising line
    for name, a, T in LATER:
        p = (math.log10(a), math.log10(T))
        c.point(p, r=1.9, hollow=True)
        c.label(p, name, pos="below right", size="footnotesize", math=False, gap=4)
    c.label((0.9, 1.35), "\\text{slope } \\tfrac32", pos="above left", size="footnotesize", color="accent")
