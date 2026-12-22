"""P4, Chapter 4, fig:mixt-cycle-coupling. Two lazy walks on the cycle of 20 states that move one at a time.

In each step a fair coin chooses the walk that moves, and a second fair coin its direction. After they meet, the walks
move together. The path is a simulation with a fixed seed.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, SEED = 20, 3


def run(seed):
    rng = np.random.default_rng(seed)
    x, y = [0], [10]
    meet = None
    while len(x) < 151:
        s = 1 if rng.random() < 0.5 else -1
        mover = rng.random() < 0.5
        if x[-1] == y[-1]:
            step = s if mover else 0
            x.append((x[-1] + step) % N)
            y.append(x[-1])
        elif mover:
            x.append((x[-1] + s) % N)
            y.append(y[-1])
        else:
            x.append(x[-1])
            y.append((y[-1] + s) % N)
        if meet is None and x[-1] == y[-1]:
            meet = len(x) - 1
    return x, y, meet


X, Y, MEET = run(SEED)
assert MEET == 116, MEET
GAP = [(b - a) % N for a, b in zip(X, Y)]
GAP[MEET] = N if GAP[MEET - 1] == N - 1 else 0
assert GAP[MEET] == N and all((g - h) % N in (1, N - 1) for g, h in zip(GAP[:MEET], GAP[1:MEET + 1]))

ALT = ("Panel a shows two paths on a cycle of 20 states against the time, one from 0 and one from 10. They meet after "
       "116 steps and stay together from then on. Panel b shows the distance between them along the cycle, a simple "
       "random walk from 10 that stops when it reaches 0 or 20, here at 20.")


def pieces(z, t0, t1):
    """The path cut where it jumps between 0 and N - 1."""
    out = [[]]
    for t in range(t0, t1 + 1):
        if out[-1] and abs(z[t] - out[-1][-1][1]) > 1:
            out.append([])
        out[-1].append((t, z[t]))
    return [p for p in out if len(p) > 1]


@figure("p4-mixt-cycle-coupling", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def coupling(a, b):
    a.axes(0, 150, 0, 19, xlabel=r"t", ylabel=r"\text{state}", xticks=[MEET, 150], yticks=[10, 19], over=1.5, zero="")
    for z, col in ((X, "series1"), (Y, "series2")):
        for p in pieces(z, 0, MEET):
            a.path(p, color=col, width=0.8)
    for p in pieces(X, MEET, 150):
        a.path(p, color="ink", width=0.8)
    a.path([(MEET, 0), (MEET, X[MEET])], color="muted", width=0.6, dash="dashed")
    a.point((MEET, X[MEET]), color="ink", r=2.0)
    a.caption = r"two walks, from $0$ and from $10$"
    b.axes(0, 150, 0, 20, xlabel=r"t", ylabel=r"D_t", xticks=[MEET, 150], yticks=[10, 20], over=1.5, zero="")
    b.path([(0, 20), (120, 20)], color="muted", width=0.6, dash="dashed")
    b.path(list(enumerate(GAP[:MEET + 1])), color="series3", width=0.8)
    b.point((MEET, GAP[MEET]), color="ink", r=2.0)
    b.caption = r"the difference $D_t$ along the cycle"
