"""S24, Chapter 11, fig:fit-opening (index.md).

The six planets known to Kepler: the mean distance a from the Sun in astronomical units across, and the time T of one
orbit in years up. The points rise along a curve that bends upwards: Saturn is 9.54 times as far out as the Earth, but
its year is 29.46 times as long. Chapter 11 finds the rule T^2 = a^3 in a log-log plot.
"""
from mhb.figlib import WIDE, figure

PLANETS = (("Mercury", 0.387, 0.241), ("Venus", 0.723, 0.615), ("Earth", 1.000, 1.000), ("Mars", 1.524, 1.881),
           ("Jupiter", 5.203, 11.862), ("Saturn", 9.537, 29.457))
assert all(abs(T * T / a ** 3 - 1) < 0.01 for _, a, T in PLANETS)  # Kepler's third law, to 1 per cent

ALT = ("Axes with the distance a from 0 to 10 astronomical units across and the period T from 0 to 30 years up. Six "
       "dots: Mercury, Venus, Earth and Mars crowd near the origin, Jupiter is at 5.2 and 11.9, and Saturn at 9.5 and "
       "29.5. A thin curve through them bends upwards.")


@figure("s24-fit-opening", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 10.6, 0, 33, xlabel="a", ylabel="T", xticks=[2, 4, 6, 8, 10], yticks=[10, 20, 30], over=0.4)
    c.curve([(x / 50, (x / 50) ** 1.5) for x in range(0, 521)], color="muted", width=0.5, dash="dashed")
    pos = {"Mercury": "below right", "Venus": "below right", "Earth": "right", "Mars": "right",
           "Jupiter": "below right", "Saturn": "above left"}
    for name, a, T in PLANETS:
        c.point((a, T), color="accent", r=1.9)
        if name not in ("Mercury", "Venus", "Earth"):
            if name == "Mars":   # under the rising curve, clear of the x axis
                c.label((a, T), name, pos=-15, size="footnotesize", math=False, gap=5)
            else:
                c.label((a, T), name, pos=pos[name], size="footnotesize", math=False)
    # High enough that the long Vietnamese form clears the y axis and the curve.
    c.label((2.0, 0.6), "Mercury, Venus, Earth", pos="above", size="footnotesize", math=False, gap=30)
