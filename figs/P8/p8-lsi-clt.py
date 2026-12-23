"""P8, Chapter 5, fig:lsi-clt. From the cube to the line by the central limit theorem.

S_m is the sum of m random signs divided by sqrt(m), and f(x) = 1 + sin x. Panel (a) draws f and its values at the 17
values of S_16. Panel (b) draws Ent(f(S_m)^2) and the bound (1/2) sum E (f - f with one sign flipped)^2 for m from 1 to
40, and the two limits for a Gaussian variable. The program checks the inequality for each m and the limits 0.718 and
1 + exp(-2) = 1.135.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return 1 + math.sin(x)


def xlx(x):
    return x * math.log(x) if x > 0 else 0.0


def sides(m):
    r = math.sqrt(m)
    law = [math.comb(m, k) / 2**m for k in range(m + 1)]
    at = [f((2 * k - m) / r) for k in range(m + 1)]
    second = sum(p * y * y for p, y in zip(law, at))
    ent = sum(p * xlx(y * y) for p, y in zip(law, at)) - xlx(second)
    diff = 0.0
    for k in range(m + 1):  # k signs are +1; the flip of one of them lowers k, the flip of another one raises it
        if k > 0:
            diff += law[k] * k * (at[k] - at[k - 1]) ** 2
        if k < m:
            diff += law[k] * (m - k) * (at[k] - at[k + 1]) ** 2
    return ent, diff / 2


X = np.linspace(-9, 9, 36001)
W = np.exp(-X * X / 2) / math.sqrt(2 * math.pi) * (X[1] - X[0])
Y = (1 + np.sin(X)) ** 2
LOG = np.where(Y > 0, Y * np.log(np.maximum(Y, 1e-300)), 0)
ENT = (W * LOG).sum() - xlx((W * Y).sum())
BOUND = 2 * (W * np.cos(X) ** 2).sum()
assert math.isclose(BOUND, 1 + math.exp(-2), abs_tol=1e-6) and math.isclose(BOUND, 1.135, abs_tol=5e-4)
assert math.isclose(ENT, 0.718, abs_tol=5e-4), ENT
MS = range(1, 41)
PAIRS = {m: sides(m) for m in MS}
assert all(e <= b for e, b in PAIRS.values())
E4, B4 = sides(400)
assert abs(E4 - ENT) < 0.02 and abs(B4 - BOUND) < 0.02, (E4, B4)

ALT = ("Two panels. (a) The curve 1 + sin x from -4.4 to 4.4 with 17 dots at equal steps of one half. (b) Two broken "
       "lines over m from 1 to 40. The dashed bound is above the solid entropy, and both come near two thin "
       "horizontal lines at 1.135 and 0.718.")


@figure("p8-lsi-clt", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def clt(a, b):
    a.axes(-4.5, 4.5, 0, 2.3, xlabel="x", ylabel="", xticks=[-4, -2, 2, 4], yticks=[1, 2], origin=(0, 0), over=0.03)
    a.curve([(x, f(x)) for x in np.linspace(-4.4, 4.4, 177)], color="ink", width=0.9)
    for k in range(17):
        x = (2 * k - 16) / 4
        a.point((x, f(x)), color="accent", r=1.6)
    top = 1.1 * max(v for p in PAIRS.values() for v in p)
    b.axes(0, 41, 0, top, xlabel="m", ylabel="", xticks=[10, 20, 30, 40], yticks=[0.5, 1], yticklabels=["0.5", "1"],
           origin=(0, 0), over=0.03)
    for h in (ENT, BOUND):
        b.segment((0, h), (41, h), color="muted", width=0.5)
    b.curve([(m, PAIRS[m][1]) for m in MS], color="ink", width=1.0, dash="dashed")
    b.curve([(m, PAIRS[m][0]) for m in MS], color="accent", width=1.2)
    a.caption = "$f$ and the values of $S_{16}$"
    b.caption = "the two sides"
