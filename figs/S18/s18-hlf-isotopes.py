"""S18, Chapter 10, fig:hlf-isotopes (04-hlf-dating.md).

A scale of log10 of time in seconds from -4 to 18. Dots at the half-lives of polonium-214, radon-222, iodine-131,
cobalt-60, caesium-137, carbon-14, plutonium-239, uranium-235 and uranium-238, with labels above and below on stems of
different heights. Reference marks below: 1 second, 1 day, 1 year, 1000 years, 1 million years.
"""
import math

from mhb.figlib import FULL, figure

YEAR, DAY = 365.25 * 86400, 86400
ATOMS = [("polonium-214", 1.64e-4, 0.6), ("radon-222", 3.82 * DAY, -0.6), ("iodine-131", 8.02 * DAY, 0.6),
         ("cobalt-60", 5.27 * YEAR, 1.2), ("caesium-137", 30.1 * YEAR, -1.2), ("carbon-14", 5730 * YEAR, 0.6),
         ("plutonium-239", 24100 * YEAR, -0.6), ("uranium-235", 7.04e8 * YEAR, 1.2),
         ("uranium-238", 4.47e9 * YEAR, -1.2)]
MARKS = [("1 s", 1), ("1 day", DAY), ("1 year", YEAR), ("1000 years", 1000 * YEAR), ("$10^6$ years", 1e6 * YEAR)]
X = lambda s: math.log10(s)
assert all(-4 <= X(s) <= 18 for _, s, _ in ATOMS)
xs = sorted(X(s) for _, s, _ in ATOMS)
assert xs == [X(s) for _, s, _ in ATOMS]


@figure("s18-hlf-isotopes", size=(FULL, 1.9), aspect="auto", alt="A horizontal scale of time in seconds from 10 to the minus 4 to 10 to the 18, with a mark for each power of 10. Dots with names: polonium-214 near 10 to the minus 4, radon-222 and iodine-131 near 10 to the 5.5, cobalt-60 and caesium-137 near 10 to the 8 and 9, carbon-14 and plutonium-239 near 10 to the 11 and 12, uranium-235 and uranium-238 near 10 to the 16 and 17. Small labels above the scale mark 1 second, 1 day, 1 year, 1000 years and a million years.")
def fig(c):
    c.number_line(-4, 18, step=1, labels=False, size="scriptsize")
    for k in range(-4, 19, 2):
        # the plutonium-239 line runs down through 10^12, so that label gets a halo
        c.label((k, 0), f"10^{{{k}}}", pos="below", size="scriptsize", color="muted", halo=k == 12)
    for name, s, h in ATOMS:
        c.segment((X(s), 0), (X(s), h), color="muted", width=0.4)
        c.point((X(s), 0), color="series1")
        c.text((X(s), h), name, pos="above" if h > 0 else "below", size="scriptsize")
    for name, s in MARKS:
        c.tick((X(s), 0), length=6, color="series2")
        c.text((X(s), 0.12), name, pos="above", size="tiny", color="series2")
    c.text((18.6, 0), "s", pos="right", size="scriptsize")
