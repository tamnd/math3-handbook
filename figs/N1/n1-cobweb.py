"""N1, Chapter 13, fig:num-cobweb. Cobweb diagrams of two fixed point iterations.

(a) g(x) = 1/(1 + x^2) from x_0 = 0. The iterates 0, 1, 0.5, 0.8, 0.6098, ... jump from side to side of the fixed
point p = 0.6823 (the real root of x^3 + x - 1), because g'(p) = -2p^3 = -0.635 is negative; the path spirals in.
(b) g(x) = (x^2 + 2)/3 with the fixed points 1 and 2. From x_0 = 1.7 the iterates move down a staircase to 1, where
g'(1) = 2/3; from x_0 = 2.1 they move away from 2, where g'(2) = 4/3. The program computes the iterates, checks the
fixed points and the signs and sizes of g' there.
"""

from mhb.figlib import FULL, figure, style


def g1(x):
    return 1 / (1 + x * x)


def g2(x):
    return (x * x + 2) / 3


P = 0.6823278038280193
assert abs(P ** 3 + P - 1) < 1e-15 and abs(g1(P) - P) < 1e-15
assert abs(-2 * P / (1 + P * P) ** 2 + 2 * P ** 3) < 1e-15
assert g2(1) == 1 and g2(2) == 2


def orbit(g, x, n):
    out = [x]
    for _ in range(n):
        x = g(x)
        out.append(x)
    return out


A = orbit(g1, 0.0, 8)
assert A[:4] == [0.0, 1.0, 0.5, 0.8] and abs(A[4] - 0.6097560975609756) < 1e-15
B = orbit(g2, 1.7, 12)
assert all(y < x for x, y in zip(B, B[1:])) and B[-1] > 1
C = orbit(g2, 2.1, 2)
assert all(y > x for x, y in zip(C, C[1:]))


def cobweb(c, xs, color="accent", y0=0.0):
    pts = [(xs[0], y0)]
    for x, y in zip(xs, xs[1:]):
        pts += [(x, y), (y, y)]
    c.polyline(pts, color=color, width=style.VECTOR)


ALT = ("Two cobweb diagrams. On the left, a decreasing curve meets the diagonal at about 0.68, and a path of "
       "vertical and horizontal steps winds around the meeting point and closes in on it. On the right, an upward "
       "parabola meets the diagonal at 1 and 2; a staircase from 1.7 goes down to 1, and a short staircase from "
       "2.1 climbs away from 2.")


@figure("n1-cobweb", size=(FULL, 2.6), panels=2, share=False, aspect="equal", alt=ALT)
def cobwebs(a, b):
    a.axes(0, 1.1, 0, 1.1, xlabel="x", ylabel="y", xticks=[0.5, 1], yticks=[0.5, 1])
    a.segment((0, 0), (1.1, 1.1), color="muted", width=style.CONSTR)
    a.function(g1, 0, 1.1, color="ink", width=style.CURVE)
    cobweb(a, A)
    a.point((0, 0), color="accent", r=1.4)
    a.point((P, P), r=1.7)
    a.helper((P, P), (P, 0))
    a.label((P, 0), "p", pos="below", size="footnotesize", gap=2.6)
    a.label((1.1, g1(1.1)), "g", pos="above", size="footnotesize")
    a.caption = "$g(x) = 1/(1 + x^2)$"
    b.axes(0.6, 2.3, 0.6, 2.3, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[1, 2], origin=(0.6, 0.6), zero="")
    b.segment((0.6, 0.6), (2.3, 2.3), color="muted", width=style.CONSTR)
    b.function(g2, 0.6, 2.25, color="ink", width=style.CURVE)
    cobweb(b, B, y0=0.6)
    cobweb(b, C, color="ink", y0=0.6)
    b.point((1, 1), r=1.7)
    b.point((2, 2), hollow=True, r=1.9)
    b.label((1.4, g2(1.4)), "g", pos="below right", size="footnotesize")
    b.caption = "$g(x) = (x^2 + 2)/3$"
