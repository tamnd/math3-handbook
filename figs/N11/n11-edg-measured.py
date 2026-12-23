"""N11, Chapter 9, fig:edg-measured. The oscillation around the center of four quadrants, for the contrasts 1, 4, 9.

The same scheme as the Go program: 256 x 256 cells, harmonic means at the faces, exact values on the boundary. The
preconditioner solves with a constant coefficient in the basis of sines. The program checks the exponents of the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 256
MID = (np.arange(N) + 0.5) / N
SINE = np.sin(np.pi * np.outer(np.arange(1, N + 1), MID)) * math.sqrt(2 / N)
SINE[-1] /= math.sqrt(2)
LAM = 4 * np.sin(np.pi * np.arange(1, N + 1) / (2 * N)) ** 2
LAM = LAM[:, None] + LAM[None, :]


def poisson(f):
    return SINE.T @ ((SINE @ f @ SINE.T) / LAM) @ SINE


def exact(a, x, y):
    """The solution with the conductivity a in two opposite quadrants and 1 in the other two."""
    alpha = 4 / math.pi * math.atan(math.sqrt(1 / a))
    t = math.atan2(y - 0.5, x - 0.5) - math.pi / 4
    r, sign = math.hypot(x - 0.5, y - 0.5) ** alpha, 1
    if t < -math.pi / 4:
        t, sign = t + math.pi, -sign
    if t > 3 * math.pi / 4:
        t, sign = t - math.pi, -sign
    if t <= math.pi / 4:
        return sign * r * math.cos(alpha * t)
    return -sign * r * math.sqrt(a) * math.sin(alpha * (t - math.pi / 2))


def solve(a):
    half = MID > 0.5
    k = np.where(half[:, None] == half[None, :], float(a), 1.0)
    e = 2 * k[:, 1:] * k[:, :-1] / (k[:, 1:] + k[:, :-1])
    f = 2 * k[1:] * k[:-1] / (k[1:] + k[:-1])
    sides = [((slice(None), 0), [exact(a, 0, s) for s in MID]), ((slice(None), -1), [exact(a, 1, s) for s in MID]),
             ((0, slice(None)), [exact(a, s, 0) for s in MID]), ((-1, slice(None)), [exact(a, s, 1) for s in MID])]

    def balance(u):
        w = np.zeros_like(u)
        for at, _ in sides:
            w[at] += 2 * k[at] * u[at]
        d = e * (u[:, 1:] - u[:, :-1])
        w[:, 1:] += d
        w[:, :-1] -= d
        d = f * (u[1:] - u[:-1])
        w[1:] += d
        w[:-1] -= d
        return w

    r = np.zeros((N, N))
    for at, g in sides:
        r[at] += 2 * k[at] * np.array(g)
    u, z = np.zeros((N, N)), poisson(r)
    q, rho = z.copy(), (r * z).sum()
    first = rho
    for _ in range(300):
        w = balance(q)
        s = rho / (q * w).sum()
        u += s * q
        r -= s * w
        z = poisson(r)
        old, rho = rho, (r * z).sum()
        if rho < 1e-20 * first:
            break
        q = z + rho / old * q
    return u


DIST = np.hypot(MID[:, None] - 0.5, MID[None, :] - 0.5)
RADII = [0.25 / 2 ** j for j in range(4)]
DATA = {}
for A, WANT in ((1, 1.013), (4, 0.591), (9, 0.396)):
    V = solve(A)
    OSC = [float(np.ptp(V[DIST <= R])) for R in RADII]
    X, Y = np.log(RADII), np.log(OSC)
    SLOPE = float(np.polyfit(X, Y, 1)[0])
    ALPHA = 4 / math.pi * math.atan(math.sqrt(1 / A))
    assert abs(SLOPE - WANT) < 6e-4, (A, SLOPE)
    assert SLOPE > math.sqrt(1 / A)
    DATA[A] = (OSC, ALPHA)

ALT = ("Logarithmic axes with r from 1/32 to 1/4. Three rows of four points, each close to a straight line. The line "
       "for the contrast 1 is the steepest and the one for the contrast 9 is the flattest.")


@figure("n11-edg-measured", size=(FULL * 0.75, 2.4), aspect="auto", alt=ALT)
def draw(c):
    log = math.log2
    c.axes(-5.3, -1.7, -4.3, 1.5, xlabel="r", ylabel=r"\omega(r)", origin=(-5.3, -4.3), xticks=[-5, -4, -3, -2],
           xticklabels=[r"\frac1{32}", r"\frac1{16}", r"\frac18", r"\frac14"], yticks=[-4, -3, -2, -1, 0, 1],
           yticklabels=[r"\frac1{16}", r"\frac18", r"\frac14", r"\frac12", "1", "2"], over=0.15)
    for a, col in ((1, "ink"), (4, "accent"), (9, "ink")):
        osc, alpha = DATA[a]
        pts = [(log(r), log(w)) for r, w in zip(RADII, osc)]
        shift = sum(y - alpha * x for x, y in pts) / 4
        c.segment((-5.2, shift - 5.2 * alpha), (-1.8, shift - 1.8 * alpha), color=col, width=1)
        for q in pts:
            c.point(q, color=col, r=2)
        c.label((-5.05, shift - 5.05 * alpha), f"{a}", pos="above left", size="footnotesize")
