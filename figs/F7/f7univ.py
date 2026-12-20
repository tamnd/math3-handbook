"""Helpers for the figures of F7, Chapter 10: imax, the universe of a small Lean type, and the value of a level.

A type is a tuple: ("sort", n) for Sort n, ("const", c) for a constant type, ("var", x) for a variable whose type
is a sort, ("prop", s) for a proposition such as n = n or Nonempty α, and ("pi", x, A, B) for the Π-type. The
universe of a type is the level n with the type in Sort n, computed by the rule of def:univ-imax.
"""

CONST = {"Nat": 1, "Bool": 1}


def imax(a, b):
    return 0 if b == 0 else max(a, b)


def univ(t, ctx=None):
    """The level n with t : Sort n."""
    ctx = ctx or {}
    k = t[0]
    if k == "sort":
        return t[1] + 1
    if k == "const":
        return CONST[t[1]]
    if k == "var":
        s = ctx[t[1]]
        assert s[0] == "sort"
        return s[1]
    if k == "prop":
        return 0
    if k == "pi":
        _, x, a, b = t
        return imax(univ(a, ctx), univ(b, {**ctx, x: a}))
    raise ValueError(t)


def arrow(a, b):
    return ("pi", "_", a, b)


PROP, TYPE, TYPE1 = ("sort", 0), ("sort", 1), ("sort", 2)
NAT = ("const", "Nat")


def value(l, rho):
    """The value of a level: an int, a variable name, ("succ", l), ("max", l, m) or ("imax", l, m)."""
    if isinstance(l, int):
        return l
    if isinstance(l, str):
        return rho[l]
    if l[0] == "succ":
        return value(l[1], rho) + 1
    a, b = value(l[1], rho), value(l[2], rho)
    return max(a, b) if l[0] == "max" else imax(a, b)
