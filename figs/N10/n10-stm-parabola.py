"""N10, Chapter 3, fig:stm-parabola. Orbits of f(x, y) = (x/2, 2y - (7/4) x^2).

The program checks the doubling w(f(x, y)) = 2 w(x, y) for w = y - x^2 (eq:stm-parabola-doubling) and the inverse
f^{-1}(x, y) = (2x, y/2 + (7/2) x^2) on a grid, that the orbits started on the parabola tend to 0 along it, and that
the gap y - x^2 along the other orbits doubles at each step. It draws the parabola y = x^2 (accent), two orbits on
it, and four orbits started at the gaps +-0.15 and +-0.3 from it, which leave the window up or down near the y-axis.
"""

from mhb.figlib import figure, style


def f(p):
    x, y = p
    return (x / 2, 2 * y - 1.75 * x * x)


def finv(p):
    x, y = p
    return (2 * x, y / 2 + 3.5 * x * x)


def w(p):
    return p[1] - p[0] ** 2


for i in range(-20, 21):
    for j in range(-20, 21):
        p = (i / 5, j / 5)
        assert abs(w(f(p)) - 2 * w(p)) < 1e-12
        q = finv(f(p))
        assert abs(q[0] - p[0]) < 1e-12 and abs(q[1] - p[1]) < 1e-12

X0, X1, Y0, Y1 = -2.3, 2.3, -2.6, 4.6


def inside(p):
    return X0 <= p[0] <= X1 and Y0 <= p[1] <= Y1


def orbit(p, n):
    out = [p]
    for _ in range(n):
        p = f(p)
        if not inside(p):
            break
        out.append(p)
    return out


ON = [orbit((2.0, 4.0), 8), orbit((-2.0, 4.0), 8)]
for o in ON:
    assert all(abs(w(p)) < 1e-12 for p in o)
    assert abs(o[-1][0]) < 0.01 and abs(o[-1][1]) < 1e-4

OFF = [orbit((2.0, 4.15), 12), orbit((2.0, 3.85), 12), orbit((-1.6, 2.86), 12), orbit((-1.6, 2.26), 12)]
for o in OFF:
    g = [w(p) for p in o]
    assert all(abs(g[k + 1] - 2 * g[k]) < 1e-9 for k in range(len(g) - 1))
    assert 3 <= len(o) <= 7

ALT = ("A parabola opening upwards through the origin, drawn in the accent colour, with the y-axis. Dots on the "
       "parabola step down along it into the origin. Dots started a little above or below the parabola first move "
       "towards the origin, then turn away and run up or down close to the y-axis, as far as about 2.4 and -2.4; "
       "dashed lines join the dots of each orbit.")


@figure("n10-stm-parabola", size=(3.3, 2.7), aspect="auto", alt=ALT)
def parabola(c):
    c.axes(X0, X1, Y0, Y1, xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2, 3, 4], over=0.1,
           bare=("y-2",))
    c.function(lambda x: x * x, -2.1, 2.1, color="accent", width=style.CURVE)
    for o in OFF:
        c.path(o, color="muted", width=style.VECTOR, dash="dashed")
        for p in o:
            c.point(p, r=1.2, color="muted")
    for o in ON:
        for p in o:
            c.point(p, r=1.3, color="accent")
    c.point((0, 0), r=1.6)
