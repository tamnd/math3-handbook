"""N13, Chapter 12, fig:hkk-half-plane. A thin triangle with its reflection, and the half-plane operator along the axis.

On the line s = 0 the function 1_R is the indicator function of (0, 1). There P = (I + iH)/2 has the modulus |log|x/(x-1)||/(2 pi)
outside of [0, 1]. The program checks the lower bounds with a sum for the integral of the Hilbert transform.
"""

import math

from mhb.figlib import FULL, figure


def modulus(x):
    h = math.log(abs(x / (x - 1))) / math.pi
    return 0.5 * math.hypot(1 if 0 < x < 1 else 0, h)


for t in (0.05, 0.3, 1.0):
    n = 20000
    integral = sum(1 / ((j + 0.5) / n + t) for j in range(n)) / n
    assert abs(modulus(-t) - integral / (2 * math.pi)) < 1e-6
assert abs(modulus(-1) - 0.110) < 5e-4 and all(modulus(-j / 100) >= modulus(-1) for j in range(1, 100))
for j in range(1, 101):             # the dark half: |s| <= t/2
    t = j / 100
    assert math.log((1 + t) / (1.5 * t)) / (2 * math.pi) > 0.045

U, B = (0.32, 1.15), 0.24           # the vector u and half of the base


def at(tau, s):
    return tau * U[0] + s * B, tau * U[1]


ALT = ("Left: a thin triangle below a point V and its reflection R above V. A dark narrower triangle with the same "
       "vertex lies in the lower one, and an arrow u points along the axis. Right: a curve over the positions from "
       "-1 to 2. It rises to infinity at 0 and at 1, is at least one half between them, with this value in the "
       "middle, and is small but positive at the left of 0.")


@figure("n13-hkk-half-plane", size=(FULL * 0.9, 2.4), panels=2, share=False, aspect="auto", ratios=(1, 1.8), alt=ALT)
def half_plane(left, right):
    left.aspect = "equal"
    left.region([at(0, 0), at(1, 1), at(1, -1)], color="muted", k=0.7, edge="muted")
    left.region([at(0, 0), at(-1, 1), at(-1, -1)], color="accent", k=0.8)
    left.region([at(0, 0), at(-1, 0.5), at(-1, -0.5)], color="accent", k=0.35)
    left.path([at(0, 0), at(-1, 1), at(-1, -1)], color="accent", width=0.9, closed=True)
    left.point(at(0, 0), "V_j", pos="left", size="small")
    left.arrow((at(-1, 0)[0] + 0.45, at(-1, 0)[1]), (at(0, 0)[0] + 0.45, at(0, 0)[1]), color="ink", width=0.8)
    left.label((at(-0.5, 0)[0] + 0.45, at(-0.5, 0)[1]), "u", pos="right", size="small")
    left.label(at(0.75, 0), "R_j", pos="center", size="small")
    left.label(at(-0.85, -1), "T_j", pos="left", size="small")
    right.axes(-1.3, 2.2, 0, 1.0, xlabel="", ylabel="", xticks=[-1, 1, 2], yticks=[0.5], yticklabels=[r"\frac12"], over=0.08)
    for a, b in ((-1.3, 0), (0, 1), (1, 2.2)):
        pts = [(a + (b - a) * j / 1200, modulus(a + (b - a) * j / 1200)) for j in range(1, 1200)]
        pts = [p for p in pts if p[1] <= 1.0]
        right.curve(pts, color="accent" if a < 0 else "muted", width=1.4 if a < 0 else 1.0)
    right.segment((-1, 0), (-1, modulus(-1)), color="muted", width=0.5, dash="dashed")
    right.label((-1, modulus(-1)), "0.110", pos="above", size="scriptsize")
    right.caption = r"$|P_v 1_R|$ on the line $s = 0$"
