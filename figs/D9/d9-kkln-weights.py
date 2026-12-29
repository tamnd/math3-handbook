"""D9, Chapter 7, fig:kkln-weights. For f = Tribes_{3,5} on 15 bits and the coordinate 1: the weight
w_k = sum of hat f(S)^2 over S containing 1 with |S| = k (light bars), and w_k 3^(1-k) (dark bars), k = 1, ..., 10.

The coefficients come from the Walsh-Hadamard transform of the 2^15 values, in exact fractions. The program checks
that the light bars add up to Inf_1 = 2401/16384, that the dark bars add up to 0.0426, below Inf_1^(3/2) = 0.0561,
and that the weight at the degrees 11 to 15 is below 10^-4.
"""

from fractions import Fraction

from mhb.figlib import figure, style

W, S = 3, 5
N = W * S


def walsh(v):
    v = list(v)
    h = 1
    while h < len(v):
        for i in range(0, len(v), 2 * h):
            for j in range(i, i + h):
                v[j], v[j + h] = v[j] + v[j + h], v[j] - v[j + h]
        h *= 2
    return [Fraction(a, len(v)) for a in v]


def tribes(x):  # bit j of x is 1 when x_{j+1} = -1
    return -1 if any((x >> (W * k)) & 7 == 7 for k in range(S)) else 1


COEF = walsh(tribes(x) for x in range(1 << N))
LEV = [Fraction(0)] * (N + 1)
for s in range(1 << N):
    if s & 1:
        LEV[bin(s).count("1")] += COEF[s] ** 2
INF = sum(LEV)
assert INF == Fraction(2401, 16384)
NOISY = sum(LEV[k] / 3 ** (k - 1) for k in range(1, N + 1))
assert abs(float(NOISY) - 0.0426) < 5e-5 and NOISY < INF ** 1.5 and abs(float(INF) ** 1.5 - 0.0561) < 5e-5
assert float(sum(LEV[11:])) < 1e-4
K = list(range(1, 11))
BARS = [(k, float(LEV[k]), float(LEV[k]) / 3 ** (k - 1)) for k in K]
assert max(b for _, b, _ in BARS) < 0.05

ALT = ("A bar chart with pairs of bars at the degrees 1 to 10. The light bars rise from 0.021 at degree 1 to the "
       "largest value 0.048 at degree 2, and fall to almost 0 by degree 8. The dark bars equal the light bar at "
       "degree 1, are 0.016 at degree 2, and are near 0 from degree 4 on.")


@figure("d9-kkln-weights", size=(3.8, 2.4), aspect="auto", alt=ALT)
def weights(c):
    # The heights are drawn in units of 0.01.
    c.axes(0.3, 10.7, 0, 5, xlabel="k", ylabel=r"\text{weight}", xticks=K, yticks=[1, 2, 3, 4],
           yticklabels=["0.01", "0.02", "0.03", "0.04"], over=0.3, origin=(0.3, 0), zero="")
    w = 0.17
    for k, a, b in BARS:
        a, b = 100 * a, 100 * b
        c.polygon([(k - 2 * w, 0), (k, 0), (k, a), (k - 2 * w, a)], fill="series1!35", color="series1",
                  width=style.AXIS)
        if b > 0:
            c.polygon([(k, 0), (k + 2 * w, 0), (k + 2 * w, b), (k, b)], fill="series1", color="series1",
                      width=style.AXIS)
    c.label((6.5, 4.2), r"\sum_k w_k = 0.1465, \ \ \sum_k 3^{1-k} w_k = 0.0426", pos="center",
            size="footnotesize")
