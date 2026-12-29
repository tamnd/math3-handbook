"""Helpers of G24, Chapter 3: the power of a point, the radical axis and the radical centre.

    power(P, circle)                    the power |OP|^2 - r^2 of P for the circle (O, r)
    radical_axis(c1, c2)                two points K, K' of the radical axis; K is on the line of centres
    radical_centre(c1, c2, c3)          the point with equal powers for three circles with centres not collinear

Run `python3 g24rax.py` for the self-test: it checks on random circles that the two points of the axis have equal
powers, that the axis is perpendicular to the line of centres, and that the radical centre has equal powers.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g24kit import dist, perp  # noqa: E402


def power(P, circle) -> float:
    """The power |OP|^2 - r^2 of the point P with respect to the circle (O, r)."""
    O, r = circle
    v = np.asarray(P, float) - O
    return float(v @ v - r * r)


def radical_axis(c1, c2):
    """Two points K, K' of the radical axis of two circles with different centres; K is on the line of centres."""
    (O1, r1), (O2, r2) = c1, c2
    d = dist(O1, O2)
    u = (np.asarray(O2, float) - O1) / d
    K = np.asarray(O1, float) + (d * d + r1 * r1 - r2 * r2) / (2 * d) * u
    return K, K + perp(u)


def radical_centre(c1, c2, c3) -> np.ndarray:
    """The point with equal powers for three circles whose centres are not collinear."""
    O1, r1 = np.asarray(c1[0], float), c1[1]
    rows, rhs = [], []
    for (Oi, ri) in (c2, c3):
        Oi = np.asarray(Oi, float)
        rows.append(2 * (Oi - O1))
        rhs.append(float(Oi @ Oi - ri * ri - O1 @ O1 + r1 * r1))
    return np.linalg.solve(np.array(rows), np.array(rhs))


def selftest(seed: int = 3, trials: int = 300) -> int:
    rng = np.random.default_rng(seed)
    n = 0
    for _ in range(trials):
        cs = [(rng.uniform(-5, 5, 2), rng.uniform(0.2, 3)) for _ in range(3)]
        K, K2 = radical_axis(cs[0], cs[1])
        assert np.isclose(power(K, cs[0]), power(K, cs[1])) and np.isclose(power(K2, cs[0]), power(K2, cs[1]))
        assert np.isclose(float((K2 - K) @ (cs[1][0] - cs[0][0])), 0.0)
        R = radical_centre(*cs)
        assert np.isclose(power(R, cs[0]), power(R, cs[1])) and np.isclose(power(R, cs[0]), power(R, cs[2]))
        n += 4
    return n


if __name__ == "__main__":
    print(f"g24rax self-test: {selftest()} checks passed")
