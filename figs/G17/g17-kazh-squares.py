"""G17, Chapter 8, fig:kazh-squares.

The value x^2 - x with x = 2 - 2 cos t of the element Delta^2 - Delta of the group ring of Z at the character
k -> e^(ikt). The program checks the zeros at 0 and at +-pi/3, the least value -1/4 and the sign between them.
"""

import math

from mhb.figlib import WIDE, figure, tint


def f(t):
    x = 2 - 2 * math.cos(t)
    return x * x - x


Z = math.pi / 3
END = math.pi / 2
assert abs(f(Z)) < 1e-12 and f(0) == 0 and abs(f(END) - 2) < 1e-12
assert all(f(Z * k / 100) < 0 for k in range(1, 100)) and all(f(Z + (math.pi - Z) * k / 100) > 0 for k in range(1, 101))
LOW = math.acos(0.75)
assert abs(f(LOW) + 0.25) < 1e-12 and min(f(Z * k / 1000) for k in range(1001)) >= -0.25 - 1e-12
ALT = ("A curve that is symmetric about the vertical axis. It is 0 at the angle 0, goes down to minus one quarter on "
       "both sides, meets the horizontal axis again at plus and minus pi over 3, and rises to 2 at plus and minus pi "
       "over 2. The two small regions under the axis are shaded.")


@figure("g17-kazh-squares", size=(WIDE, 2.3), aspect="free", alt=ALT)
def squares(c):
    c.view(-2.05, 2.05, -0.62, 2.55)
    for s in (1, -1):
        c.path([(s * Z * k / 60, f(Z * k / 60)) for k in range(61)], closed=True, color=None, fill=tint("accent", 0.7))
    c.axes(-END, END, -0.4, 2, xlabel=r"\theta", ylabel="", xticks=[-END, -Z, Z, END], yticks=[1, 2], over=0.25,
           xticklabels=[r"$-\frac{\pi}{2}$", "", "", r"$\frac{\pi}{2}$"],
           yticklabels=["$1$", "$2$"], zero="")
    c.path([(END * k / 100, f(END * k / 100)) for k in range(-100, 101)], color="accent", width=1.3)
    c.label((-Z, 0), r"-\frac{\pi}{3}", pos="above right", size="footnotesize", gap=4)
    c.label((Z, 0), r"\frac{\pi}{3}", pos="above left", size="footnotesize", gap=4)
    c.label((1.4, f(1.4)), r"\Delta^2 - \Delta", pos="left", color="accent", gap=5)
