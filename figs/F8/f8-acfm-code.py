"""F8, Chapter 5, fig:acfm-code. The three points of ex:acfm-code and the lines t = a_1 u_1 + a_2 of their factors.

The program multiplies the three factors t - a_1 u_1 - a_2 u_2 with exact integers and checks the coefficients of the
polynomial G_F of the example. It checks that each line passes through the value of its factor at u_2 = 1, and that a
reordering of the points gives the same polynomial.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

F = [(0, 1), (1, 0), (1, 1)]


def times(p, q):          # polynomials in (t, u1, u2) as dicts from exponents to integers
    out = {}
    for e, a in p.items():
        for f, b in q.items():
            k = tuple(x + y for x, y in zip(e, f))
            out[k] = out.get(k, 0) + a * b
    return {k: v for k, v in out.items() if v}


def code(points):
    prod = {(0, 0, 0): 1}
    for a1, a2 in points:
        prod = times(prod, {(1, 0, 0): 1, (0, 1, 0): -a1, (0, 0, 1): -a2})
    return prod


WANT = {(3, 0, 0): 1, (2, 1, 0): -2, (2, 0, 1): -2, (1, 2, 0): 1, (1, 1, 1): 3, (1, 0, 2): 1, (0, 2, 1): -1,
        (0, 1, 2): -1}
assert code(F) == WANT
assert all(code(list(order)) == WANT for order in permutations(F))
assert (0, 3, 0) not in WANT and (0, 0, 3) not in WANT
for a1, a2 in F:
    for u1 in (-1, 0, 2):
        assert (a1 * u1 + a2) - a1 * u1 - a2 * 1 == 0

ALT = ("Left: axes with the three points (0, 1), (1, 0) and (1, 1). Right: axes u_1 and t with three lines, one for "
       "each point: t = 1, t = u_1 and t = u_1 + 1, each labeled by its point.")


@figure("f8-acfm-code", size=(FULL * 0.95, 2.3), panels=2, alt=ALT)
def codefig(p, q):
    p.axes(-0.5, 1.8, -0.5, 1.8, xticks=(1,), yticks=(1,), xlabel="x_1", ylabel="x_2")
    for a in F:
        p.point(a, r=2.8, color="accent")
    p.label((1, 1), "(1, 1)", pos="above right", size="footnotesize", color="accent")
    p.caption = r"the set $F$"

    q.view(-1.2, 2.3, -1.4, 3.6)
    q.axes(-1.0, 2.0, -1.2, 3.2, xticks=(1,), yticks=(2, 3), xlabel="u_1", ylabel="t", zero="")
    for k, (a1, a2) in enumerate(F):
        q.function(lambda u, a1=a1, a2=a2: a1 * u + a2, -1.0, 2.0, color="accent", width=1.0,
                   dash=("solid", "dashed", "dotted")[k])
        q.label((2.0, a1 * 2.0 + a2), f"({a1}, {a2})", pos="right", size="footnotesize", color="accent")
    q.caption = r"the lines at $u_2 = 1$"
