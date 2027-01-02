"""C24, Chapter 2, fig:ctrb-energy. The least energy of a move against the time T, on logarithmic scales.

The first curve is the double integrator x_1' = x_2, x_2' = u from rest to rest over the distance 1. Its least
energy is 12 / T^3 (ex:ctrb-double-integrator), a line of slope -3. The second curve is the satellite of
ex:ctrb-satellite with the tangential thruster, from rest to the state (0, 0, 1, 0): the angle moves by 1 and the
satellite is again on its orbit. Its least energy is d^T W_T^{-1} d with d = (0, 0, 1, 0) (thm:ctrb-energy). The
program computes W_T by Simpson's rule with e^{As} from a scaled Taylor series and squaring. It checks the values
10953.49 at T = 1, 80.021 at T = 2 and 0.019600 at T = 6, and that the slope between T = 0.25 and T = 0.5 is near
-7 = -(2k + 1) with k = 3 (prop:ctrb-short-time).
"""

import math

import numpy as np

from mhb.figlib import figure

A = np.array([[0, 1, 0, 0], [3, 0, 0, 2], [0, 0, 0, 1], [0, -2, 0, 0]], dtype=float)
B = np.array([0, 0, 0, 1], dtype=float)
D = np.array([0, 0, 1, 0], dtype=float)


def expm(M):
    n = np.linalg.norm(M, 1)
    s = int(math.ceil(math.log2(n))) + 1 if n > 1 else 0
    X = M / 2 ** s
    E = np.eye(len(M))
    term = np.eye(len(M))
    for k in range(1, 25):
        term = term @ X / k
        E = E + term
    for _ in range(s):
        E = E @ E
    return E


def energy(T, N=2000):
    s = np.linspace(0, T, N + 1)
    w = np.ones(N + 1)
    w[1:-1:2] = 4
    w[2:-1:2] = 2
    step = expm(A * T / N)
    E = np.eye(4)
    W = np.zeros((4, 4))
    for wi in w:
        g = E @ B
        W += wi * np.outer(g, g)
        E = step @ E
    W *= T / (3 * N)
    return float(D @ np.linalg.solve(W, D))


assert abs(energy(1.0) - 10953.49) < 0.05
assert abs(energy(2.0) - 80.021) < 1e-3
assert abs(energy(6.0) - 0.019600) < 1e-6
slope = math.log(energy(0.5) / energy(0.25)) / math.log(2)
assert abs(slope + 7) < 0.1

LT = np.linspace(-1.0, 1.0, 81)
DOUBLE = np.array([(x, math.log10(12 / 10 ** (3 * x))) for x in LT])
SAT = np.array([(x, math.log10(energy(10 ** x))) for x in LT if x >= -0.3])
assert SAT[:, 1].max() < 6.3 and SAT[:, 1].min() > -3.0

ALT = ("Axes on logarithmic scales: the time T across, from 0.1 to 10, and the least energy up, from 0.001 to "
       "1000000. A straight line of slope -3 for the double integrator, from about 10000 at T = 0.1 to about 0.01 "
       "at T = 10. A second curve for the satellite starts near 1000000 at T = 0.5, falls with slope near -7, "
       "crosses the line near T = 5, and is about 0.001 at T = 10. Three dots on it mark T = 1, 2 and 6.")


@figure("c24-ctrb-energy", size=(3.4, 2.6), aspect="auto", alt=ALT)
def energy_plot(a):
    a.view(-1.35, 1.35, -3.6, 7.1)
    a.axes(-1.0, 1.0, -3.0, 6.3, xlabel="T", ylabel=r"\text{energy}", origin=(-1.0, -3.0), zero="",
           xticks=[-1, 0, 1], xticklabels=["0.1", "1", "10"],
           yticks=[-2, 0, 2, 4, 6], yticklabels=["10^{-2}", "1", "10^{2}", "10^{4}", "10^{6}"], over=0.15)
    a.curve(DOUBLE, color="ink", width=0.9)
    a.curve(SAT, color="accent", width=0.9)
    for T in (1.0, 2.0, 6.0):
        a.point((math.log10(T), math.log10(energy(T))), color="accent")
    a.label((-0.55, math.log10(12 / 10 ** (3 * -0.55))), r"12/T^3", pos="above right", gap=2)
    a.label((-0.2, math.log10(energy(10 ** -0.2))), r"\text{satellite}", pos="right", gap=3, color="accent")
