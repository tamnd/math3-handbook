"""T5, Chapter 10, fig:lpos-splitting. The places of F_3(t) of degree 1 and 2 and infinity in two quadratic extensions.

For a monic g of odd degree infinity is ramified. A finite place P is ramified if P divides g. Otherwise it splits
exactly if g is a square modulo P. The program finds the squares by a search.
"""

import itertools

from mhb.figlib import FULL, figure


def mod(a, b):
    """The remainder of a modulo the monic b over F_3, coefficients from degree 0 on."""
    a = [x % 3 for x in a]
    while len(a) >= len(b):
        top, s = a[-1], len(a) - len(b)
        for i, x in enumerate(b):
            a[i + s] = (a[i + s] - top * x) % 3
        a.pop()
    return tuple(a)


def kind(g, p):
    n = len(p) - 1
    r = mod(g, p)
    if not any(r):
        return "ramified"
    for a in itertools.product(range(3), repeat=n):
        square = [0] * (2 * n - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(a):
                square[i + j] += x * y
        if mod(square + [0] * max(0, n - len(square)), p) == r:
            return "split"
    return "inert"


PLACES = [((0, 1), "t"), ((1, 1), "t+1"), ((2, 1), "t+2"), ((1, 0, 1), "t^2+1"), ((2, 1, 1), "t^2+t+2"),
          ((2, 2, 1), "t^2+2t+2")]
FIELDS = [((0, 2, 0, 1), r"\sqrt{t^3-t}", 3.3), ((1, 2, 0, 1), r"\sqrt{t^3-t+1}", 0.0)]
KINDS = {g: [kind(g, p) for p, _ in PLACES] for g, _, _ in FIELDS}
assert KINDS[(0, 2, 0, 1)] == ["ramified"] * 3 + ["split"] * 3
assert KINDS[(1, 2, 0, 1)] == ["split"] * 3 + ["inert"] * 3

ALT = ("Two rows of seven places. In the upper row, for the root of t^3 - t, the places t, t+1, t+2 and infinity have one "
       "place over them with a thick line, and the three quadratic places have two places over them. In the lower row, "
       "for the root of t^3 - t + 1, the places t, t+1 and t+2 have two places over them, the quadratic places have one "
       "with an open circle, and infinity has one with a thick line.")


def draw(c, x, y, what):
    if what == "split":
        for s in (-0.35, 0.35):
            c.segment((x, y), (x + s, y + 1.4), color="accent", width=0.9)
            c.point((x + s, y + 1.4), color="accent")
    else:
        c.segment((x, y), (x, y + 1.4), color="ink", width=2.6 if what == "ramified" else 0.9)
        c.point((x, y + 1.4), color="ink", hollow=what == "inert", r=2.2 if what == "ramified" else 1.9)
    c.point((x, y), color="ink")


@figure("t5-lpos-splitting", size=(FULL, 3.1), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.6, 13.1, -0.9, 5.1)
    xs = [0.0, 1.4, 2.8, 4.7, 7.0, 9.3, 11.5]
    for g, name, y in FIELDS:
        for x, what in zip(xs, KINDS[g] + ["ramified"]):
            draw(c, x, y, what)
        c.label((-1.6, y + 1.4), name, pos="center", size="scriptsize", gap=0)
        c.label((-1.6, y), r"\mathbb{F}_3(t)", pos="center", size="scriptsize", color="muted", gap=0)
        for x, name in zip(xs, [n for _, n in PLACES] + [r"\infty"]):
            c.label((x, y - 0.5), name, pos="center", size="scriptsize", gap=0)
