"""G1, Chapter 7, fig:ury-partition. A partition of unity on the interval [0, 4] by four bump functions.

The open cover of X = [0, 4] is U_i = (c_i - 1, c_i + 1) n X with centres c_i = 0, 4/3, 8/3, 4. The bumps are
psi_i(x) = (1 - ((x - c_i)/0.9)^2)^2 on |x - c_i| <= 0.9 and 0 elsewhere, so the support of psi_i is
[c_i - 0.9, c_i + 0.9] n X, a closed set inside U_i. Panel (a) draws the psi_i and the intervals U_i; panel (b)
draws phi_i = psi_i / (psi_1 + ... + psi_4), as in the proof of thm:ury-partition. The program checks on a grid that
the sum of the psi_i is positive, that the phi_i lie in [0, 1] and add up to 1, and that each phi_i vanishes off
its support.
"""

from mhb.figlib import FULL, figure

C = [0, 4 / 3, 8 / 3, 4]
R = 0.9
COL = ["series1", "series2", "series3", "series4"]
XS = [4 * k / 800 for k in range(801)]


def psi(i, x):
    t = (x - C[i]) / R
    return (1 - t * t) ** 2 if abs(t) <= 1 else 0.0


def phi(i, x):
    return psi(i, x) / sum(psi(j, x) for j in range(4))


assert all(sum(psi(j, x) for j in range(4)) > 0.2 for x in XS)
assert all(0 <= phi(i, x) <= 1 for i in range(4) for x in XS)
assert all(abs(sum(phi(i, x) for i in range(4)) - 1) < 1e-12 for x in XS)
assert all(phi(i, x) == 0 for i in range(4) for x in XS if abs(x - C[i]) > R)
ALT = ("Two panels over the interval from 0 to 4. Left: four hump-shaped curves of height 1, centred at 0, 4/3, 8/3 "
       "and 4, each over its own bracket below the axis, the open set U_i. Neighbouring humps overlap. Right: the "
       "four curves after division by their sum. They are flat at height 1 near their centres and cross where two "
       "of them share the height, and at each point they add up to 1.")


def frame(c):
    c.view(-0.3, 4.4, -0.62, 1.2)
    c.axes(0, 4, 0, 1.08, xlabel="x", ylabel="", xticks=(1, 2, 3, 4), yticks=(1,), over=0.25, halo=True)


@figure("g1-ury-partition", size=(FULL, 1.95), panels=2, alt=ALT)
def partition(a, b):
    frame(a)
    frame(b)
    for i in range(4):
        a.curve([(x, psi(i, x)) for x in XS], color=COL[i], width=1.0)
        b.curve([(x, phi(i, x)) for x in XS], color=COL[i], width=1.0)
        lo, hi = max(C[i] - 1, 0), min(C[i] + 1, 4)
        y = -0.3 - 0.1 * (i % 2)
        a.segment((lo, y), (hi, y), color=COL[i], width=1.2)
        a.label((C[i], y), f"U_{i + 1}", pos="below", size="scriptsize", color=COL[i], gap=1)
