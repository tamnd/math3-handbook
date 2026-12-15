"""N2, Chapter 15, fig:sg-continuity-equation.

The balance of mass for a small box, seen from above: the rectangle [0, 2] x [0, 1.2] stands for the box with the
sides Delta x = 2 and Delta y = 1.2 (Delta z points to the eye). Grey arrows inside show a flow from left to right
whose mass flux rho u_1 grows with x, as the sample g(x) = 0.5 + 0.25 x, at 0.6 times g; the coloured arrows on the
left and the right faces have the lengths g(0) and g(2), and carry the labels rho u_1 at x and at x + Delta x. A
brace marks Delta x and a double arrow marks Delta y.

The method: plain drawing in the plane. The program checks that the outflow g(2) is larger than the inflow g(0), and
that their difference over Delta x is g' = 0.25, the derivative that enters the divergence.
"""

from mhb.figlib import figure

W, H = 2.0, 1.2


def g(x):
    return 0.5 + 0.25 * x


assert g(W) > g(0) and abs((g(W) - g(0)) / W - 0.25) < 1e-12
ALT = ("A rectangle seen from above stands for a small box. Grey arrows of a flow run from left to right and grow "
       "longer to the right. A coloured arrow enters the left side, labelled rho u1 at x, and a longer coloured "
       "arrow leaves the right side, labelled rho u1 at x plus Delta x. A brace and a double arrow mark the sides "
       "Delta x and Delta y.")


@figure("n2-continuity-equation", size=(3.6, 1.9), alt=ALT)
def continuity(c):
    c.region([(0, 0), (W, 0), (W, H), (0, H)], color="accent", k=0.88)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], color="ink", width=1.1)
    for x in (0.35, 0.85, 1.35):
        for y in (0.25, 0.95):
            c.arrow((x - 0.3 * g(x), y), (x + 0.3 * g(x), y), color="muted", width=0.6)
    y = H / 2
    c.arrow((-g(0), y), (0, y), color="accent", width=1.3)
    c.arrow((W, y), (W + g(W), y), color="accent", width=1.3)
    c.label((-g(0) / 2, y), r"\rho u_1(x)", pos="above", color="accent")
    c.label((W + g(W) / 2, y), r"\rho u_1(x + \Delta x)", pos="above", color="accent")
    c.brace((W, -0.08), (0, -0.08), r"\Delta x")
    c.arrow((W - 0.15, 0.03), (W - 0.15, H - 0.03), color="ink", width=0.5, both=True)
    c.label((W - 0.15, 0.6), r"\Delta y", pos="left")
    c.point((0, y), r=1.2)
    c.point((W, y), r=1.2)
