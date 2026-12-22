"""N13, Chapter 5, fig:hlp-g-function. The Poisson extension of the indicator function of [-1, 1] and the size of its t-derivative.

u(x, t) = (arctan((x + 1)/t) - arctan((x - 1)/t)) / pi. Each cell of the grid has the gray of its middle point. The program
checks the derivative against a difference quotient, and checks that the integral of t |u_t|^2 over the half-plane is 1/4 of the
square of the norm of f, which is 1/2, to 2 percent.
"""

import numpy as np

from mhb.figlib import FULL, figure

H = 0.1
XS = np.arange(-3 + H / 2, 3, H)
TS = np.arange(H / 2, 2.4, H)


def u(x, t):
    return (np.arctan((x + 1) / t) - np.arctan((x - 1) / t)) / np.pi


def ut(x, t):
    return ((x - 1) / (t * t + (x - 1) ** 2) - (x + 1) / (t * t + (x + 1) ** 2)) / np.pi


A, B = np.meshgrid(XS, TS, indexing="ij")
assert np.allclose(ut(np.sqrt(1 + TS ** 2), TS), 0, atol=1e-12)             # the light curves are x^2 = 1 + t^2
assert np.allclose((u(A, B + 1e-5) - u(A, B - 1e-5)) / 2e-5, ut(A, B), atol=1e-6)
# the integral over x and s = log t; the integrand decays like a power at both ends of both axes
s = np.linspace(-9, 9, 1201)
y = np.linspace(-9, 9, 2401)
z = np.concatenate([-np.exp(-y) - 1, np.exp(y) - 1])                       # covers (-inf, -1) and (-1, inf) near -1 and far away
w = np.concatenate([np.exp(-y), np.exp(y)]) * (y[1] - y[0])
total = 0.0
for v in s:
    t = np.exp(v)
    # by symmetry twice the part x < 0, cut at x = 0
    total += 2 * np.sum(w * (z < 0) * ut(z, t) ** 2) * t * t * (s[1] - s[0])
print("integral", total)
assert abs(total - 0.5) < 0.01

ALT = ("Two gray pictures of the half-plane over [-3, 3]. Left: dark over the interval [-1, 1] near the bottom, and lighter "
       "with the height and to the sides. Right: dark only near the two points -1 and 1 at the bottom, on both sides of each, with "
       "two light curves that start at these points and bend outward.")


def shade(c, V):
    top = V.max()
    q = np.round(0.95 - 0.87 * np.clip(V / top, 0, 1) ** 0.8, 2)
    for k in range(len(TS)):
        i = 0
        while i < len(XS):
            e = i
            while e + 1 < len(XS) and q[e + 1, k] == q[i, k]:
                e += 1
            # each cell runs a little under the next ones, so that no white line shows between them
            a, b, t, h = -3 + i * H, min(-3 + (e + 1) * H + 0.03, 3), k * H, min((k + 1) * H + 0.03, 2.4)
            c.region([(a, t), (b, t), (b, h), (a, h)], color="ink", k=float(q[i, k]))
            i = e + 1


@figure("n13-hlp-g-function", size=(FULL * 0.95, 2.0), panels=2, share=True, alt=ALT)
def g_function(left, right):
    shade(left, u(A, B))
    shade(right, np.sqrt(B) * np.abs(ut(A, B)))
    for c, cap in ((left, "$u(x, t)$"), (right, r"$t^{1/2} \vert \partial_t u(x, t) \vert$")):
        c.axes(-3, 3, 0, 2.4, xlabel="x", ylabel="t", xticks=[-1, 1], yticks=[1, 2], origin=(-3, 0), zero="", over=0.3)
        c.path([(-1, 0), (1, 0)], color="accent", width=2.0)
        c.caption = cap
