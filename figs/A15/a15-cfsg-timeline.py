"""A15, Chapter 11, fig:cfsg-timeline. Dates of the classification from 1861 to 2023."""

from mhb.figlib import figure

FOUND = [(1861, "$M_{12}$", 5), (1873, "$M_{24}$", 4), (1901, "Dickson's families", 3), (1955, "Chevalley's families", 2),
         (1965, "$J_1$", 0), (1973, "the Monster", 1), (1976, "$J_4$", 0)]
STEPS = [(1892, "orders to 200", 0), (1955, "Brauer, Fowler", 7), (1963, "odd order", 6), (1972, "Gorenstein's program", 5),
         (1975, "component theorem", 4), (1983, "all but one case printed", 3), (1994, "second proof, No. 1", 2),
         (2004, "quasithin", 1), (2008, "omission", 0), (2023, "second proof, No. 10", 6)]
assert [y for y, _, _ in FOUND] == sorted(y for y, _, _ in FOUND) and [y for y, _, _ in STEPS] == sorted(y for y, _, _ in STEPS)

ALT = ("A horizontal line of time from 1861 to 2023 with marks at 1870, 1900, 1950, 1960 and each tenth year to 2020. "
       "The marks have no numbers. Years after 1950 take more room. Above the line: 1861 M_12, 1873 M_24, 1901 Dickson's "
       "families, 1955 Chevalley's families, 1965 J_1, 1973 the Monster, 1976 J_4. Below the line: 1892 orders to 200, "
       "1955 Brauer and Fowler, 1963 odd order, 1972 Gorenstein's program, 1975 component theorem, 1983 all but one case "
       "printed, 1994 second proof No. 1, 2004 quasithin, 2008 omission, 2023 second proof No. 10. A thin line joins "
       "each date with its place on the line of time.")


def x(year):
    return 0.08 + (0.0109 * (year - 1861) if year < 1950 else 0.0109 * 89 + 0.0563 * (year - 1950))


@figure("a15-cfsg-timeline", size=(5.35, 3.25), alt=ALT)
def timeline(c):
    c.view(0, 5.23, 0, 3.13)
    axis = 1.72
    c.arrow((0.0, axis), (5.23, axis), width=1.0)
    for year in (1870, 1900, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020):
        c.tick((x(year), axis))
    for items, side in ((FOUND, 1), (STEPS, -1)):
        for year, words, level in items:
            y = axis + side * (0.2 + 0.195 * level)
            c.segment((x(year), axis), (x(year), y), color="muted", width=0.5)
            c.point((x(year), axis), r=1.5, color="accent")
            c.text((x(year), y), f"{year} {words}", pos="left" if year == 2023 else "right", size="footnotesize", gap=2)
