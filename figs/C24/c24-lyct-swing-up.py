"""C24, Chapter 5, fig:lyct-swing-up. The swing-up of Section 5.6 in the plane of theta and theta'.

The rod obeys theta'' = sin(theta) - u cos(theta), with theta = 0 at the top. The law is u = k E theta' cos(theta)
with k = 0.12 and E = theta'^2 / 2 + cos(theta) - 1, from rest at theta = 3. When the state (with the angle taken
in (-pi, pi]) enters the ellipse x^T P x <= 0.005 with P = [[3/2, 1/2], [1/2, 1/2]], the law switches to
u = 2 theta + 2 theta'. The program checks that the energy increases at each step of the swing-up, that |u| stays
below 0.1848 there and below 0.2 after the switch, that the switch happens near t = 138, and that the rod then
comes to rest at the top. The dashed curve is E = 0, that is theta' = 2 sin(theta / 2) and its mirror image.
"""

import math

import numpy as np

from mhb.figlib import figure

K, CSW, H = 0.12, 0.005, 0.001
P = np.array([[1.5, 0.5], [0.5, 0.5]])


def wrap(th):
    return (th + math.pi) % (2 * math.pi) - math.pi


def energy(th, om):
    return 0.5 * om * om + math.cos(th) - 1


def law_swing(th, om):
    return K * energy(th, om) * om * math.cos(th)


def law_lin(th, om):
    return 2 * wrap(th) + 2 * om


def rk4(law, y):
    def fld(v):
        th, om = v
        return np.array([om, math.sin(th) - law(th, om) * math.cos(th)])

    k1 = fld(y)
    k2 = fld(y + H / 2 * k1)
    k3 = fld(y + H / 2 * k2)
    k4 = fld(y + H * k3)
    return y + H / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


y = np.array([3.0, 0.0])
t = 0.0
path = [tuple(y)]
umax = 0.0
last = energy(*y)
while True:
    q = np.array([wrap(y[0]), y[1]])
    if q @ P @ q <= CSW:
        break
    umax = max(umax, abs(law_swing(*y)))
    y = rk4(law_swing, y)
    t += H
    e = energy(*y)
    assert e >= last - 1e-12 and e < 0
    last = e
    path.append(tuple(y))
TSW = t
assert 137 < TSW < 139, TSW
assert umax < 0.1848
assert abs(y[0] - (2 * math.pi - 0.069)) < 0.005 and abs(y[1] - 0.048) < 0.005
umax2 = 0.0
for _ in range(int(20 / H)):
    umax2 = max(umax2, abs(law_lin(*y)))
    y = rk4(law_lin, y)
    path.append(tuple(y))
assert umax2 <= 0.2 + 1e-9
assert abs(wrap(y[0])) < 1e-3 and abs(y[1]) < 1e-3
assert all(0 < p < 2 * math.pi + 0.01 for p, _ in path)

PTS = path[::40]
TH = np.linspace(0, 2 * math.pi, 241)
UP = [(a, 2 * math.sin(a / 2)) for a in TH]
LO = [(a, -2 * math.sin(a / 2)) for a in TH]

ALT = ("Axes with the angle theta from 0 to 2 pi across and the rate theta' from -2.2 to 2.2 up. A dashed curve "
       "made of two arches through (0, 0) and (2 pi, 0), with heights 2 and -2 at theta = pi, is the set E = 0. "
       "A solid curve starts at the dot near (3, 0), winds out in many loops around (pi, 0), and ends at "
       "(2 pi, 0), the rest at the top.")


@figure("c24-lyct-swing-up", size=(4.25, 2.6), aspect="auto", alt=ALT)
def swing(a):
    a.view(-0.5, 7.1, -2.6, 2.75)
    a.axes(0, 6.75, -2.3, 2.45, xlabel=r"\theta", ylabel=r"\theta'", xticks=[2 * math.pi],
           xticklabels=[r"2\pi"], yticks=[-2, 2], over=0.25)
    a.curve(PTS, color="accent", width=0.4)
    a.curve(UP, color="muted", width=0.9, dash="dashed")
    a.curve(LO, color="muted", width=0.9, dash="dashed")
    a.point((3.0, 0.0), color="ink")
    a.point((2 * math.pi, 0.0), color="ink")
    a.label((5.0, 2 * math.sin(2.5)), "E = 0", pos="above right", gap=3)
