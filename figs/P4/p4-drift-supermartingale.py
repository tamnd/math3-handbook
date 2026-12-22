"""P4, Chapter 3, fig:drift-supermartingale. Nonnegative supermartingales along transient chains.

Panel (a): the walk on {0, 1, 2, ...} with p = 0.6 that stays at 0 when it cannot step down, from x = 2, and the
values f(X_n) = (2/3)^{X_n} on five paths. Panel (b): the outward walk on the integers, which steps up with the
probability 0.6 at x > 0, 0.4 at x < 0 and 1/2 at 0, from 0, and the values h(X_n) of the bounded harmonic function
h(x) = 1 - (1/2)(2/3)^x for x >= 0, h(-x) = 1 - h(x), on six paths. Both from numpy seed 5 (one generator, first
the five paths of (a)). The program checks that h is harmonic, that f is superharmonic, and that after 150 steps
each value in (a) is below 0.02 and each value in (b) is within 0.02 of 0 or 1, with both limits present.
"""

import numpy as np

from mhb.figlib import FULL, figure

R, STEPS = 2 / 3, 150


def h(x):
    return 1 - 0.5 * R ** x if x >= 0 else 0.5 * R ** (-x)


def up(x):
    return 0.6 if x > 0 else 0.4 if x < 0 else 0.5


assert all(abs(up(x) * h(x + 1) + (1 - up(x)) * h(x - 1) - h(x)) < 1e-12 for x in range(-30, 31))
assert 0.6 * R + 0.4 < 1
rng = np.random.default_rng(5)
A, B = [], []
for _ in range(5):
    x, v = 2, [R ** 2]
    for u in rng.random(STEPS):
        x = x + 1 if u < 0.6 else max(x - 1, 0)
        v.append(R ** x)
    A.append(v)
for _ in range(6):
    x, v = 0, [0.5]
    for u in rng.random(STEPS):
        x = x + 1 if u < up(x) else x - 1
        v.append(h(x))
    B.append(v)
if __name__ == "__main__":
    print([round(v[-1], 4) for v in A], [round(v[-1], 4) for v in B])
assert all(v[-1] < 0.02 for v in A)
assert all(min(v[-1], 1 - v[-1]) < 0.02 for v in B) and {round(v[-1]) for v in B} == {0, 1}

ALT = ("Two panels of paths over 150 steps. (a) Five paths jump up and down between 0 and 1 at first and then stay "
       "near 0. (b) Six paths start at one half; some settle near 1 and the others near 0.")
COLS = ["series1", "series2", "series3", "series4", "series5", "muted"]


@figure("p4-drift-supermartingale", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def supermartingale(a, b):
    for c, paths, yl in ((a, A, "f(X_n)"), (b, B, "h(X_n)")):
        c.axes(0, STEPS, 0, 1, xlabel="n", ylabel=yl, xticks=[50, 100, 150], yticks=[0.5, 1], over=0.1,
               origin=(0, 0))
        for v, col in zip(paths, COLS):
            c.curve([(float(n), float(y)) for n, y in enumerate(v)], color=col, width=0.6)
    a.caption = r"superharmonic $f(x) = (2/3)^x$"
    b.caption = r"harmonic $h$, outward walk"
