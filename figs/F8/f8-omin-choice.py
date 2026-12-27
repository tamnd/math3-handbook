"""F8 Chapter 13, fig:omin-choice. A set Z in the plane and the point that the recipe of definable choice takes.

For -3 < x < 0 the fiber is the open interval (1/4 + (x + 3/2)^2/6, 3 + x/3), for 0 <= x <= 2 it is the closed interval
[1/2 + x/4, 13/5], and for x > 2 it is the open half-line above 3/5 + (x - 2)/5. The program checks that the chosen
point lies in the fiber and that the choice has jumps at 0 and 2.
"""

from mhb.figlib import FULL, figure

TOP = 3.4


def low(x):
    return 0.25 + (x + 1.5) ** 2 / 6 if x < 0 else 0.5 + x / 4 if x <= 2 else 0.6 + (x - 2) / 5


def high(x):
    return 3 + x / 3 if x < 0 else 2.6 if x <= 2 else TOP


def choose(x):
    return (low(x) + high(x)) / 2 if x < 0 else low(x) if x <= 2 else low(x) + 1


for k in range(-299, 451):
    x = k / 100
    assert low(x) <= choose(x) < high(x) and (0 <= x <= 2 or low(x) < choose(x))
assert abs(choose(-1e-9) - choose(0)) > 1 and abs(choose(2 + 1e-9) - choose(2)) > 0.5

ALT = ("A shaded set over the x axis in three parts. Left of 0 it is a band between two curves, and a colored line "
       "runs in the middle of the band. From 0 to 2 the colored line runs along the lower edge. Right of 2 the set "
       "goes up without end, and the colored line runs above the lower edge at a constant distance, marked 1.")


@figure("f8-omin-choice", size=(FULL * 0.75, 2.3), aspect="auto", alt=ALT)
def choice(c):
    parts = [(-3, -1e-9), (0, 2), (2 + 1e-9, 4.5)]
    for a, b in parts:
        xs = [a + (b - a) * k / 40 for k in range(41)]
        c.region([(x, low(x)) for x in xs] + [(x, high(x)) for x in reversed(xs)], "muted", 0.8)
    for i, (a, b) in enumerate(parts):
        xs = [a + (b - a) * k / 40 for k in range(41)]
        if i != 1:
            c.curve([(x, low(x)) for x in xs], color="muted", width=0.6, dash="dashed")
        if i != 2:
            c.curve([(x, high(x)) for x in xs], color="muted", width=0.6, dash="dashed" if i == 0 else None)
        c.curve([(x, choose(x)) for x in xs], color="accent", width=1.6)
    c.arrow((-3.3, 0), (4.9, 0), color="ink", width=0.5)
    c.label((4.9, 0), "x", pos="right", size="footnotesize", gap=3)
    for x in (0, 2):
        c.tick((x, 0))
        c.label((x, 0), str(x), pos="below", size="footnotesize", gap=5)
        c.point((x, choose(x)), r=2.2, color="accent")
        c.point((x, choose(x - 1e-9) if x == 0 else choose(x + 1e-9)), r=2.2, hollow=True, color="accent")
    c.arrow((3.6, low(3.6)), (3.6, choose(3.6)), width=0.5)
    c.label((3.6, low(3.6) + 0.5), "1", pos="right", size="footnotesize", gap=3)
    c.label((-2.3, 1.75), "Z", pos="center", size="small")
