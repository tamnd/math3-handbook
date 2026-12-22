"""N9, Chapter 6, fig:pwv-reflection. A pulse that comes back from the fixed end x = 0 upside down.

On the line u = f(x + t) - f(t - x) with f(s) = (1 - (s - 4)^2)_+^3, an odd function of x. The program checks u(0, t) = 0,
the wave equation by differences, and that near t = 0 the solution for x > 0 is the pulse f(x + t).
"""

from mhb.figlib import FULL, figure


def f(s):
    return max(0.0, 1 - (s - 4) ** 2) ** 3


def u(x, t):
    return f(x + t) - f(t - x)


TIMES = (2.0, 3.5, 4.0, 4.5, 6.0)
for t in TIMES:
    assert u(0, t) == 0
    for x in (0.3, 1.1, 2.2):
        h = 1e-3
        tt = u(x, t + h) - 2 * u(x, t) + u(x, t - h)
        xx = u(x + h, t) - 2 * u(x, t) + u(x - h, t)
        assert abs(tt - xx) / h ** 2 < 1e-3
assert all(u(0.1 * i, 0) == f(0.1 * i) for i in range(80))

ALT = ("Five small panels for the times 2, 3.5, 4, 4.5 and 6 over x from -3.3 to 3.3. At time 2 a pulse above the axis is "
       "on the right side near x = 2 and its mirror image below the axis, dashed, near x = -2. At time 4 the string is "
       "flat on the whole. At time 6 the pulse on the right side is below the axis near x = 2.")


@figure("n9-pwv-reflection", size=(FULL * 0.95, 1.25), panels=5, share=False, aspect="auto", alt=ALT)
def draw(*panels):
    for c, t in zip(panels, TIMES):
        c.axes(-3.3, 3.3, -1.15, 1.15, xlabel="", ylabel="", xticks=[], yticks=[], over=0.05, zero="")
        c.function(lambda x, t=t: u(x, t), -3.2, 0, n=160, color="muted", width=0.6, dash="dashed")
        c.function(lambda x, t=t: u(x, t), 0, 3.2, n=160, color="series1", width=1.3)
        c.point((0, 0), color="ink", r=1.5)
        c.caption = f"$t = {t:g}$"
