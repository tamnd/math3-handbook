"""N11, Chapter 3, fig:ewk-fem. A mesh of the unit square, a basis function, and the error of the finite element method.

For -Laplace u = 1 on the uniform mesh with m steps the matrix is the five-point matrix (4, -1, -1, -1, -1), and the
right side is h^2. The program solves the system by conjugate gradients for m = 4, ..., 64. The squared error in the
energy norm is 0.0351443 minus the squared norm of the gradient of the approximation. The values agree with the
table of ex:ewk-square.
"""

import math

from mhb.figlib import FULL, figure

MS = [4, 8, 16, 32, 64]
EXACT = sum(64 / (math.pi ** 6 * j * j * k * k * (j * j + k * k)) for j in range(1, 400, 2) for k in range(1, 400, 2))
assert abs(EXACT - 0.0351443) < 2e-7


def error(m):
    n, h = m - 1, 1 / m
    w = n + 2
    inner = [j * w + i for j in range(1, n + 1) for i in range(1, n + 1)]
    u, r = [0.0] * (w * w), [0.0] * (w * w)
    for i in inner:
        r[i] = h * h
    d, rr = r[:], sum(x * x for x in r)
    stop = 1e-22 * rr
    while rr > stop:
        q = {i: 4 * d[i] - d[i - 1] - d[i + 1] - d[i - w] - d[i + w] for i in inner}
        a = rr / sum(d[i] * q[i] for i in inner)
        for i in inner:
            u[i] += a * d[i]
            r[i] -= a * q[i]
        old, rr = rr, sum(x * x for x in r)
        for i in inner:
            d[i] = r[i] + rr / old * d[i]
    return math.sqrt(EXACT - h * h * sum(u))


ERR = {m: error(m) for m in MS}
assert all(abs(ERR[m] - e) < 6e-5 for m, e in zip(MS, (0.0796, 0.0415, 0.0210, 0.0105, 0.0053)))

RING = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
ALT = ("Three panels. (a) A square with eight by eight small squares, each cut by a diagonal. Six triangles around "
       "one inner vertex are shaded. (b) A tent with six sides over these triangles, with the height 1 over the "
       "vertex. (c) Five dots on logarithmic axes from (1/64, 0.005) to (1/4, 0.08), close to a line with the slope "
       "1.")


def flat(x, y, z=0.0):
    return x + 0.42 * y, 0.42 * y - 0.10 * x + 1.15 * z


@figure("n11-ewk-fem", size=(FULL * 0.95, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def draw(one, two, three):
    one.aspect = two.aspect = "equal"
    a, b = 3, 4
    one.polygon([(a + x, b + y) for x, y in RING], fill="accent!30", color="accent!30", width=0.2, layer=1)
    for i in range(9):
        w = 1.0 if i in (0, 8) else 0.5
        one.segment((i, 0), (i, 8), color="ink" if w == 1 else "muted", width=w)
        one.segment((0, i), (8, i), color="ink" if w == 1 else "muted", width=w)
    for i in range(-7, 8):
        one.segment((max(i, 0), max(-i, 0)), (min(8 + i, 8), min(8 - i, 8)), color="muted", width=0.5)
    one.point((a, b), color="accent", r=1.7)
    for i in range(-1, 2):
        two.segment(flat(i, -1), flat(i, 1), color="muted", width=0.5)
        two.segment(flat(-1, i), flat(1, i), color="muted", width=0.5)
    for i in range(-1, 2):
        p, q = flat(max(i, 0) - 1, max(-i, 0) - 1), flat(min(2 + i, 2) - 1, min(2 - i, 2) - 1)
        two.segment(p, q, color="muted", width=0.5)
    top = flat(0, 0, 1)
    faces = [(RING[k], RING[(k + 1) % 6]) for k in range(6)]
    faces.sort(key=lambda f: -(f[0][1] + f[1][1]) + 0.3 * (f[0][0] + f[1][0]))
    for p, q in faces:
        dark = 32 if p[0] + q[0] > 0 else 14
        two.polygon([flat(*p), flat(*q), top], fill=f"accent!{dark}", color="accent", width=0.8)
    two.point(top, color="accent", r=1.7)
    two.label(top, r"\varphi_i(p_i) = 1", pos="above", size="footnotesize", gap=4)

    def lx(t):
        return math.log(t, 2)

    three.axes(-6.6, -1.6, -8.2, -2.9, xlabel=r"\tfrac1m", ylabel="", origin=(-6.6, -8.2), xticks=[-6, -4, -2],
               xticklabels=[r"\tfrac{1}{64}", r"\tfrac{1}{16}", r"\tfrac14"], yticks=[lx(0.01), lx(0.1)],
               yticklabels=["0.01", "0.1"], over=0.4)
    s = lx(ERR[64]) + 6
    three.segment((-6.4, s - 6.4), (-1.8, s - 1.8), color="muted", width=0.9)
    for m in MS:
        three.point((lx(1 / m), lx(ERR[m])), color="accent", r=1.8)
