"""D14, Chapter 8, fig:bqpc-grover. One step of Grover's algorithm in the plane, and the probability after t steps.

The program computes the steps with the amplitudes of the marked place and of the others and compares them with the formula.
"""

from math import asin, cos, isclose, pi, sin, sqrt

from mhb.figlib import FULL, figure


def steps(n, t):
    """The probability of the marked place after t steps for n places."""
    mark = rest = 1 / sqrt(n)
    for _ in range(t):
        mean = (-mark + (n - 1) * rest) / n
        mark, rest = 2 * mean + mark, 2 * mean - rest
    return mark ** 2


N = 1024
THETA = asin(1 / sqrt(N))
CURVE = [steps(N, t) for t in range(51)]
assert all(isclose(p, sin((2 * t + 1) * THETA) ** 2, abs_tol=1e-9) for t, p in enumerate(CURVE))
assert CURVE.index(max(CURVE)) == 25 and f"{CURVE[25]:.5f}" == "0.99946"
A = asin(1 / 4)
assert isclose(steps(16, 1), sin(3 * A) ** 2)

ALT = ("Left, a grey arc of a circle with a horizontal axis and a vertical axis, whose tip has the label w. "
       "Three arrows start at the centre and end on the arc. The black arrow u has a small angle theta above the horizontal axis. The second arrow, also black, is its mirror image below the axis, "
       "with the words after the question. The third arrow is coloured, has the angle 3 theta above the axis, and has the words after one step. "
       "The angle between the arrow u and the coloured arrow is marked as 2 theta. "
       "Right, coloured dots for the steps t = 0 to 50 with the probability from 0 to 1. The dots rise from almost 0 at t = 0 to almost 1 at t = 25, where a "
       "dashed line goes down to the axis, and fall back to almost 0 at t = 50.")

R = 3.1


@figure("d14-bqpc-grover", size=(FULL, 1.95), alt=ALT)
def draw(c):
    def at(a, r=R):
        return (r * cos(a), r * sin(a))

    c.arrow((0, 0), (3.75, 0), color="muted", width=0.5)
    c.arrow((0, 0), (0, 3.45), color="muted", width=0.5)
    c.label((0, 3.45), r"\lvert w \rangle", pos="right", size="small")
    c.arc((0, 0), R, -17, 90, color="light", width=0.9)
    c.arrow((0, 0), at(A), width=1.0)
    c.label(at(A), r"\lvert u \rangle", pos="right", size="small", gap=4)
    c.arrow((0, 0), at(-A), width=1.0)
    c.text(at(-A), "after the question", pos="right", size="footnotesize", gap=4)
    c.arrow((0, 0), at(3 * A), width=1.5, color="accent")
    c.text(at(3 * A), "after one step", pos="right", size="footnotesize", gap=4, color="accent")
    c.angle((0, 0), (1, 0), at(A), r=46)
    c.label(at(A / 2, 1.87), r"\theta", pos="center", size="footnotesize")
    c.angle((0, 0), at(A), at(3 * A), r=32)
    c.label(at(2 * A, 1.42), r"2 \theta", pos="center", size="footnotesize")
    x0, sx, sy = 7.6, 0.1, 2.9
    c.arrow((x0, 0), (x0 + 5.5, 0), width=0.5)
    c.arrow((x0, 0), (x0, 3.4), width=0.5)
    c.label((x0 + 5.5, 0), "t", pos="right", size="small")
    c.text((x0 + 0.1, 3.35), "probability", pos="right", size="footnotesize")
    for t in (0, 25, 50):
        c.tick((x0 + sx * t, 0), (0, 1))
        c.label((x0 + sx * t, 0), str(t), pos="below", size="footnotesize", gap=3)
    c.tick((x0, sy), (1, 0))
    c.label((x0, sy), "1", pos="left", size="footnotesize", gap=3)
    c.segment((x0 + 25 * sx, 0), (x0 + 25 * sx, sy * CURVE[25]), color="muted", width=0.5, dash="dashed")
    for t, p in enumerate(CURVE):
        c.point((x0 + sx * t, sy * p), color="accent", r=1.2)
    c.view(-0.3, 13.4, -1.0, 3.75)
