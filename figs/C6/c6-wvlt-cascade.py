"""C6, Chapter 7, fig:wvlt-cascade. Six steps of the cascade for the filter with four taps, started from the box.

After s steps the function is constant on the intervals of length 2^-s, with v'[k] = sqrt 2 * sum h[l] v[k - 2^s l].
The thin curve is phi on the grid of step 2^-8, from phi(1) = (1 + sqrt 3)/2 and phi(2) = (1 - sqrt 3)/2 by the
equation of refinement. The program checks that the integral of every step is 1, and the values phi(1/2) = (2 + sqrt
3)/4, phi(3/2) = 0 and phi(5/2) = (2 - sqrt 3)/4.
"""

import math

from mhb.figlib import FULL, figure

R = math.sqrt(3)
H = [(1 + R) / 4, (3 + R) / 4, (3 - R) / 4, (1 - R) / 4]    # sqrt 2 times the taps
FINE = 8


def finer(v, s):
    """The values on the grid of step 2^-(s + 1) from those on the grid of step 2^-s."""
    size = 2 ** s
    return [sum(H[n] * v[k - size * n] for n in range(4) if 0 <= k - size * n < len(v))
            for k in range(len(v) + 3 * size)]


STEPS = [[1.0]]
for s in range(6):
    STEPS.append(finer(STEPS[-1], s))
for s, v in enumerate(STEPS):
    assert abs(sum(v) / 2 ** s - 1) < 1e-12 and len(v) == 3 * 2 ** s - 2
PHI = [0, (1 + R) / 2, (1 - R) / 2, 0]
for s in range(FINE):
    PHI = finer(PHI, s)
Q = 2 ** (FINE - 1)
EXACT = {Q: (2 + R) / 4, 2 * Q: (1 + R) / 2, 3 * Q: 0, 5 * Q: (2 - R) / 4}
assert all(abs(PHI[k] - y) < 1e-12 for k, y in EXACT.items())

ALT = ("Six panels over [0, 3] with the same thin curve, a high peak at x = 1 and a dip below 0 at x = 2. The thick "
       "step functions have the steps 1/2, 1/4, 1/8, 1/16, 1/32 and 1/64. The steps come "
       "closer to the curve from panel to panel, and in the last one they still miss it a little near the peak.")


@figure("c6-wvlt-cascade", size=(FULL * 0.95, 3.0), panels=6, cols=3, share=False, aspect="auto", alt=ALT)
def cascade(*panels):
    for s, c in enumerate(panels, 1):
        c.axes(0, 3, -0.5, 1.5, xlabel="", ylabel="", xticks=[1, 3], yticks=[1], over=0.2)
        c.path([(k / 2 ** FINE, y) for k, y in enumerate(PHI)], color="ink", width=0.5)
        w = 2.0 ** -s
        top = [p for k, u in enumerate(STEPS[s]) for p in ((k * w, u), (k * w + w, u))]
        c.path([(0, 0), *top, (top[-1][0], 0)], color="accent", width=1.0)
        c.label((2.3, 1.2), f"s = {s}", pos="center", size="footnotesize")
