"""N6, Chapter 11, fig:cvar-opening. A grid of small squares and its image under the map phi(x, y) = (x^2 - y^2, 2xy).

The map is z -> z^2 with z = x + iy. It is one to one on Q = [0.5, 1.5] x [0, 1], since Re z > 0 there, and
|det D phi(x, y)| = 4 (x^2 + y^2). Left: Q with a 5 x 5 grid and the small square S = [1.1, 1.3] x [0.6, 0.8] shaded.
Right: the images of the grid lines, the image of S shaded, and the parallelogram phi(c) + D phi(c)(S - c) of the
derivative at the centre c = (1.2, 0.7) of S, dashed.

The program checks that the area of phi(Q), computed by counting the points of a fine grid with their square root
in Q, is the integral 17/3 of |det D phi| over Q. It checks that phi(S) has area about 0.310 and the parallelogram
7.72 * 0.04 = 0.309.
"""

import cmath

from mhb.figlib import FULL, figure


def phi(p):
    w = complex(*p) ** 2
    return (w.real, w.imag)


def inside(u, v, x0, x1, y0, y1):
    z = cmath.sqrt(complex(u, v))
    return x0 <= z.real <= x1 and y0 <= z.imag <= y1


def count_area(x0, x1, y0, y1, n):
    pts = [phi((x, y)) for x in (x0, x1) for y in (y0, y1)] + [phi((x0, (y0 + y1) / 2)), phi((x1, (y0 + y1) / 2))]
    u0, u1 = min(p[0] for p in pts) - 0.1, max(p[0] for p in pts) + 0.1
    v0, v1 = min(p[1] for p in pts) - 0.1, max(p[1] for p in pts) + 0.1
    hu, hv = (u1 - u0) / n, (v1 - v0) / n
    k = sum(inside(u0 + (i + 0.5) * hu, v0 + (j + 0.5) * hv, x0, x1, y0, y1) for i in range(n) for j in range(n))
    return k * hu * hv


assert abs(count_area(0.5, 1.5, 0, 1, 600) - 17 / 3) < 0.03
S = (1.1, 1.3, 0.6, 0.8)
exact_S = 4 * (0.2 * (1.3 ** 3 - 1.1 ** 3) / 3 + 0.2 * (0.8 ** 3 - 0.6 ** 3) / 3)
assert abs(exact_S - 0.3099) < 1e-3 and abs(count_area(*S, 500) - exact_S) < 3e-3
det = 4 * (1.2 ** 2 + 0.7 ** 2)
assert abs(det - 7.72) < 1e-9 and abs(det * 0.04 - 0.309) < 1e-3

ALT = ("Two panels. Left: a square divided into 25 small squares, one of them shaded. Right: its image under the "
       "map z to z squared, a curved region bounded by arcs of parabolas, divided into 25 curved quadrilaterals. "
       "The image of the shaded square is shaded, and a dashed parallelogram almost covers it.")


def edge(p, q, n=40):
    return [phi((p[0] + (q[0] - p[0]) * t / n, p[1] + (q[1] - p[1]) * t / n)) for t in range(n + 1)]


@figure("n6-cvar-opening", size=(FULL, 2.3), panels=2, share=False, ratios=(1.0, 1.7), alt=ALT)
def opening(a, b):
    a.axes(0, 1.7, 0, 1.15, xlabel="x", ylabel="y", xticks=[0.5, 1, 1.5], yticks=[0.5, 1], over=0.1)
    x0, x1, y0, y1 = S
    a.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=0.5)
    for i in range(6):
        t = i / 5
        a.segment((0.5 + t, 0), (0.5 + t, 1), color="ink", width=0.6)
        a.segment((0.5, t), (1.5, t), color="ink", width=0.6)
    a.caption = r"$Q$ and a small square"
    b.axes(-0.8, 2.3, 0, 3.1, xlabel="u", ylabel="v", xticks=[1, 2], yticks=[1, 2, 3], over=0.15)
    img = edge((x0, y0), (x1, y0)) + edge((x1, y0), (x1, y1)) + edge((x1, y1), (x0, y1)) + edge((x0, y1), (x0, y0))
    b.region(img, color="accent", k=0.5)
    for i in range(6):
        t = i / 5
        b.path(edge((0.5 + t, 0), (0.5 + t, 1)), color="ink", width=0.6)
        b.path(edge((0.5, t), (1.5, t)), color="ink", width=0.6)
    c, T = phi((1.2, 0.7)), ((2.4, -1.4), (1.4, 2.4))
    par = []
    for dx, dy in ((-0.1, -0.1), (0.1, -0.1), (0.1, 0.1), (-0.1, 0.1)):
        par.append((c[0] + T[0][0] * dx + T[0][1] * dy, c[1] + T[1][0] * dx + T[1][1] * dy))
    b.polygon(par, color="ink", width=0.8, dash="dashed")
    b.caption = r"$\varphi(Q)$"
