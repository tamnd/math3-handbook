"""P6, Chapter 6, fig:wsol-weak-strong. What is given and what is found, for a strong and for a weak solution.

Two columns of two boxes. In each column the upper box lists the data and the lower box what a solution must
provide, with an arrow between them. The program checks that the two columns do not overlap.
"""

from mhb.figlib import FULL, figure

from _wsol import box

W, H = 6.4, 1.9
LEFT, RIGHT = 3.4, 10.6
assert RIGHT - W / 2 - (LEFT + W / 2) >= 0.6

ALT = ("Two columns of two boxes, each with an arrow down from the upper box to the lower one. The left column is "
       "headed strong solution. Its upper box says: given a filtered space, a Brownian motion B and a start xi. Its "
       "lower box says: find X on this space, a function of xi and B. The right column is headed weak solution. Its "
       "upper box says: given b, sigma and the law mu of the start. Its lower box says: find a filtered space, a "
       "Brownian motion B and X, with X_0 of law mu.")


@figure("p6-wsol-weak-strong", size=(FULL, 2.0), alt=ALT)
def weak_strong(c):
    c.view(-0.1, 14.1, -0.3, 6.2)
    for x, head, given, found in (
            (LEFT, "strong solution", ["given: $b$, $\\sigma$, a filtered space,", "a Brownian motion $B$, a start $\\xi$"],
             ["find: $X$ on this space with $X_0 = \\xi$,", "a function of $\\xi$ and $B$"]),
            (RIGHT, "weak solution", ["given: $b$, $\\sigma$ and the law $\\mu$", "of the start"],
             ["find: a filtered space, a Brownian", "motion $B$ and $X$, with $X_0 \\sim \\mu$"])):
        c.text((x, 5.85), head, size="small")
        box(c, x, 4.4, W, H, given)
        box(c, x, 1.0, W, H, found, color="accent", width=0.9)
        c.arrow((x, 4.4 - H / 2), (x, 1.0 + H / 2), width=0.6)
