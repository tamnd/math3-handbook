"""D13, Chapter 2, fig:lnx-constants. The proved lower bounds for the balance constant of a poset that is not a chain,
with their years, on a line from 0 to 1/2, and the conjectured value 1/3. Checked: the order of the values,
3/11 < (5 - sqrt 5)/10 < 1/3 < 1/2, and the labels do not overlap: alternate values have their labels above and
below the line."""

from math import sqrt

from mhb.figlib import figure

VALS = [(3 / 11, "3/11", "1984", "above"),
        ((5 - sqrt(5)) / 10, "(5-\\sqrt{5})/10", "1995", "below"), (1 / 3, "1/3", "conjecture", "above")]
assert all(VALS[i][0] < VALS[i + 1][0] for i in range(len(VALS) - 1)) and VALS[-1][0] < 1 / 2
assert abs((5 - sqrt(5)) / 10 - 0.2764) < 1e-4

L = 16.0          # the length of the line from 0 to 1/2
UP = [v for v in VALS if v[3] == "above"]
DOWN = [v for v in VALS if v[3] == "below"]
# labels on one side are at least 1.6 units apart, which is more than the width of the longest label
assert all(abs(a[0] - b[0]) * 2 * L > 1.6 for side in (UP, DOWN) for a in side for b in side if a != b)

ALT = ("A horizontal line from 0 to 1/2 with marks. Below the line: (5 - sqrt 5)/10, about 0.276, with the year "
       "1995. Above the line: 3/11, about 0.273, with the year 1984, and "
       "1/3 with the word conjecture. The marks for 3/11 and (5 - sqrt 5)/10 are very close to each other.")


@figure("d13-lnx-constants", size=(4.4, 1.2), aspect="equal", alt=ALT)
def constants(c):
    c.segment((0, 0), (L, 0), color="ink", width=0.8)
    for t, s in ((0.0, "0"), (0.5, "1/2")):
        c.tick((2 * t * L, 0), (0, 1), length=4.0)
        c.label((2 * t * L, -0.1), s, pos="below", size="scriptsize")
    for v, name, year, side in VALS:
        x = 2 * v * L
        col = "series2" if year == "conjecture" else "series1"
        c.point((x, 0), r=2.4, color=col)
        sgn = 1 if side == "above" else -1
        c.segment((x, 0.15 * sgn), (x, 0.7 * sgn), color="muted", width=0.4)
        c.label((x, 0.75 * sgn), name, pos=side, size="scriptsize", color=col)
        c.text((x, 1.6 if side == "above" else -1.8), year, size="scriptsize", color="muted")
