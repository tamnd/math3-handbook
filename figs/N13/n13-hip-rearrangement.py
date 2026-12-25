"""N13, Chapter 2, fig:hip-rearrangement. A function with two peaks and its decreasing rearrangement.

f is a tent of height 2 over [0, 2] plus a tent of height 1 over [5/2, 9/2]. Then d_f(a) = (2 - a) + (2 - 2a) for
a <= 1 and 2 - a for 1 <= a <= 2, and f*(t) = 2 - t for t <= 1 and (4 - t)/3 for 1 <= t <= 4. The program checks that
the level sets have the same length, and that at the height 1/2 the lengths are 3/2 + 1 = 5/2.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def tent(x, a, b, h):
    m, w = (a + b) / 2, (b - a) / 2
    return max(Fr(0), h * (1 - abs(x - m) / w))


def f(x):
    return tent(x, Fr(0), Fr(2), Fr(2)) + tent(x, Fr(5, 2), Fr(9, 2), Fr(1))


def star(t):
    return 2 - t if t <= 1 else max(Fr(0), (4 - t) / 3)


def d(a):
    return (2 - a) + (2 - 2 * a) if a <= 1 else 2 - a


for k in range(1, 20):
    a = Fr(k, 10)
    n = 4500
    count = sum(f(Fr(2 * j + 1, 2 * n) * Fr(9, 2)) > a for j in range(n))
    assert abs(Fr(count, n) * Fr(9, 2) - d(a)) < Fr(1, 200)
    assert star(d(a)) == a
assert d(Fr(1, 2)) == Fr(3, 2) + 1 == Fr(5, 2)

ALT = ("Two panels. Left: the graph of f with a peak of height 2 over [0, 2] and a peak of height 1 over [2.5, 4.5]. "
       "At the height 1/2 two thick segments of the lengths 3/2 and 1 lie under the graph. Right: the decreasing graph "
       "of f*, from (0, 2) by way of (1, 1) to (4, 0). At the height 1/2 one thick segment has the length 5/2.")


@figure("n13-hip-rearrangement", size=(FULL * 0.95, 2.0), panels=2, share=True, aspect="equal", alt=ALT)
def rearrangement(left, right):
    left.axes(0, 4.5, 0, 2, xlabel="x", ylabel="", xticks=[2, 2.5, 4.5],
              xticklabels=["2", r"\frac52", r"\frac92"], yticks=[0.5, 1, 2], yticklabels=[r"\frac12", "1", "2"],
              over=0.3)
    left.region([(0, 0), (1, 2), (2, 0)], color="muted")
    left.region([(2.5, 0), (3.5, 1), (4.5, 0)], color="muted")
    left.path([(0, 0), (1, 2), (2, 0), (2.5, 0), (3.5, 1), (4.5, 0)], color="ink", width=1.2)
    left.segment((0.25, 0.5), (1.75, 0.5), color="accent", width=2.2)
    left.segment((3, 0.5), (4, 0.5), color="accent", width=2.2)
    left.label((1, 0.5), r"\frac32", pos="above", color="accent", size="scriptsize")
    left.label((3.5, 0.5), "1", pos="below", color="accent", size="scriptsize", gap=3)
    left.caption = "$f$"
    right.axes(0, 4.5, 0, 2, xlabel="t", ylabel="", xticks=[1, 2.5, 4], xticklabels=["1", r"\frac52", "4"],
               yticks=[0.5, 1, 2], yticklabels=[r"\frac12", "1", "2"], over=0.3)
    right.region([(0, 0), (0, 2), (1, 1), (4, 0)], color="muted")
    right.path([(0, 2), (1, 1), (4, 0)], color="ink", width=1.2)
    right.segment((0, 0.5), (2.5, 0.5), color="accent", width=2.2)
    right.label((1.1, 0.5), r"\frac32 + 1", pos="below", color="accent", size="scriptsize", gap=2)
    right.caption = "$f^*$"
