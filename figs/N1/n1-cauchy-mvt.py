"""N1, Chapter 8, fig:mvt-cauchy-mvt. Cauchy's mean value theorem for a curve in the plane.

The curve t -> (g(t), f(t)) = (3t - t^2, t) for t in [0, 2.5], from (0, 0) to (1.25, 2.5), and its chord with the
direction (1.25, 2.5). The velocity (3 - 2t, 1) is parallel to the chord only at t = 5/4, at the point (35/16, 5/4).
The curve is not the graph of a function of g, since g turns back at t = 3/2. The program checks these values.
"""

from mhb.figlib import figure, style


def g(t):
    return 3 * t - t * t


def f(t):
    return t


T = 2.5
A, B = g(T), f(T)
assert (A, B) == (1.25, 2.5)
S = 1.25
assert (3 - 2 * S) * B - 1 * A == 0
assert all(abs((3 - 2 * (T * k / 100)) * B - A) > 1e-9 for k in range(101) if k != 50)
assert (g(S), f(S)) == (35 / 16, 1.25)


@figure("n1-cauchy-mvt", size=(3.4, 3.0), aspect="equal", alt="A curve that starts at the origin, bends to the right like an arc, and turns back to end at the point (1.25, 2.5). A straight chord joins its two end points. A short line parallel to the chord touches the arc at its right side.")
def cauchy_mvt(c):
    c.axes(-0.2, 2.7, -0.2, 2.8, xlabel="g", ylabel="f", xticks=[1, 2], yticks=[1, 2], over=0.25)
    pts = [(g(T * k / 300), f(T * k / 300)) for k in range(301)]
    c.curve(pts, color="ink", width=style.CURVE)
    c.segment((0, 0), (A, B), color="muted", width=style.VECTOR)
    d = 0.42
    p = (g(S), f(S))
    c.segment((p[0] - d / 2, p[1] - d), (p[0] + d / 2, p[1] + d), color="accent", width=style.VECTOR)
    c.point(p, "t = 1.25", pos="right", size="footnotesize")
    c.point((0, 0), r=1.4)
    c.point((A, B), "(1.25, 2.5)", pos="left", size="footnotesize")
