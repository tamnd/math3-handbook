"""N10, Chapter 1, fig:orb-cobweb. Cobweb diagrams of the logistic map at an attracting and at a repelling fixed
point.

(a) mu = 2.8 from x_0 = 0.15: the fixed point p = 1 - 1/mu = 9/14 has f'(p) = 2 - mu = -0.8, and the path spirals in.
(b) mu = 3.3 from x_0 = 0.69: the fixed point p = 23/33 has f'(p) = -1.3, and the path spirals out, towards the
2-cycle. The program checks the fixed points, the derivatives, that the distances to p shrink in (a) and grow in (b)
over the steps drawn.
"""

from n10kit import cobweb_points, draw_graph, graph_square, logistic

from mhb.figlib import FULL, figure, style

CASES = [(2.8, 0.15, 14), (3.3, 0.69, 9)]
for mu, x0, n in CASES:
    p = 1 - 1 / mu
    f = logistic(mu)
    assert abs(f(p) - p) < 1e-15
    assert abs(mu * (1 - 2 * p) - (2 - mu)) < 1e-12
PTS = {mu: cobweb_points(logistic(mu), x0, n) for mu, x0, n in CASES}
D_A = [abs(y - (1 - 1 / 2.8)) for _, y in PTS[2.8][2::2]]
assert all(b < a for a, b in zip(D_A[2:], D_A[3:]))
D_B = [abs(y - (1 - 1 / 3.3)) for _, y in PTS[3.3][2::2]]
assert all(b > a for a, b in zip(D_B, D_B[1:]))

ALT = ("Two square graphs of a hump-shaped parabola over [0, 1] with the dashed diagonal. Left: a staircase path "
       "starts low and winds inwards around the crossing of the parabola and the diagonal, in a closing square "
       "spiral. Right: a path starts close to the crossing and winds outwards in a growing square spiral.")


@figure("n10-orb-cobweb", size=(FULL, 2.45), panels=2, share=False, alt=ALT)
def cobweb(a, b):
    for c, (mu, x0, n), cap in zip((a, b), CASES, (r"attracting, $\mu = 2.8$", r"repelling, $\mu = 3.3$")):
        graph_square(c, 0, 1, ticks=[0.5, 1])
        draw_graph(c, logistic(mu), 0, 1)
        c.path(PTS[mu], color="accent", width=style.VECTOR)
        p = 1 - 1 / mu
        c.point((p, p), r=1.6)
        c.label((p + 0.09, p - 0.02), "p", pos="center", halo=True)
        c.caption = cap
