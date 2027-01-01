"""C24, Chapter 5, fig:lyct-filter. The safety filter of Section 5.8 on a car that follows another car.

The gap is d, the own speed is v, and the car ahead drives at v0 = 20. So d' = v0 - v and v' = u. The safe set
is h = d - 1.8 v >= 0. The wanted law is the cruise law w = 0.5 (30 - v), and the filtered law is
k = min(w, (v0 - v + h) / 1.8), that is lambda = 1. The start is d = 100, v = 30. The program integrates the
closed loop with RK4 and checks the closed form of the text: k = w = 0 up to t = 3.6, and after that, with
s = t - 3.6, h = 10 exp(-s), v = 20 + 22.5 exp(-s / 1.8) - 12.5 exp(-s), and k = 12.5 (exp(-s) - exp(-s / 1.8)).
It also checks that h >= 0, that the smallest k is about -2.665 at s = 2.25 ln 1.8, and that the end state is
near d = 36, v = 20.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

V0, VD, CW, LAM, TAU, H, TEND = 20.0, 30.0, 0.5, 1.0, 1.8, 0.001, 15.0


def want(v):
    return CW * (VD - v)


def law(d, v):
    return min(want(v), (V0 - v + LAM * (d - TAU * v)) / TAU)


def fld(y):
    return np.array([V0 - y[1], law(*y)])


def rk4(y):
    k1 = fld(y)
    k2 = fld(y + H / 2 * k1)
    k3 = fld(y + H / 2 * k2)
    k4 = fld(y + H * k3)
    return y + H / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def exact(t):
    if t <= 3.6:
        return 100 - 10 * t, 30.0, 0.0
    s = t - 3.6
    v = 20 + 22.5 * math.exp(-s / 1.8) - 12.5 * math.exp(-s)
    d = 10 * math.exp(-s) + TAU * v
    return d, v, 12.5 * (math.exp(-s) - math.exp(-s / 1.8))


y = np.array([100.0, 30.0])
GAP, SAFE, WANT, LAW = [], [], [], []
n = int(round(TEND / H))
for i in range(n + 1):
    t = i * H
    d, v = y
    kk = law(d, v)
    de, ve, ke = exact(t)
    assert abs(d - de) < 1e-3 and abs(v - ve) < 1e-3 and abs(kk - ke) < 1e-3, (t, d, de, v, ve, kk, ke)
    assert d - TAU * v > -1e-9
    if i % 50 == 0:
        GAP.append((t, d))
        SAFE.append((t, TAU * v))
        WANT.append((t, want(v)))
        LAW.append((t, kk))
    if i < n:
        y = rk4(y)
SMIN = 2.25 * math.log(1.8)
KMIN = 12.5 * (math.exp(-SMIN) - math.exp(-SMIN / 1.8))
assert abs(KMIN + 2.665) < 0.001, KMIN
assert min(p[1] for p in LAW) >= KMIN - 1e-6
assert abs(y[0] - 36) < 0.1 and abs(y[1] - 20) < 0.05, y

ALT = ("Two panels against the time t from 0 to 15. Left: the gap d falls on a line from 100 to 64 at t = 3.6 and "
       "then bends down toward 36; the dashed safe gap 1.8 v stays at 54 up to t = 3.6 and then falls toward 36, "
       "always below the gap. Right: the dashed wanted control w rises from 0 toward 5; the solid applied control "
       "k is 0 up to t = 3.6, dips to about -2.7 near t = 4.9, and returns toward 0.")


@figure("c24-lyct-filter", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def filt(left, right):
    left.view(-1.8, 17.4, -10, 112)
    left.axes(0, 16.8, 0, 106, xlabel="t", ylabel="", xticks=[5, 10, 15], yticks=[36, 54, 100], over=0.3)
    left.curve(SAFE, color="muted", width=0.8, dash="dashed")
    left.curve(GAP, color="accent")
    left.label((1.6, 84), "d", pos="above right", gap=3, color="accent")
    left.label((1.6, 54), "1.8 v", pos="below right", gap=3)
    right.view(-1.8, 17.4, -3.6, 6.2)
    right.axes(0, 16.8, -3.2, 5.8, xlabel="t", ylabel="", xticks=[5, 10, 15], yticks=[-2, 2, 4], over=0.3,
               bare="x10")
    right.curve(WANT, color="muted", width=0.8, dash="dashed")
    right.curve(LAW, color="accent")
    right.label((12, want(exact(12)[1])), "w", pos="above", gap=3)
    right.label((4.92, KMIN), "k", pos="below right", gap=3, color="accent")
