"""N7, Chapter 7, fig:wtop-ball-c0. A point of the unit ball of c_0 is the midpoint of two points of the ball.

The point x has the first twelve coordinates below, which tend to 0 and lie in [-1, 1]. At the place N = 4 the
coordinate x_4 = 0.3 has |x_4| < 1/2. Then x + e_4/2 and x - e_4/2 have the coordinates 0.8 and -0.2 at the place 4,
the other coordinates of x, and the norm at most 1. The program checks that both points are in the ball and that x is
their midpoint.
"""

from mhb.figlib import FULL, figure

X = [0.9, -0.75, 0.6, 0.3, -0.55, 0.42, -0.3, 0.22, -0.15, 0.1, -0.06, 0.03]
N = 4
assert max(abs(t) for t in X) <= 1 and abs(X[N - 1]) < 0.5
UP = [t + (0.5 if k == N else 0.0) for k, t in enumerate(X, 1)]
DOWN = [t - (0.5 if k == N else 0.0) for k, t in enumerate(X, 1)]
assert max(abs(t) for t in UP) <= 1 and max(abs(t) for t in DOWN) <= 1
assert all(abs((a + b) / 2 - t) < 1e-15 for a, b, t in zip(UP, DOWN, X))
assert sum(1 for a, b in zip(UP, DOWN) if a != b) == 1

ALT = ("Twelve dots for the coordinates of a point x of the unit ball of c_0, some positive and some negative, that "
       "come close to 0, between dashed lines at heights 1 and -1. At the place 4 a vertical segment goes from 0.3 - "
       "1/2 to 0.3 + 1/2 with hollow dots at its ends, the coordinates of x - e_4/2 and x + e_4/2.")


@figure("n7-wtop-ball-c0", size=(FULL, 2.0), aspect="auto", alt=ALT)
def ball_c0(c):
    c.axes(0, len(X) + 0.8, -1.2, 1.25, xlabel="k", ylabel="", xticks=[1, 8, 12], yticks=[-1, 1], over=0.3,
           zero="")
    for h in (-1, 1):
        c.segment((0, h), (len(X) + 0.8, h), color="muted", width=0.5, dash="dashed")
    c.segment((0, 0), (len(X) + 0.8, 0), color="muted", width=0.4)
    c.segment((N, DOWN[N - 1]), (N, UP[N - 1]), color="accent", width=1.4)
    for k, t in enumerate(X, 1):
        c.point((k, t), r=1.5, color="ink")
    c.point((N, UP[N - 1]), r=1.6, color="accent", hollow=True)
    c.point((N, DOWN[N - 1]), r=1.6, color="accent", hollow=True)
    c.label((N, UP[N - 1]), r"x + \tfrac12 e_N", pos="right", size="scriptsize", color="accent", gap=4)
    c.label((N, DOWN[N - 1]), r"x - \tfrac12 e_N", pos="right", size="scriptsize", color="accent", gap=4)
    c.label((N, -1), "N = 4", pos="above", size="scriptsize", color="accent", gap=3)
    c.label((N, X[N - 1]), "x_N", pos="left", size="scriptsize", gap=3)
    c.label((1, X[0]), "x_1", pos="right", size="scriptsize", color="ink", gap=3)
