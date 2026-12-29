"""Helpers for the figures of F10, Chapter 11: combinators, the graph model and the parity program.

A term is "k", "s", a variable name (any other string) or a pair (f, x) for the application f x. `step` does one step
of normal-order reduction: it contracts the head redex k x y or s x y z when there is one, and otherwise it reduces the
first argument that has a redex. `trace` lists the terms of a reduction and the rule of each step.

For the graph model, `cp` is the Cantor code of a pair, `unpair` inverts it, `finite(n)` is the finite set whose
members are the places of the binary digits 1 of n, and `apply(a, b)` is {m : cp(n, m) in a, finite(n) inside b}.
"""

from __future__ import annotations

from math import isqrt


# ---------------------------------------------------------------------------------------------- combinators
def ap(*ts):
    t = ts[0]
    for u in ts[1:]:
        t = (t, u)
    return t


def spine(t):
    args = []
    while isinstance(t, tuple):
        args.append(t[1])
        t = t[0]
    return t, args[::-1]


def rebuild(h, args):
    return ap(h, *args) if args else h


def step(t):
    """One normal-order step: (new term, rule) or None for a normal form."""
    h, args = spine(t)
    if h == "k" and len(args) >= 2:
        return rebuild(args[0], args[2:]), "k"
    if h == "s" and len(args) >= 3:
        x, y, z = args[:3]
        return rebuild(ap(x, z, ap(y, z)), args[3:]), "s"
    for i, u in enumerate(args):
        r = step(u)
        if r is not None:
            new = list(args)
            new[i] = r[0]
            return rebuild(h, new), r[1]
    return None


def trace(t, limit=100):
    out = [(t, None)]
    for _ in range(limit):
        r = step(t)
        if r is None:
            return out
        t = r[0]
        out.append(r)
    raise ValueError("no normal form within the limit")


def tex(t, top=True):
    """The term in TeX, with application to the left and the fewest brackets."""
    if isinstance(t, str):
        return "\\mathsf{" + t + "}" if t in ("k", "s", "i") else t
    f, x = t
    left = tex(f, top=True)
    right = tex(x, top=False)
    if isinstance(x, tuple):
        right = "(" + right + ")"
    return left + "\\," + right


# ---------------------------------------------------------------------------------------------- graph model
def cp(m, n):
    return (m + n) * (m + n + 1) // 2 + n


def unpair(c):
    w = (isqrt(8 * c + 1) - 1) // 2
    n = c - w * (w + 1) // 2
    return w - n, n


def finite(n):
    return frozenset(i for i in range(n.bit_length()) if n >> i & 1)


def code(e):
    return sum(1 << i for i in e)


def apply(a, b):
    out = set()
    for c in a:
        n, m = unpair(c)
        if finite(n) <= b:
            out.add(m)
    return frozenset(out)


for _c in range(2000):
    assert cp(*unpair(_c)) == _c
for _n in range(64):
    assert code(finite(_n)) == _n
