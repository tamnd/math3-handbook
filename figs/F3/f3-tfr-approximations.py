"""F3, Chapter 4, fig:tfr-approximations. The approximations g_3, g_omega and g_(omega+2) to a function F defined by
transfinite recursion. Each approximation is a function on an ordinal, and two approximations agree where both are
defined, so each row holds the dots of the rows above it at the same places. F is the union of all the
approximations.

The program models an ordinal below omega * 2 as a pair (k, n), for omega * k + n, takes the domain of each
approximation as the set of the ordinals below its index, and checks that the domains are nested.
"""

from mhb.figlib import FULL, figure, tint

N = 9


def x(o):
    k, n = o
    return 3.6 * k + 3.6 * (1 - 0.72 ** n) if k == 0 else 3.6 + 1.0 * n


def below(o):
    k, n = o
    if k == 0:
        return [(0, m) for m in range(n)]
    return [(0, m) for m in range(N)] + [(1, m) for m in range(n)]


ROWS = [("g_3", (0, 3)), (r"g_\omega", (1, 0)), (r"g_{\omega + 2}", (1, 2))]
DOMS = [set(below(o)) for _, o in ROWS]
assert DOMS[0] < DOMS[1] < DOMS[2]
assert all(x(o) < x(p) for o, p in zip(below((1, 3)), below((1, 3))[1:]))

ALT = ("Four rows of dots over a common scale. Row g_3 has dots at 0, 1 and 2. Row g_omega has dots at all the "
       "naturals, crowding toward the place of omega. Row g_(omega+2) adds dots at omega and omega + 1. The last row, "
       "F, in the accent colour, has all of these dots and goes on to the right. Light vertical lines join the dots "
       "at the same place in different rows: the approximations agree where both are defined.")


@figure("f3-tfr-approximations", size=(FULL * 0.85, 1.9), alt=ALT)
def approximations(c):
    allpts = below((1, 4))
    for o in allpts:
        c.path([(x(o), 0.2), (x(o), -3 * 0.55 - 0.1)], color="light", width=0.4)
    for r, (name, o) in enumerate(ROWS + [("F", (1, 4))]):
        y = -r * 0.55
        last = r == 3
        col = "accent" if last else "ink"
        c.label((-0.3, y), name, pos="left", color=col)
        c.path([(0.0, y), (x(o) - 0.1 if not last else x(o) + 0.3, y)], color=col, width=0.5)
        for p in below(o):
            c.point((x(p), y), color=col, r=1.5 if p[1] < 6 or p[0] == 1 else 1.0)
        if last:
            c.text((x(o) + 0.75, y), r"$\cdots$")
    c.label((x((0, 0)), 0.25), "0", pos="above", size="footnotesize")
    c.label((x((1, 0)), 0.25), r"\omega", pos="above", size="footnotesize")
    c.label((x((1, 1)), 0.25), r"\omega + 1", pos="above", size="footnotesize")
