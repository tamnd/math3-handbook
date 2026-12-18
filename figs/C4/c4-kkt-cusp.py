"""C4, Chapter 3, fig:kkt-cusp. The cusp 0 <= y <= x^3, where the linearized cone is larger than the tangent cone.

The constraints are g_1 = -y <= 0 and g_2 = y - x^3 <= 0. At the origin both are active, with the gradients (0, -1)
and (0, 1). The program checks the gradients by central differences, checks that the feasible set lies in x >= 0,
and checks that -grad f = (-1, 0) for f(x, y) = x is not a combination of the two gradients, since it has a nonzero
first entry and both gradients have the first entry 0."""

from mhb.figlib import HALF, figure


def g1(x, y):
    return -y


def g2(x, y):
    return y - x ** 3


def grad(g, p, h=1e-6):
    return ((g(p[0] + h, p[1]) - g(p[0] - h, p[1])) / (2 * h), (g(p[0], p[1] + h) - g(p[0], p[1] - h)) / (2 * h))


G1, G2 = grad(g1, (0, 0)), grad(g2, (0, 0))
assert max(abs(G1[0]), abs(G1[1] + 1)) < 1e-9 and max(abs(G2[0]), abs(G2[1] - 1)) < 1e-9
for i in range(-40, 41):                      # a point (x, y) with 0 <= y <= x^3 has x >= 0
    x = i / 20
    assert (x ** 3 >= 0) == (x >= 0)
assert G1[0] == 0 or abs(G1[0]) < 1e-9
X1 = 1.3
N = 80
REGION = [(X1 * k / N, (X1 * k / N) ** 3) for k in range(N + 1)] + [(X1, 0)]

ALT = ("A thin tinted region in the right half-plane between the x-axis and the curve y = x cubed, which starts flat "
       "at the origin and rises to the right. From the origin two arrows point straight down and straight up, the "
       "gradients of the two constraints. A third arrow in the accent colour points to the left along the x-axis, the "
       "vector minus the gradient of f.")


@figure("c4-kkt-cusp", size=(HALF, 2.4), alt=ALT)
def cusp(c):
    c.view(-1.5, 1.6, -1.4, 2.3)
    c.axes(-1.4, 1.5, -1.3, 2.2, xlabel="x", ylabel="y", xticks=[], yticks=[])
    c.region(REGION, color="accent", k=0.75, edge="ink")
    c.function(lambda x: x ** 3, 0, X1, color="ink", width=0.8)
    c.arrow((0, 0), (0, -1), label="\\nabla g_1", pos="right")
    c.arrow((0, 0), (0, 1), label="\\nabla g_2", pos="left")
    c.arrow((0, 0), (-1, 0), color="accent", label="-\\nabla f", pos="above")
    c.label((1.25, 1.95), "y = x^3", pos="left", size="footnotesize")
