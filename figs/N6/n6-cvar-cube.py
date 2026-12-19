"""N6, Chapter 11, fig:cvar-cube. A small square, its image, and the parallelogram of the derivative.

The map is phi(x, y) = (x^2 - y^2, 2xy), that is z -> z^2. The square Q = [0.8, 1.2] x [0.3, 0.7] has the centre
x0 = (1, 0.5), and T = D phi(x0) = [[2, -1], [1, 2]] with det T = 5. Left: Q. Right: phi(Q) shaded, the
parallelogram P = phi(x0) + T(Q - x0) in ink, and the copies of P scaled by 0.8 and 1.2 about phi(x0), dashed.

In complex form T^{-1}(phi(x0 + h) - phi(x0)) = h + h^2 / (2 z0) with z0 = 1 + 0.5i, and
|h^2 / (2 z0)| <= 0.08 / (2 sqrt(1.25)) < 0.036 < 0.2 * 0.2. The program checks on the boundary of Q that this point
lies between the squares of half sides 0.16 and 0.24, so phi(Q) lies between the two copies of P. It checks
m(phi(Q)) = 0.817, the integral of 4 (x^2 + y^2) over Q, against m(P) = 5 * 0.16 = 0.8.
"""

from mhb.figlib import FULL, figure

z0, r = complex(1, 0.5), 0.2


def phi(p):
    w = complex(*p) ** 2
    return (w.real, w.imag)


def boundary(n=40):
    pts = []
    for (ax, ay), (bx, by) in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
        pts += [(r * (ax + (bx - ax) * t / n), r * (ay + (by - ay) * t / n)) for t in range(n)]
    return pts


for hx, hy in boundary(200):
    h = complex(hx, hy)
    q = h + h * h / (2 * z0)
    assert 0.16 < max(abs(q.real), abs(q.imag)) < 0.24
area = 4 * (0.4 * (1.2 ** 3 - 0.8 ** 3) / 3 + 0.4 * (0.7 ** 3 - 0.3 ** 3) / 3)
assert abs(area - 0.817) < 1e-3 and 0.64 * 0.8 < area < 1.44 * 0.8

ALT = ("Two panels. Left: a small square. Right: its image under z to z squared, a slightly curved quadrilateral, "
       "with the parallelogram of the derivative drawn over it. Two dashed copies of the parallelogram, one smaller "
       "and one larger, lie inside and outside the image.")

c0 = phi((1, 0.5))
T = ((2, -1), (1, 2))


def par(s):
    out = []
    for dx, dy in ((-r, -r), (r, -r), (r, r), (-r, r)):
        out.append((c0[0] + s * (T[0][0] * dx + T[0][1] * dy), c0[1] + s * (T[1][0] * dx + T[1][1] * dy)))
    return out


@figure("n6-cvar-cube", size=(FULL, 2.1), panels=2, share=False, ratios=(1.0, 1.5), alt=ALT)
def cube(a, b):
    a.axes(0.6, 1.35, 0.15, 0.85, xlabel="x", ylabel="y", xticks=[0.8, 1, 1.2], yticks=[0.3, 0.5, 0.7],
           origin=(0.6, 0.15), zero="", over=0.05)
    a.region([(0.8, 0.3), (1.2, 0.3), (1.2, 0.7), (0.8, 0.7)], color="accent", k=0.5, edge="accent")
    a.point((1, 0.5), label="x_0", pos="above")
    a.caption = r"$Q$"
    img = [phi((1 + hx, 0.5 + hy)) for hx, hy in boundary()]
    b.region(img, color="accent", k=0.5, edge="accent")
    b.polygon(par(1.0), color="ink", width=0.8)
    b.polygon(par(0.8), color="muted", width=0.7, dash="dashed")
    b.polygon(par(1.2), color="muted", width=0.7, dash="dashed")
    b.point(c0, label=r"\varphi(x_0)", pos="right")
    b.caption = r"$\varphi(Q)$ between $0.8$ and $1.2$ times $P$"
