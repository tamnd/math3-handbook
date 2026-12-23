"""T5, Chapter 11, fig:lqfm-hyperbolic. The values of the hyperbolic form xy at the points with whole coordinates."""

from mhb.figlib import figure

N, V, R = 3, 2, 3.45
ZEROS = [(x, y) for x in range(-N, N + 1) for y in range(-N, N + 1) if x * y == 0]
assert len(ZEROS) == 4 * N + 1 and all(a * 1 == a for a in range(-N, N + 1))

ALT = ("A square of 49 points with the numbers xy at them, from -9 to 9. The horizontal and the vertical line through "
       "the center have the accent color, and all the numbers on them are 0. The two branches of xy = 2 are drawn "
       "in the upper right and lower left quarter, the two dashed branches of xy = -2 in the other quarters.")


@figure("t5-lqfm-hyperbolic", size=(3.3, 3.0), alt=ALT)
def plot(c):
    c.view(-R - 0.35, R + 0.75, -R - 0.2, R + 0.6)
    c.arrow((-R, 0), (R + 0.2, 0), color="accent", width=1.2)
    c.arrow((0, -R), (0, R + 0.2), color="accent", width=1.2)
    c.label((R + 0.5, 0), "x", pos="center", size="footnotesize", gap=0)
    c.label((0, R + 0.45), "y", pos="center", size="footnotesize", gap=0)
    for s in (1, -1):
        for t in (1, -1):
            pts = [(t * (V / R) * (R * R / V) ** (i / 40), 0) for i in range(41)]
            c.curve([(x, s * V / x) for x, _ in pts], color="ink", width=0.8, dash="solid" if s > 0 else "dashed")
    for x in range(-N, N + 1):
        for y in range(-N, N + 1):
            c.label((x, y), str(x * y), pos="center", size="scriptsize", color="accent" if x * y == 0 else "ink",
                    gap=0, halo=True)
