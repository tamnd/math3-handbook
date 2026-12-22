"""N9, Chapter 10, fig:pcs-godunov. The Godunov scheme and the scheme U - (k/h) U (U - U_left) for Burgers' equation.

h = 1/20, k = h/2, t = 2. The program asserts that the Godunov front is within two cells of the exact shock, that the
second scheme does not move the jump from 1 to 0, and that it moves the jump from 1.2 to 0.4 with the speed 0.69 and not
0.8.
"""

from mhb.figlib import FULL, figure

H, MU, STEPS, N0, N1 = 0.05, 0.5, 80, 20, 100        # the cells are [jH, (j + 1)H] for -N0 <= j < N1
XS = [(j + 0.5) * H for j in range(-N0, N1)]


def flux(a, b):
    return max(max(a, 0) ** 2 / 2, min(b, 0) ** 2 / 2)


def godunov(u, j):
    r = u[min(j + 1, len(u) - 1)]
    return u[j] - MU * (flux(u[j], r) - flux(u[max(j - 1, 0)], u[j]))


def wrong(u, j):
    return u[j] - MU * u[j] * (u[j] - u[max(j - 1, 0)])


def run(rule, a, b, steps=STEPS):
    u = [a if x < 0 else b for x in XS]
    for _ in range(steps):
        u = [rule(u, j) for j in range(len(u))]
    return u


def front(u, a, b):
    """The place of a sharp jump from a to b with the same amount."""
    return -N0 * H + sum(v - b for v in u) * H / (a - b)


assert abs(H * MU * STEPS - 2) < 1e-12
CASES = {(1.0, 0.0): (1.0, 0.0), (1.2, 0.4): (1.6, 1.36)}
RES = {}
speed = (front(run(wrong, 1.2, 0.4, 160), 1.2, 0.4) - front(run(wrong, 1.2, 0.4, 80), 1.2, 0.4)) / (80 * H * MU)
assert abs(speed - 0.692) < 0.001                  # after the first steps, when the front has its shape
for (a, b), (exact, other) in CASES.items():
    good, bad = run(godunov, a, b), run(wrong, a, b)
    assert abs((a + b) / 2 * 2 - exact) < 1e-12
    assert abs(front(good, a, b) - exact) < 1e-9
    assert all(abs(v - (a if x < exact else b)) < 0.05 * (a - b) for x, v in zip(XS, good) if abs(x - exact) > 0.1)
    assert abs(front(bad, a, b) - other) < 0.001
    RES[a, b] = exact, good, bad

ALT = ("Two panels with a step at the time 2 as a line, and computed values as dots. (a) The full dots follow the step from 1 "
       "to 0 at x = 1. The open dots still have their step at x = 0. (b) The full dots follow the step from 1.2 to 0.4 at "
       "x = 1.6. The open dots have their step near x = 1.4.")


@figure("n9-pcs-godunov", size=(FULL * 0.95, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def draw(left, right):
    for c, (a, b), lo, hi, ticks in ((left, (1.0, 0.0), -0.5, 1.5, [0, 1]), (right, (1.2, 0.4), 0.7, 2.1, [1, 1.6])):
        exact, good, bad = RES[a, b]
        c.axes(lo, hi, 0, 1.3, xlabel="x", ylabel="u", xticks=ticks, yticks=[1] if a == 1 else [0.4, 1.2], over=0.07,
               origin=(lo, 0), zero="")
        c.path([(lo, a), (exact, a), (exact, b), (hi, b)], color="ink", width=0.7)
        for x, v, w in zip(XS, good, bad):
            if lo < x < hi:
                c.point((x, w), color="series2", hollow=True, r=1.7)
                c.point((x, v), color="series1", r=1.2)
