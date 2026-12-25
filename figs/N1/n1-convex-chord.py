"""N1, Chapter 8, fig:mvt-convex-chord. A convex graph lies below its chords.

The graph of f(x) = x^2/4 - x/2 + 1 and its chord from x = 0 to y = 3. For t = 1/3 the point z = tx + (1 - t)y = 2 has
f(z) = 1 on the graph and t f(x) + (1 - t) f(y) = 3/2 on the chord. The program checks these values and that the
graph lies below the chord on [0, 3].
"""

from mhb.figlib import WIDE, figure, style


def f(x):
    return x * x / 4 - x / 2 + 1


X, Y, T = 0.0, 3.0, 1 / 3
Z = T * X + (1 - T) * Y


def chord(u):
    return f(X) + (f(Y) - f(X)) * (u - X) / (Y - X)


assert abs(Z - 2) < 1e-12 and f(2) == 1
assert abs(T * f(X) + (1 - T) * f(Y) - 1.5) < 1e-12 and abs(chord(Z) - 1.5) < 1e-12
assert all(f(3 * k / 100) <= chord(3 * k / 100) + 1e-12 for k in range(101))


@figure("n1-convex-chord", size=(WIDE, 2.3), alt="A curve that bends upward, like a bowl, with a straight chord between its points above two places x and y on the axis. Above a place z between them, twice as far from x as from y, a dashed vertical line shows the curve at height 1, below the chord at height 1.5.")
def convex_chord(c):
    c.axes(-1.4, 4.1, 0, 2.6, xlabel="", ylabel="", xticks=[0, 2, 3], xticklabels=["x", "z", "y"], yticks=[1, 1.5], yticklabels=["1", r"\tfrac32"], zero="", origin=(-1.4, 0))
    c.function(f, -1.3, 4.0, color="ink", width=style.CURVE)
    c.segment((X, f(X)), (Y, f(Y)), color="accent", width=style.VECTOR)
    c.segment((Z, 0), (Z, 1.5), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((Y, 0), (Y, f(Y)), color="muted", width=style.CONSTR, dash="dashed")
    c.point((X, f(X)), r=1.4)
    c.point((Y, f(Y)), r=1.4)
    c.point((Z, 1), "f(z)", pos="below right", size="footnotesize")
    c.point((Z, 1.5), r=1.4, color="accent")
