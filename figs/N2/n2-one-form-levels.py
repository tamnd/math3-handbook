"""N2, Chapter 16, fig:df-one-form-levels.

(a) The 1-form 2 dx + dy at one point, drawn as the parallel level lines of the linear function v -> 2 v_1 + v_2 at
the values -2, ..., 3, each labelled with its value. The vector v = (1, 1) starts at 0 on the line of value 0 and ends
on the line of value 3, so it crosses three lines. (b) The differential of f(x, y) = x^2 + y^2, drawn as the level
circles f = 1, ..., 8. A curve runs from a point on the circle f = 1 to a point on the circle f = 8 and crosses seven
circles; the integral of df along it is 8 - 1 = 7.

The method: plain drawing in the plane. The program checks that 2 v_1 + v_2 = 3 for v = (1, 1) and that v crosses
the lines of value 1, 2 and 3. For panel (b) it checks that f increases along the curve, from 1 to 8, so the curve
meets each circle f = 2, ..., 8 once, and it checks the line integral of df by the midpoint rule.
"""

import math

from mhb.figlib import FULL, figure

LEVELS = list(range(-2, 4))
V = (1.0, 1.0)
assert 2 * V[0] + V[1] == 3
CROSSED = [c for c in LEVELS if 0 < c <= 2 * V[0] + V[1]]
assert CROSSED == [1, 2, 3]


def gam(t):
    r = math.sqrt(1 + 7 * t)
    a = math.radians(200 - 175 * t)
    return (r * math.cos(a), r * math.sin(a))


def f(p):
    return p[0] ** 2 + p[1] ** 2


TS = [k / 200 for k in range(201)]
FS = [f(gam(t)) for t in TS]
assert abs(FS[0] - 1) < 1e-12 and abs(FS[-1] - 8) < 1e-12
assert all(b > a for a, b in zip(FS, FS[1:]))
N, H, S = 1000, 1e-6, 0.0
for k in range(N):
    t = (k + 0.5) / N
    p = gam(t)
    dp = [(gam(t + H)[i] - gam(t - H)[i]) / (2 * H) for i in range(2)]
    S += (2 * p[0] * dp[0] + 2 * p[1] * dp[1]) / N
assert abs(S - 7) < 1e-6
ALT = ("Left: six parallel slanted lines, the level lines of 2 v1 + v2 at the values -2 to 3, labelled with their "
       "values. An arrow v from the origin to (1, 1) crosses the lines of values 1, 2 and 3. Right: eight circles "
       "around the origin, the level circles of x squared plus y squared at the values 1 to 8. A curve starts on the "
       "inner circle at the lower left and winds outward to the outer circle at the upper right, crossing seven "
       "circles.")


@figure("n2-one-form-levels", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def one_form_levels(a, b):
    a.view(-1.6, 2.2, -1.6, 2.2)
    for c in LEVELS:
        p, q = ((c + 1.6) / 2, -1.6), ((c - 2.2) / 2, 2.2)
        a.segment(p, q, color="muted", width=0.5)
        a.label(p, str(c), pos="below", size="small", color="muted")
    a.arrow((0, 0), V, color="accent", width=1.1, label=r"\mathbf{v}", pos="above left")
    a.point((0, 0), r"\mathbf{0}", pos="below left", r=1.4)
    a.caption = r"$2 \, dx + dy$ and $\mathbf{v} = (1, 1)$"
    for k in range(1, 9):
        b.circle((0, 0), math.sqrt(k), color="muted", width=0.5)
    b.curve([gam(t) for t in TS], color="accent", arrow="->")
    b.point(gam(0), r"f = 1", pos="above right", r=1.4)
    b.point(gam(1), r"f = 8", pos="right", r=1.4)
    b.caption = r"$df$ for $f = x^2 + y^2$"
