"""N11, Chapter 7, fig:ecz-gehring. The constant of eq:ecz-reverse-power and the exponent of ex:ecz-radial."""

import math

from mhb.figlib import FULL, figure


def constant(q, a=0.5, n=2):
    return (n / (n - a * q)) ** (1 / q) * (n - a) / n


def limit(k):
    return 2 / (1 - 1 / math.sqrt(k))


def ball_mean(e, m=200000):
    """The mean of |x|^(-e) over the unit disc, by the midpoint rule in s = r^2."""
    return sum(((i + 0.5) / m) ** (-e / 2) for i in range(m)) / m


for Q in (1.5, 2.0):
    assert abs(ball_mean(0.5 * Q) ** (1 / Q) / ball_mean(0.5) - constant(Q)) < 2e-3
assert abs(constant(1) - 1) < 1e-12 and constant(3.9999) > 9 and limit(4) == 4

ALT = ("(a) A curve that starts at the height 1 for q = 1, rises slowly, and goes up steeply at the dashed vertical "
       "line q = 4. (b) A curve that falls from high values near the ratio 1 through the marked point (4, 4) toward "
       "the dashed horizontal line at the height 2.")


@figure("n11-ecz-gehring", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(1, 4.4, 0, 4, xlabel="q", ylabel="", origin=(1, 0), xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4], over=0.25)
    qs = [4 - 3 * (1 - i / 200) ** 4 - 0.004 for i in range(201)]
    one.path([(q, constant(q)) for q in qs if q >= 1], color="accent", width=1.3)
    one.segment((4, 0), (4, 4), color="muted", width=0.8, dash="dashed")
    two.axes(1, 16, 0, 10, xlabel=r"a_1/a_0", ylabel="p", origin=(1, 0), xticks=[1, 4, 8, 12, 16], yticks=[2, 4, 6, 8, 10],
             over=0.6)
    two.path([(1.57 + 14.4 * (i / 200) ** 2, limit(1.57 + 14.4 * (i / 200) ** 2)) for i in range(201)], color="accent",
             width=1.3)
    two.segment((1, 2), (16, 2), color="muted", width=0.8, dash="dashed")
    two.point((4, 4), "(4, 4)", pos="above right", color="ink", r=2)
