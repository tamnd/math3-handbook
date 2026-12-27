"""N15, Chapter 10, fig:stei-exhaustion. The correction of sections near larger and larger polyhedra."""

import numpy as np

from mhb.figlib import FULL, figure

K1, K2, R = 1.6, 3.6, 0.18


def old(x):
    return 1.55 + 0.45 * np.sin(1.5 * x) - 0.08 * x * x


def small(x):
    return 0.10 * np.cos(3.2 * x + 0.4)


def new(x):
    return old(x) + small(x)


X1 = np.linspace(-K1 - R, K1 + R, 120)
X2 = np.linspace(-K2 - R, K2 + R, 240)
assert np.max(abs(new(X1) - old(X1))) <= 0.1 + 1e-12

ALT = ("A horizontal line for X with two nested intervals, the shorter one for K_nu and the longer one for K_(nu+1). A "
       "solid curve goes over the longer interval, and a dashed curve close to it over the shorter one only. At the "
       "bottom, over the shorter interval, a curve with small waves stays near its own thin line. It is the difference "
       "e_nu.")


@figure("n15-stei-exhaustion", size=(0.95 * FULL, 2.6), alt=ALT)
def draw(a):
    a.view(-4.3, 5.9, -2.15, 2.75)
    a.path([(-4.2, 0), (4.4, 0)], width=0.6)
    a.label((4.4, 0), "X", pos="right", gap=3)
    a.path([(-K2, 0), (K2, 0)], color="ink", width=1.8)
    a.path([(-K1, 0), (K1, 0)], color="accent", width=3.4)
    for x, c in ((K1, "accent"), (K2, "ink")):
        for s in (-1, 1):
            a.path([(s * x, -0.14), (s * x, 0.14)], color=c, width=1.0)
    a.label((0, 0), r"K_\nu", pos="below", color="accent", gap=5)
    a.label(((K1 + K2) / 2, 0), r"K_{\nu + 1}", pos="below", gap=5)
    a.path(np.column_stack([X2, new(X2)]), color="ink", width=1.2)
    a.path(np.column_stack([X1, old(X1)]), color="accent", width=1.4, dash="dashed")
    a.label((X2[-1], new(X2[-1])), r"v_{\nu + 1}", pos="right", gap=4)
    a.label((-1.2, old(-1.2)), r"v_\nu - z_\nu", pos="below left", color="accent", gap=5)
    y = -1.55
    a.path([(-K1 - R, y), (K1 + R, y)], color="muted", width=0.6)
    a.path(np.column_stack([X1, y + small(X1)]), color="accent", width=1.2)
    a.label((K1 + R, y), r"e_\nu = v_{\nu + 1} - (v_\nu - z_\nu)", pos="right", gap=6)
