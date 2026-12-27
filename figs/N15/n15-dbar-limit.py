"""N15, Chapter 5, fig:dbar-limit. Three solutions that are bounded on larger and larger sets.

The curves are a picture, not solutions of an equation. The program checks that u_m stays between -1 and 1 on
Omega_m and leaves this range outside Omega_m.
"""

import numpy as np

from mhb.figlib import WIDE, figure

ENDS = (0.4, 0.62, 0.8)
SIGN = (1, -1, 1)
SIZE = (14, 60, 260)
TOP = 2.6


def u(m, x):
    base = 0.55 * np.sin(3 * x + 0.4) + (0.3, -0.2, 0.08)[m] * np.cos(2 * x)
    out = np.maximum(np.abs(x) - ENDS[m], 0)
    return base + SIGN[m] * SIZE[m] * out ** 2


X = np.linspace(-1, 1, 4001)
for m in range(3):
    inside = np.abs(X) <= ENDS[m]
    assert np.all(np.abs(u(m, X[inside])) < 1) and np.abs(u(m, X[~inside])).max() > TOP

ALT = ("An interval Omega with three smaller intervals Omega_1, Omega_2 and Omega_3 inside it, drawn below a chart. "
       "Three curves stay close together in the middle. The curve u_1 goes up steeply outside Omega_1, the dashed "
       "curve u_2 goes down outside Omega_2, and the curve u_3 goes up outside Omega_3.")


@figure("n15-dbar-limit", size=(WIDE * 0.75, 2.6), aspect="auto", alt=ALT)
def limit(c):
    c.view(-1.12, 1.3, -5.7, 3.0)
    c.path([(-1, 0), (1, 0)], color="ink", width=0.8)
    for x in (-1, 1):
        c.path([(x, -5.3), (x, TOP)], color="muted", width=0.7, dash="dashed")
    looks = (("ink", "solid"), ("ink", "dashed"), ("accent", "solid"))
    for m, (color, dash) in enumerate(looks):
        v = u(m, X)
        keep = X[np.abs(v) <= TOP]
        x = np.linspace(keep.min(), keep.max(), 160)
        c.path(np.column_stack([x, u(m, x)]), color=color, width=1.2, dash=dash)
        at = x[int(np.argmax((x > ENDS[0]) & (u(m, x) > 1.7)))] if m == 0 else x[-1]
        c.label((at, u(m, at)), f"u_{m + 1}", pos=("left", "below", "above")[m], color=color, size="footnotesize",
                gap=4)
        y = -3.7 - 0.55 * m
        c.path([(-ENDS[m], y), (ENDS[m], y)], color=color, width=1.4, dash=dash)
        c.label((ENDS[m], y), rf"\Omega_{m + 1}", pos="right", size="footnotesize", gap=3)
    c.path([(-1, -5.35), (1, -5.35)], color="ink", width=1.4)
    c.label((1, -5.35), r"\Omega", pos="right", size="footnotesize", gap=3)
