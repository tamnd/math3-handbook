"""N15, Chapter 12, fig:otex-functions. The functions h and g, and their change behind T = 3.

The program computes the changed function with the formulas of the proof of lem:otex-tail and checks the identity of
lem:otex-ode, the values of ex:otex-values and the four properties of the lemma that the picture shows.
"""

import numpy as np

from mhb.figlib import figure

T, ETA = 3.0, 0.4


def s(t):
    return t + np.exp(-t) - 1


def ds(t):
    return 1 - np.exp(-t)


def h(t):
    return -np.log(s(t))


def g(t):
    return h(t) + np.log(ds(t))


def d2h(t):
    return (ds(t) ** 2 - s(t) * np.exp(-t)) / s(t) ** 2


t = np.linspace(0.5, 8, 400)
dg = np.gradient(g(t), t, edge_order=2)
assert np.allclose(((1 - dg ** 2 / d2h(t)) * np.exp(2 * g(t) - h(t) + t))[2:200], 1, atol=5e-2)
assert np.isclose(h(1), 1) and np.isclose(g(1), 0.5413, atol=1e-4) and np.isclose(g(4), -1.1232, atol=1e-4)


def bump(x):
    y = np.zeros_like(x)
    m = (x > 0) & (x < 1)
    y[m] = np.exp(-1 / (x[m] * (1 - x[m])))
    return y


u = np.linspace(T, T + ETA, 4001)
du = u[1] - u[0]


def cumulative(y):
    return np.concatenate([[0], np.cumsum((y[1:] + y[:-1]) / 2) * du])


b = bump((u - T) / ETA)
b /= cumulative(b)[-1]
k = 1 - cumulative(b)
first = -ds(T) / s(T)
mu = -first - cumulative(d2h(u) * k)[-1]
slope = first + cumulative(d2h(u) * k + mu * b)
hT = h(T) + cumulative(slope)
assert mu > 0 and abs(slope[-1]) < 1e-9 and np.all(np.diff(slope) >= 0) and np.all(slope <= 1e-9)
END = hT[-1]
assert END < g(T) < h(T) and np.all(hT <= u + 2 * g(T))

ALT = ("Two charts. Left: two falling curves for t from 0.5 to 8, h above g, which come together to the right. Right: a "
       "closer view for t from 2 to 5. From t = 3 on a horizontal line continues g, and it leaves the curve with a corner. "
       "The curve h bends after t = 3 within a short interval and becomes a horizontal line a little lower. The old curves "
       "continue downward as dashed lines.")


@figure("n15-otex-functions", size=(5.05, 2.4), panels=2, aspect="auto", share=False, alt=ALT)
def draw(a, c):
    a.view(-0.9, 9.8, -3.1, 3.0)
    a.axes(0, 8.2, -2.4, 2.3, xlabel="", ylabel="", xticks=(2, 4, 6, 8), yticks=(-2, -1, 0, 1, 2), over=0.45,
           origin=(0, -2.4), zero="")
    a.label((8.65, -2.4), "t", pos="right", gap=2)
    a.path(np.column_stack([t, h(t)]), color="accent", width=1.3)
    a.path(np.column_stack([t, g(t)]), color="ink", width=1.0)
    a.label((0.85, h(0.85)), "h", pos="above right", color="accent", gap=3)
    a.label((0.78, g(0.78)), "g", pos="below left", gap=2)
    c.view(1.55, 5.75, -1.62, 0.12)
    c.axes(1.9, 5, -1.45, 0, xlabel="", ylabel="", xticks=(2, 3, 4, 5), yticks=(-0.5, -1), zero="", over=0.2,
           origin=(1.9, -1.45))
    c.label((5.2, -1.45), "t", pos="right", gap=2)
    x = np.linspace(2, T, 60)
    y = np.linspace(T, 5, 80)
    c.path(np.column_stack([y, h(y)]), color="accent", width=0.7, dash="dashed")
    c.path(np.column_stack([y, g(y)]), color="ink", width=0.7, dash="dashed")
    c.path(np.column_stack([np.concatenate([x, u[::100], [5]]), np.concatenate([h(x), hT[::100], [END]])]),
           color="accent", width=1.3)
    c.path(np.column_stack([np.concatenate([x, [5]]), np.concatenate([g(x), [g(T)]])]), color="ink", width=1.0)
    c.path([(T, -1.45), (T, h(T))], color="muted", width=0.4, dash="dotted")
    c.label((4.4, g(T)), "g_T", pos="above", gap=3)
    c.label((5, END), "h_T", pos="below right", color="accent", gap=2)
    a.caption, c.caption = "$h$ and $g$", "the change behind $T = 3$"
