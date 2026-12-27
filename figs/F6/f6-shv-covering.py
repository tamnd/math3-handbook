"""F6, Chapter 12, fig:shv-covering. The sheaf of sections of the helix p : ℝ → S^1, t ↦ (cos 2πt, sin 2πt).

(a) The helix above the circle, and an arc A of the circle with three of the lifts of A. (b) The circle cut open at
the point (1, 0), as the angles θ in [0, 2π). Over an arc that misses (1, 0), the sections are the functions s_n(θ) =
θ/(2π) + n with n ∈ ℤ. So F(A) ≅ ℤ for each open arc A ≠ S^1. Following a section once around the circle adds 1 to n,
so F(S^1) = ∅.
"""

import math

from mhb.figlib import FULL, figure


def p(t):
    return (math.cos(2 * math.pi * t), math.sin(2 * math.pi * t))


def s(n, theta):
    return theta / (2 * math.pi) + n


ARC = (0.6, 2.2)                                                 # the arc of the angles between 0.6 and 2.2
for n in range(-3, 4):
    for k in range(101):
        th = ARC[0] + (ARC[1] - ARC[0]) * k / 100
        assert max(abs(u - v) for u, v in zip(p(s(n, th)), (math.cos(th), math.sin(th)))) < 1e-12
# Any section over the arc is one s_n: its difference with s_0 is continuous with values in ℤ, so constant.
# Going around: the lift of the loop theta from 0 to 2π that starts at s_n(0) = n ends at n + 1.
assert abs(s(0, 2 * math.pi) - (s(0, 0) + 1)) < 1e-12
lifts = [round(s(n, ARC[0]) - s(0, ARC[0])) for n in range(-3, 4)]
assert lifts == list(range(-3, 4)) and len(set(lifts)) == 7       # distinct n give distinct sections

ALT = ("Left: an ellipse, the circle seen at an angle, and above it a helix that winds around it three times. A "
       "highlighted arc on the ellipse has three highlighted pieces of the helix above it, one on each turn. Right: "
       "a pair of axes with the angle from 0 to 2 pi on the horizontal axis and three parallel slanted lines, the "
       "graphs of theta over 2 pi plus n. Over an interval of angles, three short pieces of these lines are "
       "highlighted.")


def proj(t, h=0.55):
    """The point of the helix over the angle 2πt, in a drawing where the circle is an ellipse."""
    x, y = p(t)
    return (x, 0.35 * y + h * t)


@figure("f6-shv-covering", size=(FULL, 2.4), panels=2, alt=ALT)
def covering(a, b):
    a.path([proj(k / 120, 0.0) for k in range(121)], color="ink", closed=True)
    a.path([(proj(t / 200)[0], proj(t / 200)[1] + 0.6) for t in range(0, 601)], color="muted")
    th0, th1 = ARC[0] / (2 * math.pi), ARC[1] / (2 * math.pi)
    a.path([proj(th0 + (th1 - th0) * k / 30, 0.0) for k in range(31)], color="series2", width=2.4)
    for n in range(3):
        pts = [proj(n + th0 + (th1 - th0) * k / 30) for k in range(31)]
        a.path([(x, y + 0.6) for x, y in pts], color="series1", width=2.4)
    a.label((1.05, 0.0), r"S^1", pos="right", size="scriptsize")
    a.label(proj(th1, 0.0), r"A", pos="below", color="series2", size="scriptsize")
    a.caption = r"the helix over the circle"
    b.axes(0, 2 * math.pi + 0.3, -0.2, 3.2, xlabel=r"\theta", ylabel="", xticks=[0, 2 * math.pi],
           xticklabels=["0", r"2\pi"], yticks=[1, 2, 3])
    for n in range(3):
        b.function(lambda th, n=n: s(n, th), 0, 2 * math.pi, color="muted")
        b.function(lambda th, n=n: s(n, th), ARC[0], ARC[1], color="series1", width=2.4)
        b.label((2 * math.pi, s(n, 2 * math.pi) - 0.05), "s_%d" % n, pos="right", size="scriptsize", color="series1")
    b.segment((ARC[0], -0.12), (ARC[1], -0.12), color="series2", width=2.4)
    b.caption = r"sections $s_n$ over an arc"
