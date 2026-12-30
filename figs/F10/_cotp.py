"""Helpers for the figures of F10, Chapter 9: Cohen's conditions.

A condition is a finite partial function from places to {0, 1}, stored as a dict. `extends(q, p)` says q <= p, that
is, q contains p. `compatible` says that two conditions agree on their common places. `extensions(p, E)` lists the
conditions below p whose domain lies in the domain of p together with E. `strip` draws a condition as a row of cells:
a filled cell for the value 1, an empty framed cell for the value 0, and a light cell for a place outside the domain.
"""

from __future__ import annotations

from itertools import product


def extends(q, p):
    return all(k in q and q[k] == v for k, v in p.items())


def compatible(p, q):
    return all(q[k] == v for k, v in p.items() if k in q)


def extensions(p, E):
    """All conditions q <= p with domain inside dom(p) | E."""
    free = [i for i in sorted(E) if i not in p]
    out = []
    for choice in product((None, 0, 1), repeat=len(free)):
        q = dict(p)
        for i, v in zip(free, choice):
            if v is not None:
                q[i] = v
        out.append(q)
    return out


def dense_below(p, E, S, fresh=()):
    """For each q <= p on E there is r <= q on E | fresh with S(r)."""
    return all(any(S(r) for r in extensions(q, set(E) | set(fresh))) for q in extensions(p, E))


def strip(c, x, y, cond, places, w=0.32, h=0.32, mark=None, digits=True):
    """Draw cond on the given places as cells of width w from (x, y), the lower left corner. Cells in `mark` get an
    accent frame. With digits, a cell in the domain shows its value."""
    for k, i in enumerate(places):
        x0, x1 = x + k * w, x + (k + 1) * w
        box = [(x0, y), (x1, y), (x1, y + h), (x0, y + h)]
        if i in cond and cond[i] == 1:
            c.polygon(box, fill="accent", color="ink", width=0.5)
        elif i in cond:
            c.polygon(box, fill="white", color="ink", width=0.5)
        else:
            c.polygon(box, fill="light", color="muted", width=0.4)
        if mark and i in mark:
            c.polygon(box, color="accent", width=1.6)
        if digits and i in cond:
            c.label((x0 + w / 2, y + h / 2), str(cond[i]), pos="center", size="tiny",
                    color="white" if cond[i] == 1 else "ink")
