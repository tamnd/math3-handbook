"""N7, Chapter 3, fig:bop-shift. The sequence x_k = 2^(1-k) and its right and left shifts.

The right shift puts 0 in front: Sx = (0, 1, 1/2, ...). The left shift drops the first term: S*x = (1/2, 1/4, ...),
which is x/2, so x is an eigenvector of S* for the eigenvalue 1/2. The program checks S*S = I on x, S*x = x/2 and
||Sx|| = ||x|| on the first 60 terms.
"""

from mhb.figlib import FULL, figure

K = 8
TERMS = 60
X = [2.0 ** (1 - k) for k in range(1, TERMS + 1)]


def right(x):
    return [0.0] + x[:-1]


def left(x):
    return x[1:] + [0.0]


assert left(right(X))[:-1] == X[:-1]
assert all(abs(a - b / 2) < 1e-15 for a, b in zip(left(X)[:-1], X[:-1]))
assert abs(sum(t * t for t in right(X)) - sum(t * t for t in X)) < 1e-12
assert abs(sum(t * t for t in X) - 4 / 3) < 1e-12

ALT = ("Three bar charts side by side over k = 1 to 8. Left, the sequence x with the bars 1, 1/2, 1/4 and so on, each "
       "half the one before. Middle, the right shift Sx: the bar at k = 1 is 0, and the bars of x follow, moved one "
       "place to the right. Right, the left shift: the bars 1/2, 1/4 and so on, the bars of x moved one place to the "
       "left, each half as high as the bar of x at the same place.")


def bars(c, seq, caption):
    c.axes(0, K + 0.8, 0, 1.15, xlabel="k", ylabel="", xticks=[1, 4, 8], yticks=[0.5, 1], over=0.06)
    for k in range(1, K + 1):
        h = seq[k - 1]
        if h > 0:
            c.region([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, h), (k - 0.3, h)], color="accent", k=0.55,
                     edge="accent", width=0.5)
    c.caption = caption


@figure("n7-bop-shift", size=(FULL, 1.6), panels=3, share=True, aspect="auto", alt=ALT)
def shift(a, b, d):
    bars(a, X, "$x$")
    bars(b, right(X), "$S x$")
    bars(d, left(X), "$S^* x$")
