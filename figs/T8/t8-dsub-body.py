"""T8, Chapter 9, fig:dsub-body. The bodies |x_1| <= Q, |√2 x_1 - x_2| <= 1/Q for Q = 3, 8, 20.

Each body is drawn in the coordinates u_1 = x_1/Q, u_2 = Q(√2 x_1 - x_2), where it is the square |u| <= 1 of area 4,
and the integer points move. The program finds the first minimum of each body by a search and checks 2/3 at (2, 3),
5/8 at (5, 7) and 3/5 at (12, 17).
"""

from math import sqrt

from mhb.figlib import figure

S2 = sqrt(2)
CASES = [(3, (2, 3), 2 / 3), (8, (5, 7), 5 / 8), (20, (12, 17), 3 / 5)]
WIN = 1.45


def image(x, q):
    return (x[0] / q, q * (S2 * x[0] - x[1]))


def norm(x, q):
    u = image(x, q)
    return max(abs(u[0]), abs(u[1]))


DATA = []
for q, v, lam in CASES:
    pts = []
    best = None
    for x1 in range(-2 * q, 2 * q + 1):
        for x2 in range(round(S2 * x1) - 2, round(S2 * x1) + 3):
            if (x1, x2) == (0, 0):
                continue
            n = norm((x1, x2), q)
            if best is None or n < best[0] - 1e-12:
                best = (n, (x1, x2))
            u = image((x1, x2), q)
            if max(abs(u[0]), abs(u[1])) <= WIN:
                pts.append(u)
    assert abs(best[0] - lam) < 1e-12 and best[1] in (v, (-v[0], -v[1])), (q, best)
    assert abs(norm(v, q) - lam) < 1e-12
    DATA.append((q, v, lam, pts))
assert all(abs((1 / q) * (-q) + 1) < 1e-12 for q, _, _ in CASES)  # the map x -> u has determinant -1

ALT = ("Three panels for Q = 3, 8 and 20. Each shows the square from -1 to 1 in the coordinates x_1/Q and "
       "Q(sqrt2 x_1 - x_2), the images of the integer points as dots, and a smaller dashed square through the point "
       "that attains the first minimum: (2, 3) at 2/3, (5, 7) at 5/8 and (12, 17) at 3/5. From panel to panel the dots "
       "move while the square stays.")


@figure("t8-dsub-body", size=(5.3, 2.0), panels=3, alt=ALT)
def plot(a, b, d):
    for c, (q, v, lam, pts) in zip((a, b, d), DATA):
        c.view(-WIN - 0.05, WIN + 0.05, -WIN - 0.05, WIN + 0.05)
        c.caption = f"$Q = {q}$"
        c.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="accent", width=1.0, fill=None)
        c.polygon([(-lam, -lam), (lam, -lam), (lam, lam), (-lam, lam)], color="accent", width=0.6, dash="dashed")
        c.segment((-WIN, 0), (WIN, 0), color="light", width=0.4)
        c.segment((0, -WIN), (0, WIN), color="light", width=0.4)
        c.scatter(pts, color="ink", r=1.2)
        u = image(v, q)
        c.point(u, color="accent", r=1.8)
        c.point((-u[0], -u[1]), color="accent", r=1.8)
        c.label(u, f"({v[0]}, {v[1]})", pos="below" if u[1] < 0 else "above", size="footnotesize", halo=True)
