"""G8, Chapter 12, fig:boch-bochner.

The first Betti numbers of eight compact manifolds, by @ex:boch-list and @ex:boch-nil: S^3, RP^2, S^1 x S^2, T^2, the Klein bottle K, the
Hantzsche-Wendt manifold HW, the surface of genus 2 with K = -1, and the nilmanifold N. The bars show the bound n for the first six,
which have Ric >= 0. Below each name is the sign of Ric. The program checks that b_1 <= n for these six, with equality only for T^2.
"""

from g8rcurkit import Plot
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

LIST = [("S^3", 3, 0, "> 0"), (r"\mathbb{R}P^2", 2, 0, "> 0"), (r"S^1 \times S^2", 3, 1, r"\ge 0"), ("T^2", 2, 2, "= 0"),
        ("K", 2, 1, "= 0"), ("HW", 3, 0, "= 0"), (r"\Sigma_2", 2, 4, "< 0"), ("N", 3, 2, r"\pm")]
for name, n, b1, sign in LIST[:6]:
    assert b1 <= n and (b1 == n) == (name == "T^2")
ALT = ("Eight columns with a dot for the first Betti number. The first six have a bar that ends at the dimension, "
       "and the dot is on the top of the bar only for the torus. The last two have no bar: the dot of the surface of "
       "genus 2 is at 4, and the dot of N is at 2.")


@figure("g8-boch-bochner", size=(FULL, 2.4), alt=ALT)
def picture(ax):
    p = Plot(ax, (0.4, 8.6), (0, 4.4), ylabel="b_1", yticks=[(k, str(k)) for k in range(1, 5)], W=6.4, H=2.2)
    for k, (name, n, b1, sign) in enumerate(LIST, 1):
        if k <= 6:
            p.bar(k, 0.56, 0, n, tint("accent", 0.8), edge="accent")
        ax.label((p.x(k), -0.26), name, pos="center", size="footnotesize")
        ax.label((p.x(k), -0.62), sign, pos="center", size="footnotesize")
        p.dot((k, b1), color="ink", r=2.3)
    ax.label((p.x(0.4), -0.62), r"\operatorname{Ric}", pos="left", size="footnotesize", gap=6)
