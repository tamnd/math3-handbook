"""The bracketed words of Chapter 2 of F14, for the figures of that chapter: nested pairs of letters."""


def steps(w):
    """All words that one step (xy)z → x(yz) in w leads to, as in the Go package coherence."""
    if isinstance(w, str):
        return []
    u, v = w
    out = [(u[0], (u[1], v))] if not isinstance(u, str) else []
    return out + [(s, v) for s in steps(u)] + [(u, s) for s in steps(v)]


def leaves(w):
    """The letters of w from left to right."""
    return [w] if isinstance(w, str) else leaves(w[0]) + leaves(w[1])


def tex(w):
    """The word without its outer brackets, for example (ab)c."""
    return w if isinstance(w, str) else "".join(s if isinstance(s, str) else f"({tex(s)})" for s in w)


def measure(w):
    """The sum over all products in w of the number of letters of the left factor."""
    return 0 if isinstance(w, str) else len(leaves(w[0])) + measure(w[0]) + measure(w[1])


def blocks(w):
    """The sets of letters of the inner products of w, without the outer one."""
    def rec(s, outer):
        if isinstance(s, str):
            return set()
        own = set() if outer else {"".join(leaves(s))}
        return own | rec(s[0], False) | rec(s[1], False)
    return frozenset(rec(w, True))


SHORT = [(((("a", "b"), "c"), "d"), "e"), ((("a", "b"), "c"), ("d", "e")), (("a", "b"), ("c", ("d", "e"))),
         ("a", ("b", ("c", ("d", "e"))))]
LONG = [SHORT[0], ((("a", ("b", "c")), "d"), "e"), (("a", (("b", "c"), "d")), "e"), (("a", ("b", ("c", "d"))), "e"),
        ("a", (("b", ("c", "d")), "e")), ("a", ("b", (("c", "d"), "e"))), SHORT[-1]]
for route in (SHORT, LONG):
    assert all(t in steps(s) for s, t in zip(route, route[1:]))
