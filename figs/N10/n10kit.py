"""Shared drawing for the figures of N10 (no figure here): orbits and cobweb diagrams of maps of an interval, the
square window of a graph with its diagonal, and the logistic and tent maps.

The orbits follow alg:orb-orbit and the cobwebs alg:orb-cobweb of the Go package examples/N10/iterate, in floating
point. The figures check the numbers they show against exact values where there are any.
"""

from mhb.figlib import style


def logistic(mu):
    """The logistic map x -> mu x (1 - x)."""
    return lambda x: mu * x * (1 - x)


def tent(x):
    """The tent map x -> 1 - |2x - 1| of [0, 1]."""
    return 2 * x if x <= 0.5 else 2 * (1 - x)


def orbit(f, x, n):
    """x, f(x), ..., f^n(x)."""
    out = [x]
    for _ in range(n):
        x = f(x)
        out.append(x)
    return out


def iterate(f, n):
    """The map f^n."""
    def g(x):
        for _ in range(n):
            x = f(x)
        return x
    return g


def cobweb_points(f, x0, n, y0=0.0):
    """The corners of the cobweb of n steps from x0: (x0, y0), then (x_k, x_{k+1}) and (x_{k+1}, x_{k+1})."""
    pts = [(x0, y0)]
    x = x0
    for _ in range(n):
        y = f(x)
        pts += [(x, y), (y, y)]
        x = y
    return pts


def graph_square(c, a, b, ticks=None, xlabel="x", ylabel="", diagonal=True):
    """The window [a, b]^2 with axes, ticks and the dashed diagonal y = x."""
    pad = 0.06 * (b - a)
    c.view(a - pad, b + 2 * pad, a - pad, b + 2 * pad)
    t = [b] if ticks is None else ticks
    c.axes(a, b, a, b, xlabel=xlabel, ylabel=ylabel, xticks=t, yticks=t, origin=(a, a),
           zero="0" if a == 0 else "", over=0.04 * (b - a))
    if diagonal:
        c.path([(a, a), (b, b)], color="muted", width=style.CTRL, dash="dashed")


def draw_graph(c, f, a, b, n=400, color="ink", width=style.CURVE, ylo=None, yhi=None):
    """The graph of f on [a, b], cut where it leaves [ylo, yhi]."""
    ylo = a if ylo is None else ylo
    yhi = b if yhi is None else yhi
    pts = []
    for k in range(n + 1):
        x = a + (b - a) * k / n
        y = f(x)
        if ylo - 1e-9 <= y <= yhi + 1e-9:
            pts.append((x, y))
        else:
            if len(pts) > 1:
                c.path(pts, color=color, width=width)
            pts = []
    if len(pts) > 1:
        c.path(pts, color=color, width=width)
