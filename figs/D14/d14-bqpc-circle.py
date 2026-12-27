"""D14, Chapter 8, fig:bqpc-circle. The Hadamard gate as a reflection of the circle of the states of one qubit.

The program checks that the matrix is the reflection in the line of the angle pi/8 and that it exchanges the two pairs.
"""

from math import cos, isclose, pi, sin, sqrt

from mhb.figlib import figure

H = [[1 / sqrt(2), 1 / sqrt(2)], [1 / sqrt(2), -1 / sqrt(2)]]


def state(a):
    return (cos(a), sin(a))


def gate(v):
    return tuple(row[0] * v[0] + row[1] * v[1] for row in H)


for k in range(16):
    assert all(isclose(x, y, abs_tol=1e-12) for x, y in zip(gate(state(k * pi / 8)), state(pi / 4 - k * pi / 8)))
PAIRS = [(0, pi / 4), (pi / 2, -pi / 4)]
assert all(isclose(x, y, abs_tol=1e-12) for a, b in PAIRS for x, y in zip(gate(state(a)), state(b)))

ALT = ("A grey circle with a horizontal and a vertical axis through its centre. A dashed coloured line through the centre has the angle pi/8 with the horizontal axis. "
       "Four points are marked on the circle. The basis state 0 is at the right end of the horizontal axis and the basis state 1 at the top. "
       "The sum of the two over root 2 is at 45 degrees above the axis, and their difference over root 2 at 45 degrees below. "
       "Two black arrows with tips at both ends cross the dashed line at right angles. "
       "The short one joins the state 0 with the sum, and the long one joins the state 1 with the difference.")

R = 2.0


@figure("d14-bqpc-circle", size=(2.9, 2.28), alt=ALT)
def draw(c):
    def at(a, r=R):
        return (r * cos(a), r * sin(a))

    c.circle((0, 0), R, color="muted", width=0.9)
    c.segment((-2.45, 0), (2.45, 0), color="muted", width=0.5)
    c.segment((0, -2.45), (0, 2.45), color="muted", width=0.5)
    c.segment(at(pi / 8, -2.6), at(pi / 8, 2.7), color="accent", width=1.3, dash="dashed")
    c.angle((0, 0), (1, 0), at(pi / 8), r=30)
    c.label(at(pi / 16, 1.42), r"\tfrac{\pi}{8}", pos="center", size="footnotesize")
    for a, b in PAIRS:
        p, q = at(a), at(b)
        d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        c.arrow((p[0] + 0.1 * u[0], p[1] + 0.1 * u[1]), (q[0] - 0.1 * u[0], q[1] - 0.1 * u[1]), both=True, width=0.8)
    for a, name, pos in ((0, r"\lvert 0 \rangle", "below right"), (pi / 2, r"\lvert 1 \rangle", "above right"),
                         (pi / 4, r"\tfrac{1}{\sqrt2} (\lvert 0 \rangle + \lvert 1 \rangle)", "above right"),
                         (-pi / 4, r"\tfrac{1}{\sqrt2} (\lvert 0 \rangle - \lvert 1 \rangle)", "below right")):
        c.point(at(a), name, pos=pos, size="footnotesize", r=2.0)
    c.view(-2.6, 3.9, -2.55, 2.55)
