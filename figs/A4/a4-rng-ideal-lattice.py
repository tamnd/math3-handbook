"""A4, Chapter 1, fig:rng-ideal-lattice. The ideals of Z/24 beside the divisors of 24.

Left: the eight ideals (d) of Z/24, one for each divisor d of 24, with an edge going up from (d) to (e) when (d) is a
largest ideal inside (e). The whole ring (1) is at the top and the zero ideal (24) = (0) at the bottom, and the size
24/d of each ideal is written beside it. Right: the divisors of 24 ordered by divisibility, with 1 at the bottom. The
two diagrams are the same picture turned upside down: (d) is inside (e) exactly when e divides d. The program checks
this, and that each ideal of Z/24 is the set of multiples of a divisor.
"""

from mhb.figlib import FULL, figure, style

N = 24
D = [d for d in range(1, N + 1) if N % d == 0]
IDEAL = {d: frozenset(range(0, N, d)) for d in D}
# every subset of Z/24 closed under + and under multiplication by every element is one of these
for a in range(N):
    gen = frozenset(a * b % N for b in range(N))
    assert gen in IDEAL.values()
assert all((IDEAL[d] <= IDEAL[e]) == (d % e == 0) for d in D for e in D)


def expo(d):
    a = b = 0
    while d % 2 == 0:
        d, a = d // 2, a + 1
    while d % 3 == 0:
        d, b = d // 3, b + 1
    return a, b


def spot(d, up):
    a, b = expo(d)
    return (0.8 * (b - a) + 0.6, (a + b) * (0.62 if up else -0.62))


def covers(d, e):     # e covers d in divisibility
    return e % d == 0 and e // d in (2, 3)


ALT = ("Two diagrams of eight nodes joined by edges. Left: the ideals of Z/24, from (1) at the top through (2), "
       "(3), (4), (6), (8), (12) down to (24) = (0) at the bottom, each with its number of elements beside it. "
       "Right: the divisors of 24, from 1 at the bottom to 24 at the top, in the same shape turned upside down.")


@figure("a4-rng-ideal-lattice", size=(FULL, 2.4), panels=2, alt=ALT)
def lattice(left, right):
    for c, up in [(left, False), (right, True)]:
        for d in D:
            for e in D:
                if covers(d, e):
                    c.segment(spot(d, up), spot(e, up), color="muted", width=style.CONSTR)
        for d in D:
            if up:
                c.label(spot(d, up), str(d), pos="center", size="footnotesize", halo=True)
            else:
                name = "(24) = (0)" if d == N else f"({d})"
                c.label(spot(d, up), name, pos="center", size="footnotesize", halo=True)
                c.label(spot(d, up), str(N // d), pos="right", size="tiny", color="accent", gap=27 if d == N else 12)
    left.caption = r"ideals of $\mathbb{Z}/24$, by $\subseteq$"
    right.caption = r"divisors of $24$, by $\mid$"
