"""N6, Chapter 6, fig:mct-no-envelope. The smallest envelope of the spreading plateaus.

The plateaus (1/n) 1_[0, n] for n = 1, ..., 6 in thin grey lines, and their smallest envelope sup_n (1/n) 1_[0, n],
which is 1/k on (k - 1, k], as a thick staircase. Its area up to K is the harmonic sum 1 + 1/2 + ... + 1/K.

The program checks the envelope on a grid and the area up to 6.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

N = 6


def envelope(x):
    return max((1 / n if x <= n else 0.0) for n in range(1, 50))


for i in range(1, 600):
    x = i / 100
    k = int(-(-x // 1))
    assert abs(envelope(x) - 1 / k) < 1e-12
assert sum(Fraction(1, k) for k in range(1, N + 1)) == Fraction(49, 20)

ALT = ("Six thin grey rectangles from 0 to n of height 1 over n, for n from 1 to 6, all starting at the origin. A "
       "thick staircase runs along their tops: height 1 from 0 to 1, one half from 1 to 2, one third from 2 to 3, and "
       "so on down to one sixth from 5 to 6.")


@figure("n6-mct-no-envelope", size=(FULL * 0.8, 2.0), aspect="auto", alt=ALT)
def no_envelope(p):
    p.axes(0, 6.6, 0, 1.25, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.5, 1], over=0.2)
    for n in range(1, N + 1):
        p.path([(0, 1 / n), (n, 1 / n), (n, 0)], color="muted", width=0.5)
    pts = [(0, 1.0)]
    for k in range(1, N + 1):
        pts += [(k, 1 / k)]
        if k < N:
            pts += [(k, 1 / (k + 1))]
    p.path(pts, color="series1", width=2.0)
    p.label((3.5, 1 / 4), r"\sup_n w_n", pos="above", size="footnotesize", color="series1")
