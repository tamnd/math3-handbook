"""F13, Chapter 3, fig:onot-codes. Four codes as trees. The other programs f13-onot-*.py import the codes from here: a code
is the tuple of its exponents, and the order of tuples in Python is the comparison of codes.
"""

from mhb.figlib import FULL, figure


def nat(n):
    return ((),) * n


ONE = nat(1)
OMEGA = (ONE,)


def norm(a):
    return len(a) + sum(map(norm, a))


def is_code(a):
    return all(map(is_code, a)) and all(x >= y for x, y in zip(a, a[1:]))


def tex(a):
    """The code with the short forms of the chapter."""
    out, i = [], 0
    while i < len(a):
        e, n = a[i], a.count(a[i])
        if e == ():
            out.append(str(n))
        else:
            out.append((r"\omega" if e == ONE else r"\omega^{%s}" % tex(e)) + (r" \cdot %d" % n if n > 1 else ""))
        i += n
    return " + ".join(out) or "0"


def step(a, n):
    """From b + 1 to b, and from a limit a to a[n]."""
    if a[-1] == ():
        return a[:-1]
    e = a[-1]
    return a[:-1] + ((e[:-1],) * (n + 1) if e[-1] == () else (step(e, n),))


def leaves(a):
    return sum(map(leaves, a)) or 1


def places(a, x, y, dx, dy, at=()):
    """The vertices of the tree of a, as a dict from the path to a vertex to its place. The root stands at the bottom."""
    out, kids, left = {}, [], x
    for i, e in enumerate(a):
        out |= places(e, left, y + dy, dx, dy, at + (i,))
        kids.append(out[at + (i,)][0])
        left += leaves(e) * dx
    out[at] = ((kids[0] + kids[-1]) / 2 if kids else x + dx / 2, y)
    return out


def draw(c, a, x, y, dx, dy, r=1.7):
    """Draw the tree of a in a strip that begins at x, and return the places of its vertices."""
    P = places(a, x, y, dx, dy)
    assert len(P) == norm(a) + 1
    for p in P:
        if p:
            c.segment(P[p[:-1]], P[p], width=0.6)
    for p in P:
        c.point(P[p], r=r if p else r + 0.4, hollow=not p)
    return P


CODES = [nat(3), (ONE, (), ()), (nat(2), ONE), (OMEGA + ((),),)]
assert [tex(a) for a in CODES] == ["3", r"\omega + 2", r"\omega^{2} + \omega", r"\omega^{\omega + 1}"]
assert all(map(is_code, CODES)) and CODES == sorted(CODES)

HI = 1.75
ALT = ("Four trees with the root at the bottom, drawn as a small circle. The tree of 3 has three branches of"
       " one vertex. The tree of omega + 2 has three branches: the first one has two vertices, one above the"
       " other, and the others have one vertex. The tree of omega squared + omega has two branches: a vertex"
       " with two leaves, and a vertex with one leaf. The tree of omega to the power (omega + 1) has one "
       "branch: over its vertex stand a vertex with a leaf, and a leaf.")


@figure("f13-onot-codes", size=(FULL, HI), alt=ALT)
def codes(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    dx, dy = 0.62, 0.95
    for i, a in enumerate(CODES):
        mid = W * (i + 0.5) / len(CODES)
        x = mid - places(a, 0, 0, dx, dy)[()][0]
        draw(c, a, x, 0.95, dx, dy)
        c.label((mid, 0.35), tex(a), pos="center", size="small")
