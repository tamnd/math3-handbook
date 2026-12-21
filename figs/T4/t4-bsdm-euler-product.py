"""T4, Chapter 12, fig:bsdm-euler-product.

The partial Euler products of L(E, s) for 37a, y^2 + y = x^3 - x, over the primes p <= X, at s = 2, 1.5 and 1,
against log10 X for the 17 bounds X = 10^(k/4), 4 <= k <= 20. Dashed lines mark L(E, 2) = 0.381575 and
L(E, 1.5) = 0.183965. At s = 1 the products fall toward L(E, 1) = 0 and reach 0.01055 at X = 10^5.

The method: the products come from the traces a_p of the function Trace of examples/T4/lseries, with the factor
(1 + 37^-s)^-1 at the bad prime; the limits come from the function Value, which evaluates the integral of
Section 12.2. The script checks the first product at s = 1 by hand (primes 2, 3, 5, 7 with a_p = -2, -3, -2,
-1, and the factor at 37 absent) and that the products at s = 2 and s = 1.5 end near their limits.
"""

import math

from mhb.figlib import FULL, figure

K = list(range(4, 21))
PROD = {
    "1": [0.08333, 0.04138, 0.04276, 0.02826, 0.03185, 0.02458, 0.02114, 0.02121, 0.02131, 0.01723, 0.01463,
          0.01550, 0.01303, 0.01231, 0.01077, 0.01225, 0.01055],
    "1.5": [0.23108, 0.19175, 0.19712, 0.18603, 0.19031, 0.18631, 0.18514, 0.18573, 0.18572, 0.18472, 0.18420,
            0.18445, 0.18412, 0.18408, 0.18397, 0.18410, 0.18401],
    "2": [0.40334, 0.38227, 0.38476, 0.38142, 0.38253, 0.38178, 0.38162, 0.38169, 0.38166, 0.38160, 0.38158,
          0.38159, 0.38158, 0.38158, 0.38157, 0.38158, 0.38158],
}
LIMIT = {"2": 0.381575, "1.5": 0.183965}
assert all(len(v) == 17 for v in PROD.values())

AP = {2: -2, 3: -3, 5: -2, 7: -1}


def first(s):
    out = 1.0
    for p, a in AP.items():
        out /= 1 - a * p ** -s + p ** (1 - 2 * s)
    return out


for key in PROD:
    assert abs(first(float(key)) - PROD[key][0]) < 1e-5, key
assert abs(first(1.0) - 1 / 12) < 1e-12
assert abs(PROD["2"][-1] - LIMIT["2"]) < 1e-5 and abs(PROD["1.5"][-1] - LIMIT["1.5"]) < 1e-4
assert PROD["1"][-1] < 0.011 and min(PROD["1"]) == PROD["1"][-1]

ALT = ("Three broken lines of dots against log10 X from 1 to 5. The top line, for s = 2, starts at 0.40 and "
       "settles at once on a dashed level at 0.3816. The middle line, for s = 1.5, starts at 0.23 and settles on "
       "a dashed level at 0.1840. The bottom line, for s = 1, starts at 0.083 and sinks slowly toward 0, "
       "reaching 0.011.")


@figure("t4-bsdm-euler-product", size=(FULL, 2.6), aspect="auto", alt=ALT)
def euler_product(c):
    c.view(0.55, 5.9, -0.05, 0.47)
    c.axes(0.8, 5.2, 0, 0.42, xlabel=r"\log_{10} X", ylabel="", xticks=(1, 2, 3, 4, 5),
           yticks=(0.1, 0.2, 0.3, 0.4), origin=(0.8, 0), zero="", over=0.15)
    for i, key in enumerate(("2", "1.5", "1")):
        col = f"series{i + 1}"
        pts = [(k / 4, v) for k, v in zip(K, PROD[key])]
        c.path(pts, color=col, width=0.8)
        for p in pts:
            c.point(p, color=col, r=1.1)
        if key == "1":
            c.label((pts[-1][0], pts[-1][1] + 0.012), f"s = {key}", pos="above", color=col, size="footnotesize")
        else:
            c.label((pts[-1][0] + 0.08, pts[-1][1]), f"s = {key}", pos="right", color=col, size="footnotesize")
        if key in LIMIT:
            c.path([(0.8, LIMIT[key]), (5.0, LIMIT[key])], color="muted", width=0.5, dash="dashed")
