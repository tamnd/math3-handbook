"""N23, Chapter 2, fig:eums-periodic. The periodic functions B~_n(x) = B_n(x - floor(x)) for n = 1, 2, 3 on [-1, 3].

B~_1 has the value -1/2 at the integers and the limit 1/2 from the left. B~_2 is continuous with corners: the slopes at
an integer are 1 from the left and -1 from the right. B~_3 has the derivative 3 B~_2, which is continuous. The program
checks these three facts.
"""

import math

from mhb.figlib import FULL, figure

B = {1: lambda x: x - 1 / 2, 2: lambda x: x * x - x + 1 / 6, 3: lambda x: x * (x - 1) * (x - 1 / 2)}


def tilde(n, x):
    return B[n](x - math.floor(x))


H = 1e-7
for k in range(-1, 3):
    assert tilde(1, k) == -0.5 and abs(tilde(1, k - H) - 0.5) < 1e-6
    left, right = (tilde(2, k) - tilde(2, k - H)) / H, (tilde(2, k + H) - tilde(2, k)) / H
    assert abs(left - 1) < 1e-5 and abs(right + 1) < 1e-5
    left, right = (tilde(3, k) - tilde(3, k - H)) / H, (tilde(3, k + H) - tilde(3, k)) / H
    assert abs(left - 0.5) < 1e-5 and abs(right - 0.5) < 1e-5

ALT = ("Three pictures on the interval from -1 to 3. The first one is a sawtooth: on each unit interval a line climbs "
       "from -1/2 to 1/2, and dots at the lower ends mark the values at the integers. The second one is a chain of "
       "parabolas that meet in corners at the height 1/6. The third one is a smooth wave that is 0 at the integers and "
       "in the middle between them.")


@figure("n23-eums-periodic", size=(FULL, 1.75), aspect="auto", alt=ALT, panels=3, share=False)
def periodic(a, b, d):
    for n, c, top, ticks, names in ((1, a, 0.5, [-0.5, 0.5], [r"-\tfrac12", r"\tfrac12"]),
                                    (2, b, 0.17, [1 / 6], [r"\tfrac16"]), (3, d, 0.05, [0.05], ["0.05"])):
        c.segment((-1.3, 0), (3.3, 0), color="muted", width=0.5)
        c.axes(-1.3, 3.5, -1.25 * top, 1.35 * top, xlabel="x", ylabel="", xticks=[-1, 0, 1, 2, 3], yticks=ticks + [0],
               yticklabels=names + ["0"], over=0.03 * top, zero="", origin=(-1.3, -1.25 * top))
        for k in range(-1, 3):
            c.curve([(k + i / 40, B[n](i / 40)) for i in range(41)], width=1.0)
        c.label((1.5, 1.27 * top), rf"\tilde B_{n}", pos="center", size="scriptsize", color="accent")
    a.points([(k, -0.5) for k in range(-1, 4)], color="accent", r=1.5)
