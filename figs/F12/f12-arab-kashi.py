"""F12, Chapter 6, fig:arab-kashi. The error pi - n sin(pi/n) of the regular n-gon inscribed in a circle of radius 1
(half the gap between 2 pi and its perimeter), for n = 6 * 2^k, k = 0, ..., 27, on a logarithmic scale, with the
bound pi^3/(6 n^2) of the chapter. Archimedes stops at n = 96 (k = 4); al-Kashi goes to n = 3 * 2^28 (k = 27). The
error is n (t - sin t) with t = pi/n, summed from its series so that no digits cancel. The program checks the value
7.968491e-18 at k = 27, which the Go program gives too."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402


def gap(n):
    t = math.pi / n
    s, term, k = 0.0, t, 1
    while True:  # t - sin t = t^3/3! - t^5/5! + ...
        term *= t * t / ((2 * k) * (2 * k + 1))
        if term < 1e-30 * max(s, 1e-300) and k > 2:
            break
        s += term if k % 2 == 1 else -term
        k += 1
    return n * s


ROWS = []
for k in range(28):
    n = 6 * 2 ** k
    e, bound = gap(n), math.pi ** 3 / (6 * n * n)
    assert 0 < e < bound
    ROWS.append((k, n, -math.log10(e), -math.log10(bound)))
assert math.isclose(gap(6), math.pi - 3, rel_tol=1e-12)
assert math.isclose(gap(96), math.pi - 96 * math.sin(math.pi / 96), rel_tol=1e-9)
assert ROWS[27][1] == 3 * 2 ** 28 and math.isclose(gap(3 * 2 ** 28), 7.968491e-18, rel_tol=1e-6)
assert ROWS[27][2] > 17 and ROWS[0][2] < 1

ALT = ("A plot with the number of doublings k from 0 to 27 across and minus the base-10 logarithm of the error up. "
       "The dots of the error pi - n sin(pi/n) for n = 6 times 2^k lie close to a straight rising line, from about "
       "0.85 at the hexagon to about 17.1 at n = 3 times 2^28. A dashed line shows the bound pi cubed over 6n "
       "squared, which runs through the dots. The 96-gon of "
       "Archimedes at k = 4 and al-Kashi's polygon at k = 27 are marked.")


@figure("f12-arab-kashi", size=(4.25, 2.6), aspect="auto", alt=ALT)
def draw(cv):
    cv.axes(0, 28, 0, 18, xlabel="k", ylabel=r"-\log_{10}(\pi - n\sin(\pi/n))", xticks=[0, 4, 10, 20, 27],
            yticks=[5, 10, 15])
    cv.curve([(k, bd) for k, _, _, bd in ROWS], color="muted", width=style.VECTOR, dash="dashed")
    for k, _, v, _ in ROWS:
        cv.point((k, v), r=1.2, color="series1")
    cv.label((4, ROWS[4][2]), "n=96", pos="above left", size="footnotesize")
    cv.label((27, ROWS[27][2]), r"n=3\cdot 2^{28}", pos="below right", size="footnotesize")
