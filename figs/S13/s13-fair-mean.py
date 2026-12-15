"""S13, Chapter 10, fig:fair-mean. The spinner of the stall, with four equal parts that win 6, 2, 0 and 0, and the
mean win per game after each of 400 games. The games come from a fixed seed, so the figure and the text agree."""

import random
from fractions import Fraction

from mhb.figlib import FULL, figure
from _s13 import plane, spinner

Q = Fraction(1, 4)
WINS = [6, 2, 0, 0]
PARTS = [(Q, r"6", 0.6), (Q, r"2", 0.8), (Q, r"0", 1.0), (Q, r"0", 1.0)]


def games(seed=2, n=400):
    r = random.Random(seed)
    return [WINS[r.randrange(4)] for _ in range(n)]


@figure("s13-fair-mean", size=(FULL, 2.2), alt="Left: a spinner with four equal parts that win 6, 2, 0 and 0. Right: a graph of the mean win per game against the number of games, from 1 to 400. The line starts at 6, falls to 3 after 10 games and to 1.36 after 50 games, then stays close to a dashed line at 2 and ends at 2.02.")
def mean_win(c):
    xs = games()
    E = sum(Q * w for w in WINS)
    assert E == 2
    want = {10: 30, 50: 68, 100: 196, 200: 442, 400: 808}
    assert {n: sum(xs[:n]) for n in want} == want
    assert (xs.count(6), xs.count(2), xs.count(0)) == (104, 92, 204)
    spinner(c, (0.55, 0.55), 0.5, PARTS, start=90, pointer=None, size="footnotesize")
    P = plane(c, 0, 400, 0, 6, ux=0.0105, uy=0.28, xstep=50, ystep=1, xevery=2, yevery=2,
              names=(" ", "mean win per game"), at=(1.4, 0.0))
    c.text(P((200, -0.5)), "number of games", pos="below", size="footnotesize")
    c.path([P((0, E)), P((400, E))], color="ink", width=0.6, dash="dashed")
    total, pts = 0, []
    for n, w in enumerate(xs, start=1):
        total += w
        pts.append(P((n, total / n)))
    c.path(pts, color="accent", width=0.9)
