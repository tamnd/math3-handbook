"""N7, Chapter 6, fig:refl-holder-equality. The case of equality in Hoelder's inequality for f(t) = 2 - 3t in L^3[0, 1].

||f||_3^3 = 17/12, and the norming function u_f = |f|^2 sgn f / ||f||_3^2 has |u_f|^{3/2} = (12/17) |f|^3, so the two
curves are in proportion and int f u_f = ||f||_3 ||u_f||_{3/2}. For g = f the curves |f|^3 and |g|^{3/2} are not in
proportion, and int f g = 1 is less than ||f||_3 ||g||_{3/2}. The program checks the norms, the ratio and the two
integrals with the midpoint rule.
"""

from mhb.figlib import FULL, figure

M = 20000
MID = [(i + 0.5) / M for i in range(M)]
N3 = (17 / 12) ** (1 / 3)


def f(t):
    return 2 - 3 * t


def u(t):
    return f(t) * abs(f(t)) / N3 ** 2


def mean(fn):
    return sum(fn(t) for t in MID) / M


assert abs(mean(lambda t: abs(f(t)) ** 3) - 17 / 12) < 1e-6
assert abs(mean(lambda t: abs(u(t)) ** 1.5) - 1) < 1e-6
assert abs(mean(lambda t: f(t) * u(t)) - N3) < 1e-6
assert all(abs(abs(u(t)) ** 1.5 - 12 / 17 * abs(f(t)) ** 3) < 1e-9 for t in MID[::100])
N32 = mean(lambda t: abs(f(t)) ** 1.5) ** (2 / 3)
assert abs(mean(lambda t: f(t) ** 2) - 1) < 1e-6
assert 1 < 0.97 * N3 * N32

T = [i / 200 for i in range(201)]

ALT = ("Two panels over the interval from 0 to 1. Left: the curve of the cube of the absolute value of f = 2 - 3t, "
       "from 8 down to 0 at t = 2/3 and up to 1, and a lower curve of the same shape, about 0.7 times as high, for "
       "the norming function. Right: the same curve for f, and a flatter curve from about 2.8 down to 0 at t = 2/3 "
       "and up to 1, which is not a fixed multiple of the first one.")


def panel(c, other, name):
    c.axes(0, 1.05, 0, 8.6, xlabel="t", ylabel="", xticks=[1], yticks=[2, 4, 6, 8], over=0.08)
    c.path([(t, abs(f(t)) ** 3) for t in T], color="series1", width=0.9)
    c.path([(t, abs(other(t)) ** 1.5) for t in T], color="series2", width=0.9)
    c.label((0.13, abs(f(0.13)) ** 3), "|f|^3", pos="above right", size="scriptsize", gap=2)
    c.label((0.25, abs(other(0.25)) ** 1.5), name, pos="below left", size="scriptsize", gap=2)


@figure("n7-refl-holder-equality", size=(FULL, 2.1), panels=2, share=True, aspect="auto", alt=ALT)
def holder(left, right):
    panel(left, u, "|u_f|^{3/2}")
    left.caption = "$g = u_f$: in proportion"
    panel(right, f, "|g|^{3/2}")
    right.caption = "$g = f$: not in proportion"
