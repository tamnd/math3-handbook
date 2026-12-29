"""D9, Chapter 8, fig:shth-russo. The unit square of two probabilities (p_1, p_2) for the up-set "at least one of
two bits is 1", with mu = 1 - (1 - p_1)(1 - p_2). Level curves for mu = 0.2, 0.4, 0.6 and 0.8, the diagonal
p_1 = p_2 dashed, and at the point (0.3, 0.3) the gradient (1 - p_2, 1 - p_1) = (0.7, 0.7), scaled by 0.3.

The program checks that the points of each level curve have the right value of mu, that the gradient is the vector
of the two probabilities that a coordinate is pivotal, and that the derivative along the diagonal at p = 0.3 is
2 (1 - p) = 1.4, the sum of its two coordinates.
"""

from mhb.figlib import figure, style

LEVELS = (0.2, 0.4, 0.6, 0.8)


def mu(p1, p2):
    return 1 - (1 - p1) * (1 - p2)


def level(c):
    return [(c * i / 100, 1 - (1 - c) / (1 - c * i / 100)) for i in range(101)]


for c in LEVELS:
    assert all(abs(mu(x, y) - c) < 1e-12 for x, y in level(c))
P = 0.3
G = (1 - P, 1 - P)
h = 1e-7
assert abs((mu(P + h, P) - mu(P - h, P)) / (2 * h) - G[0]) < 1e-6
assert abs((mu(P + h, P + h) - mu(P - h, P - h)) / (2 * h) - 1.4) < 1e-6

ALT = ("A unit square with axes p_1 and p_2. Four curved level lines of mu, for 0.2, 0.4, 0.6 and 0.8, bend "
       "around the corner at the origin. A dashed diagonal runs from (0, 0) to (1, 1). At the point (0.3, 0.3) on "
       "the diagonal an arrow points along the diagonal, at right angles to the level line through that point.")


@figure("d9-shth-russo", size=(2.8, 2.6), aspect="equal", alt=ALT)
def russo(c):
    c.axes(0, 1, 0, 1, xlabel="p_1", ylabel="p_2", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], over=0.08)
    c.segment((1, 0), (1, 1), color="muted", width=style.CTRL)
    c.segment((0, 1), (1, 1), color="muted", width=style.CTRL)
    c.curve([(0, 0), (1, 1)], color="muted", width=style.CTRL, dash="dashed")
    for c0 in LEVELS:
        c.curve(level(c0), color="ink", width=style.VECTOR)
        c.label((c0 + 0.015, 0.03), f"{c0}", pos="right", size="scriptsize", halo=True)
    c.point((P, P), r=1.8)
    c.arrow((P, P), (P + 0.3 * G[0], P + 0.3 * G[1]), color="accent", label=r"\nabla\mu", pos="left")
