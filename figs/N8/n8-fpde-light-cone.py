"""N8, Chapter 12, fig:fpde-light-cone. The shell that a wave in R^3 can reach, on the slice x_2 = x_3 = 0.

The data live in the ball of radius r = 1/2 about 0. By eq:fpde-kirchhoff the value at (x, t) uses the sphere of
radius t about x, and this sphere meets the ball only if t - r <= |x| <= t + r. The program checks this set against
the least and greatest distance of the points of the sphere from 0, and the times 1.5 and 2.5 at x_1 = 2.
"""

from mhb.figlib import FULL, figure

r, T, X = 0.5, 3.0, 3.0


def meets(x, t):
    # the points of the sphere of radius t about x have the distances from ||x| - t| to |x| + t from 0
    return abs(abs(x) - t) <= r


for i in range(-30, 31):
    for j in range(31):
        x, t = i / 10, j / 10 + 0.013
        assert meets(x, t) == (t - r <= abs(x) <= t + r)
hits = [j / 1000 for j in range(3001) if meets(2.0, j / 1000)]
assert (hits[0], hits[-1]) == (1.5, 2.5)

# The shaded set for x >= 0: below t = x + r, above t = x - r, inside the window.
RIGHT = [(0, 0), (r, 0), (X, X - r), (X, T), (T - r, T), (0, r)]

ALT = ("The x_1 axis runs to the right from -3 to 3 and the time t upwards from 0 to 3. A shaded band in the shape of "
       "a letter V starts at the segment from -1/2 to 1/2 and goes up on both sides along the dashed lines "
       "|x| = t. The region between the two arms is empty. A vertical segment at x_1 = 2 crosses the right arm from "
       "t = 1.5 to t = 2.5.")


@figure("n8-fpde-light-cone", size=(FULL * 0.7, 2.2), aspect="auto", alt=ALT)
def light_cone(c):
    c.region(RIGHT, color="accent")
    c.region([(-x, t) for x, t in RIGHT], color="accent")
    c.axes(-X, X, 0, T, xlabel="x_1", ylabel="t", xticks=[-2, -r, r, 2], xticklabels=["-2", "-r", "r", "2"],
           yticks=[1, 1.5, 2.5], over=0.2, zero="")
    for s in (1, -1):
        c.segment((0, 0), (s * X, T), color="ink", width=0.7, dash="dashed")
    c.segment((2, 0), (2, 1.5), color="muted", width=0.6, dash="dotted")
    c.segment((2, 1.5), (2, 2.5), color="ink", width=1.4)
    c.point((2, 1.5), r=1.2, color="ink")
    c.point((2, 2.5), r=1.2, color="ink")
    c.label((0.75, 2.4), "u = 0", pos="center", size="scriptsize")
    c.label((2.55, 0.7), "u = 0", pos="center", size="scriptsize")
