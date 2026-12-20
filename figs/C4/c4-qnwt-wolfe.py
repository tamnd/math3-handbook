"""C4, Chapter 8, fig:qnwt-wolfe. The steps that satisfy the Wolfe conditions on one line.

The function phi(t) = 1 - 1.35 t + 1.8 t^2 - 0.85 t^3 + 0.125 t^4 has phi'(t) = 0.5 (t - 0.6)(t - 1.5)(t - 3), so
phi'(0) = -1.35, local minimizers at t = 0.6 and t = 3 and a local maximizer at t = 1.5. With c1 = 0.1 (larger than
the usual 10^{-4}, so that the line is visible) phi(t) - phi(0) - c1 t phi'(0) = 0.125 t (t - 1.8)(t^2 - 5t + 5.4),
so the sufficient decrease holds for t <= (5 - sqrt 3.4)/2 = 1.578 and for t in [1.8, (5 + sqrt 3.4)/2 = 3.422].
With c2 = 0.5 the curvature condition phi'(t) >= c2 phi'(0) = -0.675 fails only for t < 0.220. Both conditions hold
on [0.220, 1.578] and [1.8, 3.422]. The program finds the end points by bisection and checks them."""

from mhb.figlib import WIDE, figure

C1, C2 = 0.1, 0.5


def phi(t):
    return 1 - 1.35 * t + 1.8 * t ** 2 - 0.85 * t ** 3 + 0.125 * t ** 4


def dphi(t):
    return 0.5 * (t - 0.6) * (t - 1.5) * (t - 3)


D0 = dphi(0)
assert abs(D0 + 1.35) < 1e-12 and all(abs(dphi(t)) < 1e-12 for t in (0.6, 1.5, 3))
assert abs((phi(1e-6) - phi(0)) / 1e-6 - D0) < 1e-5


def root(h, a, b):
    ha = h(a)
    for _ in range(80):
        m = (a + b) / 2
        if (h(m) > 0) == (ha > 0):
            a, ha = m, h(m)
        else:
            b = m
    return (a + b) / 2


def armijo(t):
    return phi(t) - (phi(0) + C1 * t * D0)


def curv(t):
    return dphi(t) - C2 * D0


A0 = root(curv, 0.0, 0.6)          # phi' = c2 phi'(0) before the first minimizer
A1 = root(armijo, 1.5, 1.7)        # the sufficient decrease fails here
A3 = root(armijo, 3.0, 3.6)        # the line crosses phi for the last time
R = 3.4 ** 0.5
assert abs(A0 - 0.2204) < 1e-4 and abs(A1 - (5 - R) / 2) < 1e-12 and abs(A3 - (5 + R) / 2) < 1e-12
assert abs(armijo(1.8)) < 1e-12 and min(dphi(1.5 + k / 100) for k in range(211)) > C2 * D0
B1 = 1.8
SETS = [(A0, A1), (B1, A3)]
for a, b in SETS:                  # check both conditions inside each interval and fail just outside
    for k in range(1, 50):
        t = a + (b - a) * k / 50
        assert armijo(t) <= 0 and curv(t) >= 0
for t in (A0 - 0.01, A1 + 0.01, B1 - 0.01, A3 + 0.01):
    assert armijo(t) > 0 or curv(t) < 0

ALT = ("The graph of a function phi of the step t on [0, 3.6], with a first dip near t = 0.6, a bump near t = 1.5 "
       "and a deeper dip near t = 3. A straight dashed line falls slowly from phi(0) = 1. A short line piece with the "
       "slope c2 phi'(0) touches the curve at t = 0.22. Two shaded bands on the t axis, from 0.22 to "
       "1.58 and from 1.8 to 3.42, mark the steps that satisfy both Wolfe conditions.")


@figure("c4-qnwt-wolfe", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def wolfe(c):
    c.view(-0.25, 3.95, -0.2, 1.25)
    c.axes(0, 3.6, 0, 1.0, xlabel="t", ylabel="", xticks=[1, 2, 3], yticks=[1], zero="0")
    for a, b in SETS:
        c.region([(a, 0), (b, 0), (b, 0.07), (a, 0.07)], color="accent", edge="accent", width=0.4)
    c.segment((0, 1), (0.42, 1 + 0.42 * D0), color="muted", width=0.6, dash="dashed")
    c.segment((0, 1), (3.6, 1 + C1 * 3.6 * D0), color="ink", width=0.7, dash="dashed")
    c.function(phi, 0, 3.6, color="accent", width=1.2)
    t = A0
    c.segment((t - 0.17, phi(t) - 0.17 * C2 * D0), (t + 0.36, phi(t) + 0.36 * C2 * D0), color="ink", width=0.9)
    c.label((t + 0.36, phi(t) + 0.36 * C2 * D0), r"\text{slope } c_2 \varphi'(0)", pos="below", size="footnotesize",
            halo=True)
    c.point((t, phi(t)), color="ink", r=1.3)
    c.label((3.6, 1 + C1 * 3.6 * D0), r"\varphi(0) + c_1 t \varphi'(0)", pos="above left", halo=True)
    c.label((0.95, phi(0.95)), r"\varphi(t)", pos="above", halo=True)
    c.label(((B1 + A3) / 2, 0.07), r"\text{acceptable}", pos="above", size="footnotesize", halo=True)
