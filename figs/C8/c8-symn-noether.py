"""C8, Chapter 5, fig:symn-noether. The Noether integral of the screw maps.

L = (phi'^2 + z'^2)/2 - cos(phi - 2z) on the cylinder, start phi = 0, z = 0.2, phi' = 1, z' = 0.8. The program asserts
that phi' + z'/2 = 1.4 and that the energy is constant. (a) The motion on the unrolled cylinder, with the lines
phi - 2z = const, the orbits of the maps. (b) phi' and z'/2 against the time.
"""

import math

import numpy as np
from symnkit import points, rk4

from mhb.figlib import figure, style


def f(y):
    s = math.sin(y[0] - 2 * y[1])
    return np.array([y[2], y[3], s, -2 * s])


T1 = 6.0
S = rk4(f, (0.0, 0.2, 1.0, 0.8), T1, 1200)
TS = np.linspace(0, T1, 1201)
assert np.max(np.abs(S[:, 2] + S[:, 3] / 2 - 1.4)) < 1e-12
EN = (S[:, 2] ** 2 + S[:, 3] ** 2) / 2 + np.cos(S[:, 0] - 2 * S[:, 1])
assert np.max(np.abs(EN - EN[0])) < 1e-9
print("symn-noether: phi", S[:, 0].min(), S[:, 0].max(), "z", S[:, 1].min(), S[:, 1].max(),
      "phi'", S[:, 2].min(), S[:, 2].max(), "z'/2", S[:, 3].min() / 2, S[:, 3].max() / 2)
PM, ZM = float(S[:, 0].max()) + 0.6, float(S[:, 1].max()) + 0.4

ALT = ("Two panels. The first has the angle to the right and the height upward, with gray parallel lines of slope one "
       "half. A curve starts near the origin and rises to the right, and it waves across the lines. The second shows "
       "two waves against the time that are mirror images of each other, and a level line for their sum at 1.4.")


@figure("c8-symn-noether", size=(5.3, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def noether(a, b):
    a.axes(0, PM, 0, ZM, xlabel=r"\varphi", ylabel="z", xticks=(math.pi, 2 * math.pi), xticklabels=(r"\pi", r"2\pi"),
           yticks=(1, 2, 3), zero="")
    for c0 in np.arange(-10, 12, 1.0):
        lo, hi = max(0.0, -2 * c0), min(PM, 2 * (ZM - c0))
        if hi > lo + 0.3:
            a.segment((lo, lo / 2 + c0), (hi, hi / 2 + c0), color="muted", width=style.CTRL)
    a.curve(points(S[:, :2]), color="series1")
    a.point((0, 0.2), color="ink", r=2.0)
    b.axes(0, T1 + 0.3, 0, 1.75, xlabel="t", ylabel="", xticks=(2, 4, 6), yticks=(0.5, 1.0, 1.4), zero="0")
    b.segment((0, 1.4), (T1, 1.4), color="ink", width=style.CONSTR, dash="dashed")
    b.curve(points(np.column_stack([TS, S[:, 2]])), color="series1")
    b.curve(points(np.column_stack([TS, S[:, 3] / 2])), color="series2")
    j = 1200
    b.label((T1, float(S[j, 2])), r"\varphi'", pos="right", color="series1", gap=2)
    b.label((T1, float(S[j, 3]) / 2), r"\tfrac12z'", pos="right", color="series2", gap=2)
