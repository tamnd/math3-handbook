"""A10, Chapter 9, fig:dbcx-half-plane. The infinite staircase in the half plane of Z/4.

The program follows the staircase modulo 4: y_0 = 1, and each y_q removes the error of the step before.
"""

from mhb.figlib import FULL, figure

STEPS = 4
y, error = [], 2                                           # the element 2 at (n, 0)
for q in range(STEPS):
    ys = [v for v in range(4) if (2 * v - error) % 4 == 0]
    assert ys == [1, 3]                                    # each solution is odd
    y.append(1)
    error = 2 * y[-1] % 4                                  # d_II y_q, up to the sign, and 2 = -2 in Z/4
    assert error == 2

ALT = ("Dots for the places of a half plane, with the columns n minus 5 to n plus 1 and the rows 0 to 3. The element 2 "
       "stands at the place (n, 0). A staircase of elements 1 and 2 goes from there to the upper left: arrows to the "
       "right from each 1 to a 2, and dashed arrows up from each 1 to the next 2. Three dots continue it.")
DX, DY = 2.0, 1.15


def at(p, q):
    return (p * DX, q * DY)


@figure("a10-dbcx-half-plane", size=(FULL, 2.7), alt=ALT)
def half_plane(c):
    on = {}
    for q in range(STEPS):
        on[(-q, q)] = "2"
        on[(-1 - q, q)] = "1"
    for p in range(-STEPS - 1, 2):
        for q in range(STEPS):
            if (p, q) not in on:
                c.point(at(p, q), r=1.0, color="muted")
    for (p, q), t in on.items():
        c.label(at(p, q), t, pos="center", color="accent" if t == "1" else "ink")
    for q in range(STEPS):
        a, b = at(-1 - q, q), at(-q, q)
        c.arrow((a[0] + 0.25, a[1]), (b[0] - 0.25, b[1]), color="accent", width=1.1)
        if q + 1 < STEPS:
            t = at(-1 - q, q + 1)
            c.arrow((a[0], a[1] + 0.25), (t[0], t[1] - 0.25), color="ink", width=0.8, dash="dashed")
    top = at(-STEPS, STEPS - 1)
    c.arrow((top[0], top[1] + 0.25), (top[0], top[1] + 0.75), color="ink", width=0.8, dash="dashed")
    c.label((top[0] - 0.7, top[1] + 0.6), r"\ddots", pos="center")
    c.segment((at(-STEPS - 1, 0)[0] - 0.4, -0.45), (at(1, 0)[0] + 0.4, -0.45), color="muted", width=0.7)
    for p in range(-STEPS - 1, 2):
        c.label((p * DX, -0.5), "n" if p == 0 else f"n{p:+d}", pos="below", size="scriptsize", color="muted")
    for q in range(STEPS):
        c.label((at(1, 0)[0] + 0.45, q * DY), str(q), pos="right", size="scriptsize", color="muted")
