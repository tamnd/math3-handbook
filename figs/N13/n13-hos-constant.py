"""N13, Chapter 10, fig:hos-constant. The number lambda^(1/2) |I(lambda)| = 2 |F(sqrt(lambda))| for the phase x^2 on [-1, 1].

F(u) is the integral of exp(i t^2) over [0, u], by the rule of Simpson. The program checks the largest value 2.379 at lambda = 2.30
and the limit sqrt(pi) = 1.772 with the bound 2/sqrt(lambda) of eq:hos-fresnel-size.
"""

import cmath
import math

from mhb.figlib import FULL, figure

H = 0.0005
UMAX = math.sqrt(60)


def wave(t):
    return cmath.exp(1j * t * t)


VALUES = [(0.0, 0.0)]
z = 0j
i = 0
while i * H < UMAX:
    z += H / 6 * (wave(i * H) + 4 * wave((i + 0.5) * H) + wave((i + 1) * H))
    i += 1
    VALUES.append(((i * H) ** 2, 2 * abs(z)))
TOP = max(VALUES, key=lambda p: p[1])
LIMIT = math.sqrt(math.pi)
assert f"{TOP[1]:.3f}" == "2.379" and f"{TOP[0]:.2f}" == "2.30" and f"{LIMIT:.3f}" == "1.772"
assert all(abs(y - LIMIT) <= 2 / math.sqrt(x) + 1e-9 for x, y in VALUES[1:])

ALT = ("A curve over lambda from 0 to 60. It starts at 0, rises steeply to 2.379 at lambda = 2.30, and then oscillates around a dashed "
       "horizontal line at the height 1.772 with waves that become smaller.")


@figure("n13-hos-constant", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def constant(c):
    c.axes(0, 62, 0, 2.6, xlabel=r"\lambda", ylabel="", xticks=[TOP[0], 20, 40, 60], xticklabels=["2.30", "20", "40", "60"],
           yticks=[1, LIMIT, TOP[1]], yticklabels=["1", r"\sqrt\pi", "2.379"], zero="0", over=0.2)
    c.path([(0, LIMIT), (60, LIMIT)], color="muted", width=0.7, dash="dashed")
    c.path([(TOP[0], 0), TOP, (0, TOP[1])], color="muted", width=0.7, dash="dotted")
    c.curve([p for k, p in enumerate(VALUES) if k % 20 == 0 and p[0] <= 60], color="accent", width=1.3)
    c.point(TOP)
