"""F7, Chapter 12, fig:lkern-expr. The kernel expression of fun (f : N → N) (x : N) => f (f x) as a tree.

TERM is the term with named variables, as nested tuples: ("lam", name, type, body), ("pi", type, body) for an arrow,
("app", fun, arg), ("const", name) and ("var", name). The function expr turns it into the constructors of Lean.Expr of
Section 12.2, replacing each variable by its de Bruijn index, the number of binders between it and its own binder.
The program checks that the result is the tree that Section 12.2 describes, with the two occurrences of f as
bvar 1 and the one of x as bvar 0. Each bound variable is drawn in the colour of its binder, with its name below.
"""

from mhb.figlib import FULL, figure

TERM = ("lam", "f", ("pi", ("const", "N"), ("const", "N")),
        ("lam", "x", ("const", "N"), ("app", ("var", "f"), ("app", ("var", "f"), ("var", "x")))))


def expr(t, env=()):
    """The tree of constructors: (text, [(edge label, child)], binder path or None)."""
    if t[0] == "lam":
        return (f"lam {t[1]}", [("type", expr(t[2], env)), ("body", expr(t[3], env + (t[1],)))])
    if t[0] == "pi":
        return ("forallE", [("type", expr(t[1], env)), ("body", expr(t[2], env + ("_",)))])
    if t[0] == "app":
        return ("app", [("fn", expr(t[1], env)), ("arg", expr(t[2], env))])
    if t[0] == "const":
        return (f"const {t[1]}", [])
    return (f"bvar {len(env) - 1 - env.index(t[1])}", [])


def show(e):
    s, kids = e
    return s if not kids else f"({s} " + " ".join(show(k) for _, k in kids) + ")"


TREE = expr(TERM)
assert show(TREE) == ("(lam f (forallE const N const N) "
                      "(lam x const N (app bvar 1 (app bvar 1 bvar 0))))"), show(TREE)

# the places of the nodes, by path of edge labels
DY = 0.5
POS = {(): (2.3, 2.15), ("type",): (1.05, 2.15 - DY), ("type", "type"): (0.5, 2.15 - 2 * DY),
       ("type", "body"): (1.5, 2.15 - 2 * DY), ("body",): (3.05, 2.15 - DY), ("body", "type"): (2.35, 2.15 - 2 * DY),
       ("body", "body"): (3.6, 2.15 - 2 * DY), ("body", "body", "fn"): (3.05, 2.15 - 3 * DY),
       ("body", "body", "arg"): (4.15, 2.15 - 3 * DY), ("body", "body", "arg", "fn"): (3.65, 2.15 - 4 * DY),
       ("body", "body", "arg", "arg"): (4.65, 2.15 - 4 * DY)}
BCOL = {(): "series2", ("body",): "series1"}
BINDS = {("body", "body", "fn"): (), ("body", "body", "arg", "fn"): (), ("body", "body", "arg", "arg"): ("body",)}
H = 2.55
BH = 0.24
ALT = ("A tree of the constructors of a kernel expression. The root is lam f; its type is a forallE node with two "
       "const N leaves, and its body is lam x, whose type is const N and whose body is an application. The application "
       "has bvar 1 as its function and as argument a second application of bvar 1 to bvar 0. The two bvar 1 nodes "
       "have the colour of lam f and are marked bound by f; the bvar 0 node has the colour of lam x and is marked bound "
       "by x.")


def nodes(e, path=()):
    yield path, e
    for lab, k in e[1]:
        yield from nodes(k, path + (lab,))


def half(s):
    return 0.03 * len(s) + 0.08


@figure("f7-lkern-expr", size=(FULL, H), alt=ALT)
def tree(c):
    c.view(0, FULL, -0.2, H - 0.2)
    found = dict(nodes(TREE))
    assert set(found) == set(POS), set(found) ^ set(POS)
    assert {p: found[p][0] for p in BINDS} == {p: s for p, s in [(("body", "body", "fn"), "bvar 1"),
                                                                 (("body", "body", "arg", "fn"), "bvar 1"),
                                                                 (("body", "body", "arg", "arg"), "bvar 0")]}
    for path, (s, kids) in found.items():
        x, y = POS[path]
        for lab, _ in kids:
            q = POS[path + (lab,)]
            c.segment((x, y - BH / 2), (q[0], q[1] + BH / 2), color="muted", width=0.4)
            mx, my = (x + q[0]) / 2, (y - BH / 2 + q[1] + BH / 2) / 2
            c.text((mx, my), lab, pos="above left" if q[0] < x else "above right", size="tiny", color="muted")
    for path, (s, _) in found.items():
        x, y = POS[path]
        w = half(s)
        color = BCOL.get(path, BCOL.get(BINDS.get(path), "ink"))
        c.rounded_rect(x - w, y - BH / 2, x + w, y + BH / 2, 0.05, color=color, width=0.5, fill="white")
        c.text((x, y), s, size="scriptsize", color=color)
    for path, target in BINDS.items():
        x, y = POS[path]
        c.text((x, y - BH / 2 - 0.09), f"bound by {found[target][0][4:]}", size="tiny", color=BCOL[target])
