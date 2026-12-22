"""N11, Chapter 8, fig:eei-pohozaev. u(0) for the positive radial solution of -Delta u = u^(p-1) in the unit ball of R^3.

The solution with the value 1 at the center is computed by the rule of Runge and Kutta up to its first zero z. By
scaling u(0) = z^(2 / (p - 2)).
"""

from mhb.figlib import FULL, figure


def zero(p):
    r, u, v = 1e-4, 1.0, -1e-4 / 3

    def f(r, u, v):
        return v, -2 * v / r - max(u, 0.0) ** (p - 1)

    while True:
        h = 4e-3 * max(1.0, r / 5)
        a = f(r, u, v)
        b = f(r + h / 2, u + h / 2 * a[0], v + h / 2 * a[1])
        c = f(r + h / 2, u + h / 2 * b[0], v + h / 2 * b[1])
        d = f(r + h, u + h * c[0], v + h * c[1])
        w = u + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        if w <= 0:
            return r + h * u / (u - w)
        r, u, v = r + h, w, v + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])


def top(p):
    return zero(p) ** (2 / (p - 2))


PS = [2.93 + i * (5.93 - 2.93) / 100 for i in range(101)]
VALUES = [top(p) for p in PS]
assert abs(top(4) - 6.897) < 2e-3 and abs(top(5.5) - 7.225) < 5e-3
LOW = min(VALUES)
assert abs(LOW - 5.98) < 5e-3 and abs(PS[VALUES.index(LOW)] - 4.8) < 0.05

ALT = ("A curve over p from 2 to 6. It falls steeply from above 20 near p = 3, is flat with the lowest value 6 near p = "
       "4.8, and rises steeply toward the dashed vertical line p = 6.")


@figure("n11-eei-pohozaev", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def draw(c):
    c.axes(2, 6.4, 0, 20, xlabel="p", ylabel="u(0)", origin=(2, 0), xticks=[2, 3, 4, 5, 6], yticks=[5, 10, 15, 20],
           over=0.3)
    c.path([(p, v) for p, v in zip(PS, VALUES) if v <= 21], color="accent", width=1.3)
    c.segment((6, 0), (6, 20), color="muted", width=0.8, dash="dashed")
    c.point((4, top(4)), "6.897", pos="above right", color="ink", r=2)
