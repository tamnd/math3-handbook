"""N11, Chapter 7, fig:ecz-symbol. The factors on the circle, and the error of the computed mixed derivative.

The test function is u = exp(sin 2 pi x + cos 2 pi (x + y)). The program transforms f = -Laplace u with a direct sum
in each variable, multiplies by the factors, transforms back and compares with the formula for the mixed derivative.
"""

import cmath
import math

from mhb.figlib import FULL, figure

W = 2 * math.pi


def parts(x, y):
    """u and its second derivatives (xx, xy, yy) at one point."""
    a, b = W * x, W * (x + y)
    g = math.exp(math.sin(a) + math.cos(b))
    gx, gy = W * (math.cos(a) - math.sin(b)), -W * math.sin(b)
    hxx, hxy = -W * W * (math.sin(a) + math.cos(b)), -W * W * math.cos(b)
    return g, g * (gx * gx + hxx), g * (gx * gy + hxy), g * (gy * gy + hxy)


def transform(z, sign):
    """The discrete Fourier transform in the last index, then a transposition."""
    n = len(z)
    w = [cmath.exp(sign * W * 1j * k / n) for k in range(n)]
    return [[sum(row[j] * w[j * k % n] for j in range(n)) for row in z] for k in range(n)]


def errors(n):
    vals = [[parts(i / n, j / n) for j in range(n)] for i in range(n)]
    z = transform(transform([[-(v[1] + v[3]) for v in row] for row in vals], -1), -1)
    fr = [k if 2 * k <= n else k - n for k in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j == 0 or 2 * i == n or 2 * j == n:
                z[i][j] = 0
            else:
                z[i][j] *= -fr[i] * fr[j] / (fr[i] ** 2 + fr[j] ** 2) / n ** 2
    z = transform(transform(z, 1), 1)
    top = max(abs(v[2]) for row in vals for v in row)
    fast = max(abs(z[i][j].real - vals[i][j][2]) for i in range(n) for j in range(n))
    u = [[v[0] for v in row] for row in vals]
    slow = 0.0
    for i in range(n):
        for j in range(n):
            p, q, r, s = (i + 1) % n, (i - 1) % n, (j + 1) % n, (j - 1) % n
            slow = max(slow, abs((u[p][r] - u[p][s] - u[q][r] + u[q][s]) * n * n / 4 - vals[i][j][2]))
    return fast / top, slow / top


NS = [8, 16, 32, 64]
ERR = {n: errors(n) for n in NS}
assert ERR[32][0] < 1e-11 and 3.5 < ERR[32][1] / ERR[64][1] < 4.3, ERR

ALT = ("(a) Two waves over the angle from 0 to 2 pi, one between -1 and 0 and one between -1/2 and 1/2. (b) A "
       "logarithmic vertical axis. A dashed line falls slowly from about 0.6 to about 0.02. A solid line falls "
       "faster and faster from about 0.2 at N = 8 to below 10^-11 at N = 32, and on to below 10^-15 at N = 64, the "
       "level of the rounding errors.")


@figure("n11-ecz-symbol", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    ts = [W * i / 160 for i in range(161)]
    one.axes(0, W, -1.2, 0.6, xlabel=r"\theta", ylabel="", origin=(0, -1.2), xticks=[math.pi / 2, math.pi, W],
             xticklabels=[r"\frac{\pi}{2}", r"\pi", r"2\pi"], yticks=[-1, -0.5, 0, 0.5],
             yticklabels=["-1", r"-\frac12", "0", r"\frac12"], over=0.45)
    one.segment((0, 0), (W, 0), color="muted", width=0.8, dash="dashed")
    one.path([(t, -math.cos(t) ** 2) for t in ts], color="ink", width=1.1)
    one.path([(t, -math.cos(t) * math.sin(t)) for t in ts], color="accent", width=1.3)
    one.label((math.pi, -0.45), r"\partial_{11} u", pos="center", size="footnotesize")
    one.label((3 * math.pi / 4, 0.5), r"\partial_{12} u", pos="above", size="footnotesize")
    two.axes(3, 6.2, -16, 1, xlabel="N", ylabel="", origin=(3, -16), xticks=[3, 4, 5, 6], xticklabels=["8", "16", "32", "64"],
             yticks=[-15, -10, -5, 0], yticklabels=["10^{-15}", "10^{-10}", "10^{-5}", "1"], over=0.9)
    for k, color, dash in ((1, "ink", "dashed"), (0, "accent", "solid")):
        pts = [(math.log2(n), math.log10(ERR[n][k])) for n in NS]
        two.path(pts, color=color, width=1.1, dash=dash)
        for p in pts:
            two.point(p, color=color, r=1.8)
