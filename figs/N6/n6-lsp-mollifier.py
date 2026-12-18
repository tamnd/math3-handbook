"""N6, Chapter 8, fig:lsp-mollifier. Mollifiers and the smoothing of a step.

The standard bump is phi(x) = c exp(-1/(1 - x^2)) for |x| < 1 and 0 elsewhere, with c chosen so that its integral is
1 (c is about 2.2523). phi_eps(x) = phi(x/eps)/eps. Left: phi_eps for eps = 1/2, 1/4, 1/8 (series1 to series3).
Right: the indicator of [0, 1] (dashed, ink) and the smoothings 1_[0, 1] * phi_eps, computed from the distribution
function of phi_eps.

The program checks c, the areas, that each smoothing is 0 and 1 outside the eps-neighbourhoods of the jumps, and the
L^1 error 2 eps E|Y| with E|Y| about 0.334454.
"""

import math

from mhb.figlib import FULL, figure

EPS = [0.5, 0.25, 0.125]
COLOURS = ["series1", "series2", "series3"]
DASH = ["solid", "dashed", "dotted"]
M = 4000


def bump(x):
    return math.exp(-1 / (1 - x * x)) if abs(x) < 1 else 0.0


H = 2 / M
MASS = sum(bump(-1 + (i + 0.5) * H) for i in range(M)) * H
C = 1 / MASS
assert abs(C - 2.252284) < 1e-5
ABS = sum(abs(-1 + (i + 0.5) * H) * C * bump(-1 + (i + 0.5) * H) for i in range(M)) * H
assert abs(ABS - 0.334454) < 1e-5

# The distribution function of phi on [-1, 1], tabulated.
CDF = [0.0]
for i in range(M):
    CDF.append(CDF[-1] + C * bump(-1 + (i + 0.5) * H) * H)


def Phi(t):
    if t <= -1:
        return 0.0
    if t >= 1:
        return 1.0
    u = (t + 1) / H
    i = int(u)
    return CDF[i] + (u - i) * (CDF[min(i + 1, M)] - CDF[i])


def phi_eps(x, e):
    return C * bump(x / e) / e


def smooth(x, e):
    return Phi(x / e) - Phi((x - 1) / e)


for e in EPS:
    assert abs(sum(phi_eps(-e + (i + 0.5) * 2 * e / M, e) for i in range(M)) * 2 * e / M - 1) < 1e-9
    assert smooth(-e, e) == 0.0 and abs(smooth(0.5, e) - 1) < 1e-12 and smooth(1 + e, e) == 0.0
    n = 6000
    err = sum(abs(smooth(-1 + (i + 0.5) * 3 / n, e) - (1 if 0 <= -1 + (i + 0.5) * 3 / n <= 1 else 0))
              for i in range(n)) * 3 / n
    assert abs(err - 2 * e * ABS) < 2e-3

ALT = ("Two panels. Left: three bell-shaped curves centred at 0, of total widths 1, 1/2 and 1/4 and heights "
       "about 1.7, 3.3 and 6.6; the narrower ones are taller. Right: the dashed indicator of the interval from 0 to "
       "1, and three smooth curves that rise from 0 to 1 near x = 0 and fall back to 0 near x = 1; the narrower the "
       "bump, the steeper the rise and the fall.")


@figure("n6-lsp-mollifier", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def mollifier(left, right):
    left.axes(-0.6, 0.6, 0, 7, xlabel="x", ylabel="", xticks=[-0.5, 0.5], yticks=[2, 4, 6], over=0.05, origin=(-0.6, 0))
    for i, e in enumerate(EPS):
        left.function(lambda x, e=e: phi_eps(x, e), -e, e, n=300, color=COLOURS[i], width=1.1, dash=DASH[i])
    left.label((0.5, 0.3), r"\varepsilon = \tfrac12", pos="above", size="scriptsize", color=COLOURS[0])
    left.label((0.125, 6.6), r"\varepsilon = \tfrac18", pos="right", size="scriptsize", color=COLOURS[2])
    left.caption = r"$\varphi_\varepsilon$"
    right.axes(-0.6, 1.6, 0, 1.25, xlabel="x", ylabel="", xticks=[1], yticks=[1], over=0.08)
    right.path([(-0.6, 0), (0, 0), (0, 1), (1, 1), (1, 0), (1.6, 0)], color="ink", width=0.8, dash="dashed")
    for i, e in enumerate(EPS):
        right.function(lambda x, e=e: smooth(x, e), -0.6, 1.6, n=400, color=COLOURS[i], width=1.1, dash=DASH[i])
    right.caption = r"$\mathbf{1}_{[0, 1]} * \varphi_\varepsilon$"
