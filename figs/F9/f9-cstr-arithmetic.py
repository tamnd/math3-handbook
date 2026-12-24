"""F9, Chapter 2, fig:cstr-arithmetic. The sets of natural numbers in the stages omega, omega + 1 and omega + 2."""

from mhb.figlib import FULL, figure, tint

BOXES = [(0.0, 0.0, 9.9, 3.5), (0.3, 0.3, 7.5, 2.85), (0.6, 0.6, 3.6, 2.2)]      # L_(omega+2), L_(omega+1), L_omega
SETS = {                                                    # the set, its position, and the box in which it is new
    r"\emptyset": (1.0, 1.55, 2),
    r"\{0, 2, 5\}": (1.0, 1.0, 2),
    r"\text{the even numbers}": (4.0, 1.9, 1),
    r"\text{the primes}": (4.0, 1.3, 1),
    r"\mathrm{Tr}": (8.1, 1.6, 0),
}


def inside(p, b):
    return b[0] < p[0] < b[2] and b[1] < p[1] < b[3]


assert all(inside(b[:2], a) and inside(b[2:], a) for a, b in zip(BOXES, BOXES[1:]))
assert all([k for k, b in enumerate(BOXES) if inside((x, y), b)][-1] == home for x, y, home in SETS.values())

ALT = ("Three nested frames. The inner frame, the subsets of omega in L_omega, holds the finite sets, with the empty set "
       "and {0, 2, 5} as dots. The middle frame, for L_(omega+1), holds the arithmetical sets, with the even numbers and "
       "the primes. The outer frame, for L_(omega+2), holds the dot Tr outside the middle frame.")


@figure("f9-cstr-arithmetic", size=(FULL * 0.95, 1.95), alt=ALT)
def arithmetic(c):
    fills = [None, tint("accent", 0.93), tint("accent", 0.84)]
    for b, fill in zip(BOXES, fills):
        c.rounded_rect(*b, 0.2, color="ink", width=0.7, fill=fill)
    c.label((0.6, 2.2), r"L_\omega:\ \text{finite}", pos="below right", size="footnotesize", gap=4)
    c.label((0.3, 2.85), r"L_{\omega + 1}:\ \text{arithmetical}", pos="below right", size="footnotesize", gap=4)
    c.label((0.0, 3.5), r"L_{\omega + 2}", pos="below right", size="footnotesize", gap=4)
    for name, (x, y, home) in SETS.items():
        hot = home == 0
        c.point((x, y), r=2.1, color="accent" if hot else "ink")
        c.label((x, y), name, pos="right", size="footnotesize", gap=5, color="accent" if hot else "ink")
    c.label((10.0, 1.75), r"\cdots", pos="right", size="footnotesize", color="muted")
