"""N12, Chapter 12, fig:scat-square-well. The transmission probability of a square well.

For V = -V_0 on (-a, a), ex:scat-square-well gives 1/|t|^2 = 1 + V_0^2 sin^2(2qa)/(4 k^2 q^2) with q = sqrt(k^2 + V_0).
The curve shows |t|^2 against E = k^2 in [0, 40] for V_0 = 5 and a = 1, with dots at the transparent energies
E_n = n^2 pi^2/4 - 5 for n = 2, 3, 4. The program checks the formula against the transfer matrix product of
alg:scat-transfer for the three constant pieces at a few energies, and the values 4.87, 17.21, 34.48.
"""

import numpy as np

from mhb.figlib import FULL, figure

V0, A = 5.0, 1.0
E = np.linspace(1e-4, 40, 4001)
K = np.sqrt(E)
Q = np.sqrt(E + V0)
T2 = 1 / (1 + V0 ** 2 * np.sin(2 * Q * A) ** 2 / (4 * K ** 2 * Q ** 2))
EN = [n ** 2 * np.pi ** 2 / (4 * A ** 2) - V0 for n in (2, 3, 4)]
assert [round(e, 2) for e in EN] == [4.87, 17.21, 34.48], EN


def transfer(k):
    """|t|^2 by the transfer matrix of (u, u') across (-a, a), matched to plane waves."""
    q = np.sqrt(k ** 2 + V0)
    m = np.array([[np.cos(2 * q * A), np.sin(2 * q * A) / q], [-q * np.sin(2 * q * A), np.cos(2 * q * A)]])
    right = np.array([np.exp(1j * k * A), 1j * k * np.exp(1j * k * A)])     # u = e^{ikx} right of the well
    u, du = np.linalg.solve(m, right)
    amp = (u + du / (1j * k)) / 2 * np.exp(1j * k * A)                    # the coefficient of e^{ikx} on the left
    return 1 / abs(amp) ** 2


for e in (0.5, 3.0, 10.0, 25.0):
    k = np.sqrt(e)
    q = np.sqrt(e + V0)
    assert abs(transfer(k) - 1 / (1 + V0 ** 2 * np.sin(2 * q * A) ** 2 / (4 * e * q ** 2))) < 1e-12

ALT = ("Against the energy E from 0 to 40, the curve |t|^2 starting at 0, rising quickly, and touching 1 at "
       "E = 4.87, 17.21 and 34.48, marked by dots labelled with these values. Between them are shallow dips that "
       "become shallower as E grows; the deepest, after the first peak, goes down to about %.2f."
       % float(T2[(E > 4.87) & (E < 17.21)].min()))


@figure("n12-scat-square-well", size=(FULL, 2.0), aspect="auto", alt=ALT)
def square_well(a):
    a.axes(0, 40, 0, 1.1, xlabel="E", ylabel="", xticks=[10, 20, 30], yticks=[0.5, 1], over=0.08)
    a.curve(list(zip(E.tolist(), T2.tolist())), color="series1")
    for e in EN:
        a.point((float(e), 1.0), color="ink", r=1.3)
        a.label((float(e), 1.0), f"{e:.2f}", pos="above", size="scriptsize")
