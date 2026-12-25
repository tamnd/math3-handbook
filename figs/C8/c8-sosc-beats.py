"""C8, Chapter 4, fig:sosc-beats. Beats of two pendulums with a weak spring, g/l = 1 and eta = 0.1.

q_1 = (cos t + cos nu_2 t)/2 and q_2 = (cos t - cos nu_2 t)/2 with nu_2 = sqrt 1.2. (a) q_1 with its envelope
+-cos((nu_2 - 1) t/2). (b) The energies (q_i'^2 + q_i^2)/2. The program asserts the beat period 65.83, that the envelope
bounds q_1, and that the energy of the first pendulum is small and that of the second large at half the beat period.
"""

import math

import numpy as np

from mhb.figlib import figure, style

N2 = math.sqrt(1.2)
TB = 2 * math.pi / (N2 - 1)
assert abs(TB - 65.83) < 0.005
TS = np.linspace(0, 80, 1601)


def q(t, sg):
    return (np.cos(t) + sg * np.cos(N2 * t)) / 2


def energy(t, sg):
    v = -(np.sin(t) + sg * N2 * np.sin(N2 * t)) / 2
    return (v * v + q(t, sg) ** 2) / 2


ENV = np.cos((N2 - 1) * TS / 2)
assert np.max(np.abs(q(TS, 1)) - np.abs(ENV)) < 1e-12
assert energy(TB / 2, 1) < 0.01 and energy(TB / 2, -1) > 0.45 and energy(TB, 1) > 0.45 and energy(TB, -1) < 0.01

ALT = ("Two panels over the time from 0 to 80. In the first, a fast oscillation whose dashed envelope shrinks to zero "
       "near 33 and is full again near 66. In the second, two energy curves: one falls from one half to near zero at 33 "
       "and rises again, the other does the opposite.")


@figure("c8-sosc-beats", size=(5.3, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def beats(a, b):
    a.view(-9, 91, -1.25, 1.4)
    a.axes(0, 84, -1.1, 1.15, xlabel="t", ylabel="q_1", xticks=(65.83,), xticklabels=("",), yticks=(-1, 1), zero="", over=0)
    for sg in (1, -1):
        a.path(list(zip(TS.tolist(), (sg * ENV).tolist())), color="ink", width=style.CTRL, dash="dashed")
    a.path(list(zip(TS.tolist(), q(TS, 1).tolist())), color="series1", width=style.VECTOR)
    b.view(-9, 91, -0.09, 0.72)
    b.axes(0, 84, 0, 0.64, xlabel="t", ylabel=r"\text{energy}", xticks=(TB / 2, TB), xticklabels=("32.92", "65.83"),
           yticks=(0.5,), zero="", over=0)
    b.path(list(zip(TS.tolist(), energy(TS, 1).tolist())), color="series1", width=style.CURVE)
    b.path(list(zip(TS.tolist(), energy(TS, -1).tolist())), color="series2", width=style.CURVE)
    b.label((5, 0.52), "1", pos="above right", gap=5, color="series1", size="footnotesize")
    b.label((TB / 2, 0.55), "2", pos="above", gap=5, color="series2", size="footnotesize")
