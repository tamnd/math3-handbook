"""Shared parts of the figures of D7, Chapter 6: subsets as strings of digits, their places in levels, and rows of
points for the members of a family."""

from itertools import combinations


def level(n, k):
    """The k-subsets of [n] as tuples in the order of a dictionary."""
    return list(combinations(range(1, n + 1), k))


def colex(n, k):
    """The k-subsets of [n] as tuples in colex order."""
    return sorted(level(n, k), key=lambda s: sum(1 << x for x in s))


def name(s):
    return "".join(map(str, s)) if s else r"\emptyset"


def places(order, dx=1.0, dy=1.0):
    """The place of each set: order[k] lists the sets of size k from left to right, and each level is centered."""
    out = {}
    for k, row in enumerate(order):
        for i, s in enumerate(row):
            out[tuple(s)] = ((i - (len(row) - 1) / 2) * dx, k * dy)
    return out


def covers(sets):
    """The pairs of sets where the second has one element more."""
    return [(a, b) for a in sets for b in sets if len(b) == len(a) + 1 and set(a) <= set(b)]


def box(c, p, s, w, h, marked=False, size="footnotesize"):
    """A set in a box of half width w and half height h, on top of the lines that were drawn before."""
    x, y = p
    c.rounded_rect(x - w, y - h, x + w, y + h, min(w, h) * 0.5, fill="accent!28" if marked else "white",
                   color="accent" if marked else "muted", width=0.9 if marked else 0.5)
    c.label(p, name(s), pos="center", size=size)


def row(c, s, n, x, y, dx, color="ink", r=2.0):
    """One set as a row of n places from (x, y) to the right: filled points for the elements, small ones else."""
    for i in range(1, n + 1):
        p = (x + (i - 1) * dx, y)
        if i in s:
            c.point(p, r=r, color=color)
        else:
            c.point(p, r=0.6, color="muted")
