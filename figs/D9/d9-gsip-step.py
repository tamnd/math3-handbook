"""D9, Chapter 9, fig:gsip-step. The indicator 1{s <= u} of a half-line, the indicator 1{s <= u + eta}, and two
smooth steps between them: psi(s) = q((s - u)/eta) with q(t) = 1 - 10t^3 + 15t^4 - 6t^5 (two continuous
derivatives) and the step with r(t) = 1 - 35t^4 + 84t^5 - 70t^6 + 20t^7 (three continuous derivatives), both
equal to 1 for t <= 0 and to 0 for t >= 1. Here u = 0 and eta = 1.

The program checks the values and the first derivatives of q and r at 0 and 1, that both fall on [0, 1], that
1{s <= u} <= psi(s) <= 1{s <= u + eta} on a grid, and the largest values 60 of |q'''| and 840 of |r''''| on
[0, 1].
"""

from mhb.figlib import figure, style

Q = [1, 0, 0, -10, 15, -6]
R = [1, 0, 0, 0, -35, 84, -70, 20]


def ev(c, t):
    s = 0.0
    for a in reversed(c):
        s = s * t + a
    return s


def der(c):
    return [i * c[i] for i in range(1, len(c))]


def step(c, t):
    return 1.0 if t <= 0 else 0.0 if t >= 1 else ev(c, t)


for c, k, top in [(Q, 2, 60), (R, 3, 840)]:
    assert abs(ev(c, 0) - 1) < 1e-12 and abs(ev(c, 1)) < 1e-12
    d = c
    for _ in range(k):
        d = der(d)
        assert abs(ev(d, 0)) < 1e-12 and abs(ev(d, 1)) < 1e-9
    d1 = der(c)
    assert all(ev(d1, i / 1000) <= 1e-12 for i in range(1001))
    dk = c
    for _ in range(k + 1):
        dk = der(dk)
    assert abs(max(abs(ev(dk, i / 100000)) for i in range(100001)) - top) < 1e-6

U, ETA = 0.0, 1.0
SS = [-1.5 + 4 * i / 400 for i in range(401)]
for c in (Q, R):
    for s in SS:
        v = step(c, (s - U) / ETA)
        assert (1.0 if s <= U else 0.0) <= v <= (1.0 if s <= U + ETA else 0.0)

ALT = ("A step that is 1 up to the point u and 0 after it, and two smooth curves that stay at 1 up to u, fall to "
       "0 between u and u plus eta, and stay at 0 after it. A dashed step marks the half-line up to u plus eta. The "
       "smooth curves lie between the two steps.")


@figure("d9-gsip-step", size=(3.8, 2.0), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-1.5, 2.5, 0, 1.1, xlabel="s", ylabel="", xticks=[0, 1], yticks=[1], xticklabels=["u", r"u + \eta"],
           over=0.2, origin=(-1.5, 0), zero="")
    c.segment((1, 0), (1, 1), color="muted", width=style.CTRL, dash="dashed")
    c.segment((0, 1), (1, 1), color="muted", width=style.CTRL, dash="dashed")
    c.segment((-1.5, 1), (0, 1), color="ink", width=style.CURVE)
    c.segment((0, 0), (0, 1), color="ink", width=style.CTRL)
    c.segment((0, 0), (2.5, 0), color="ink", width=style.CURVE)
    c.curve([(s, step(Q, s)) for s in SS if 0 <= s <= 1], color="series1", width=style.CURVE)
    c.curve([(s, step(R, s)) for s in SS if 0 <= s <= 1], color="series2", width=style.CURVE, dash="dashed")
    c.segment((1.45, 0.8), (1.85, 0.8), color="series1", width=style.CURVE)
    c.label((1.85, 0.8), r"q", pos="right", color="series1", size="footnotesize")
    c.segment((1.45, 0.6), (1.85, 0.6), color="series2", width=style.CURVE, dash="dashed")
    c.label((1.85, 0.6), r"r", pos="right", color="series2", size="footnotesize")
