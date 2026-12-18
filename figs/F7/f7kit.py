"""Shared code for the figures of F7 (no figure here): the untyped λ-calculus of Chapter 1.

The functions follow the Go package examples/F7/ulc: a parser for named terms, the translation to de Bruijn indices
and back, substitution and β on indices, the redexes of a term in the order of the text, normal order and applicative
order, the reduction graph found by a search in breadth, and the complete development M*. The figures compute what they
draw with these functions, and check it against the traces that the tests of the Go package print.

A term with indices is a tuple: ("var", i, hint), ("free", x), ("lam", body, hint) or ("app", fun, arg).
"""

import math

COMBINATORS = {
    "I": "λx.x",
    "K": "λx.λy.x",
    "S": "λx.λy.λz.xz(yz)",
    "B": "λx.λy.λz.x(yz)",
    "ω": "λx.xx",
    "Ω": "(λx.xx)(λx.xx)",
    "Y": "λf.(λx.f(xx))(λx.f(xx))",
}


# ---------------------------------------------------------------------------------------------- named terms
class _Parser:
    def __init__(self, s):
        self.s, self.i = s, 0

    def space(self):
        while self.i < len(self.s) and self.s[self.i].isspace():
            self.i += 1

    def term(self):
        m = None
        while True:
            self.space()
            if self.i >= len(self.s) or self.s[self.i] == ")":
                break
            lam = self.s[self.i] in "λ\\"
            a = self.lam() if lam else self.atom()
            m = a if m is None else ("app", m, a)
            if lam:
                break
        assert m is not None, f"missing term at {self.i} in {self.s}"
        return m

    def name(self):
        c = self.s[self.i] if self.i < len(self.s) else ""
        if not ("a" <= c <= "z"):
            return None
        j = self.i + 1
        while j < len(self.s) and (self.s[j].isdigit() or self.s[j] == "'"):
            j += 1
        x, self.i = self.s[self.i:j], j
        return x

    def lam(self):
        self.i += 1
        xs = []
        while True:
            self.space()
            if self.s[self.i] == ".":
                self.i += 1
                break
            x = self.name()
            assert x, f"expected a variable at {self.i} in {self.s}"
            xs.append(x)
        m = self.term()
        for x in reversed(xs):
            m = ("lam", x, m)
        return m

    def atom(self):
        c = self.s[self.i]
        if c == "(":
            self.i += 1
            m = self.term()
            assert self.s[self.i] == ")", self.s
            self.i += 1
            return m
        if c.isupper() or c in "ωΩ":
            self.i += 1
            return parse_named(COMBINATORS[c])
        x = self.name()
        assert x, f"unexpected {c!r} in {self.s}"
        return ("var", x)


def parse_named(src):
    """A named term: ("var", x), ("lam", x, body) or ("app", fun, arg)."""
    p = _Parser(src)
    m = p.term()
    assert p.i == len(src), src
    return m


def show_named(m):
    """The named term with the fewest brackets, as the Go package prints it: xy(λz.z), (λx.xx)(λx.xx)."""
    if m[0] == "var":
        return m[1]
    if m[0] == "lam":
        return f"λ{m[1]}.{show_named(m[2])}"
    f, a = show_named(m[1]), show_named(m[2])
    if m[1][0] == "lam":
        f = f"({f})"
    if m[2][0] != "var":
        a = f"({a})"
    return f + a


# ---------------------------------------------------------------------------------------------- indices
def to_index(m, env=()):
    if m[0] == "var":
        for k, x in enumerate(reversed(env)):
            if x == m[1]:
                return ("var", k, x)
        return ("free", m[1])
    if m[0] == "lam":
        return ("lam", to_index(m[2], env + (m[1],)), m[1])
    return ("app", to_index(m[1], env), to_index(m[2], env))


def parse(src):
    """The term with indices of a named term."""
    return to_index(parse_named(src))


def _outside(m, d, env):
    out = set()

    def walk(m, d):
        if m[0] == "var":
            k = m[1] - d - 1
            if 0 <= k < len(env):
                out.add(env[len(env) - 1 - k])
        elif m[0] == "free":
            out.add(m[1])
        elif m[0] == "lam":
            walk(m[1], d + 1)
        else:
            walk(m[1], d)
            walk(m[2], d)

    walk(m, d)
    return out


def to_named(m, env=()):
    """Back to names: each λ keeps its hint, with primes added while the name is used by the body for another
    variable."""
    if m[0] == "var":
        return ("var", env[len(env) - 1 - m[1]])
    if m[0] == "free":
        return ("var", m[1])
    if m[0] == "lam":
        x = m[2] or "x"
        used = _outside(m[1], 0, env)
        while x in used:
            x += "'"
        return ("lam", x, to_named(m[1], env + (x,)))
    return ("app", to_named(m[1], env), to_named(m[2], env))


def show(m):
    """A term with indices, printed with names."""
    return show_named(to_named(m))


def show_index(m):
    """A term with indices, printed as λ.0 (λ.0 1) z."""
    if m[0] == "var":
        return str(m[1])
    if m[0] == "free":
        return m[1]
    if m[0] == "lam":
        return "λ." + show_index(m[1])
    f, a = show_index(m[1]), show_index(m[2])
    if m[1][0] == "lam":
        f = f"({f})"
    if m[2][0] in ("lam", "app"):
        a = f"({a})"
    return f"{f} {a}"


def key(m):
    """The term up to the hints, so that α-equivalent terms have the same key."""
    if m[0] == "var":
        return str(m[1])
    if m[0] == "free":
        return m[1]
    if m[0] == "lam":
        return "λ" + key(m[1])
    return f"({key(m[1])} {key(m[2])})"


def shift(d, c, m):
    if m[0] == "var":
        return ("var", m[1] + d, m[2]) if m[1] >= c else m
    if m[0] == "lam":
        return ("lam", shift(d, c + 1, m[1]), m[2])
    if m[0] == "app":
        return ("app", shift(d, c, m[1]), shift(d, c, m[2]))
    return m


def subst(j, n, m):
    if m[0] == "var":
        return n if m[1] == j else m
    if m[0] == "lam":
        return ("lam", subst(j + 1, shift(1, 0, n), m[1]), m[2])
    if m[0] == "app":
        return ("app", subst(j, n, m[1]), subst(j, n, m[2]))
    return m


def beta(body, arg):
    return shift(-1, 0, subst(0, shift(1, 0, arg), body))


# ---------------------------------------------------------------------------------------------- reduction
def redexes(m, path=""):
    """The paths of the β-redexes of m, in the order of their first symbol from the left: f is the function of an
    application, a its argument, b the body of a λ."""
    out = [path] if m[0] == "app" and m[1][0] == "lam" else []
    if m[0] == "lam":
        out += redexes(m[1], path + "b")
    elif m[0] == "app":
        out += redexes(m[1], path + "f") + redexes(m[2], path + "a")
    return out


def at(m, path):
    for c in path:
        m = {"f": lambda t: t[1], "a": lambda t: t[2], "b": lambda t: t[1]}[c](m)
    return m


def contract(m, path):
    if not path:
        assert m[0] == "app" and m[1][0] == "lam", "no redex at the path"
        return beta(m[1][1], m[2])
    c, rest = path[0], path[1:]
    if c == "f":
        return ("app", contract(m[1], rest), m[2])
    if c == "a":
        return ("app", m[1], contract(m[2], rest))
    return ("lam", contract(m[1], rest), m[2])


def reducts(m):
    out, seen = [], set()
    for p in redexes(m):
        n = contract(m, p)
        if key(n) not in seen:
            seen.add(key(n))
            out.append(n)
    return out


def choose(strategy, m):
    rs = redexes(m)
    if not rs:
        return None
    if strategy == "normal":
        return rs[0]
    return next(r for i, r in enumerate(rs) if not any(q.startswith(r) for q in rs[i + 1:]))


def reduce(strategy, m, limit):
    """The terms of the reduction by the strategy ("normal" or "applicative"), and whether the last is normal."""
    trace = [m]
    while len(trace) <= limit:
        p = choose(strategy, m)
        if p is None:
            return trace, True
        m = contract(m, p)
        trace.append(m)
    return trace, not redexes(m)


def graph(m, limit=200):
    """The reduction graph: the terms that m reaches, m first, in the order of a search in breadth, and the edges
    (i, j). It checks that the search ended within the limit."""
    nodes, edges, index = [m], [], {key(m): 0}
    i = 0
    while i < len(nodes):
        for n in reducts(nodes[i]):
            k = key(n)
            if k not in index:
                assert len(nodes) < limit, "the graph is larger than the limit"
                index[k] = len(nodes)
                nodes.append(n)
            edges.append((i, index[k]))
        i += 1
    return nodes, edges


def develop(m):
    """The complete development M*: every redex of m contracted, from the inside out."""
    if m[0] == "lam":
        return ("lam", develop(m[1]), m[2])
    if m[0] == "app":
        if m[1][0] == "lam":
            return beta(develop(m[1][1]), develop(m[2]))
        return ("app", develop(m[1]), develop(m[2]))
    return m


# ---------------------------------------------------------------------------------------------- drawing
def tex(s):
    """The text of a named term in TeX: λ as \\lambda, primes kept."""
    return s.replace("λ", r"\lambda ").replace("Ω", r"\Omega ").replace("'", "'")


def parallel(m):
    """The terms N with m ⇒ N (parallel reduction), as a dict from key to term."""
    if m[0] in ("var", "free"):
        return {key(m): m}
    if m[0] == "lam":
        return {key(n): n for n in (("lam", b, m[2]) for b in parallel(m[1]).values())}
    out = {}
    for f in parallel(m[1]).values():
        for a in parallel(m[2]).values():
            n = ("app", f, a)
            out[key(n)] = n
    if m[1][0] == "lam":
        for b in parallel(m[1][1]).values():
            for a in parallel(m[2]).values():
                n = beta(b, a)
                out[key(n)] = n
    return out


def abbreviate(s):
    """Write Ω for (λx.xx)(λx.xx) in a printed term."""
    return s.replace("((λx.xx)(λx.xx))", "Ω").replace("(λx.xx)(λx.xx)", "Ω")


# ---------------------------------------------------------------------------------------------- drawing helpers
CHAR = 0.072   # inches per character of a term in the default size of a figure


def half_width(s):
    """Half the width, in inches, of the box round the printed term s."""
    return 0.5 * CHAR * len(s.replace("'", "")) + 0.08


HALF_HEIGHT = 0.13


def term_node(c, p, s, color="ink", fill="white", box=True):
    """The printed term s in a rounded box centred at p (coordinates in inches)."""
    w = half_width(s)
    if box:
        c.rounded_rect(p[0] - w, p[1] - HALF_HEIGHT, p[0] + w, p[1] + HALF_HEIGHT, 0.06, color=color, width=0.5,
                       fill=fill)
    c.label(p, tex(s), pos="center", color=color)


def _exit(p, q, w, h):
    """The point where the segment from the centre p to q leaves the box of half sizes w, h round p."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    t = min(w / abs(dx) if dx else 1e9, h / abs(dy) if dy else 1e9)
    return (p[0] + t * dx, p[1] + t * dy)


def edge(c, p, sp, q, sq, gap=0.04, **kw):
    """An arrow from the box of the term sp at p to the box of the term sq at q."""
    a = _exit(p, q, half_width(sp) + gap, HALF_HEIGHT + gap)
    b = _exit(q, p, half_width(sq) + gap, HALF_HEIGHT + gap)
    c.arrow(a, b, **kw)


def loop(c, p, s, side="right", color="ink", **kw):
    """A reduction step from the term s at p to itself: a small loop on one side of its box."""
    w, r = half_width(s) + 0.04, 0.12
    if side == "right":
        cx, angles = p[0] + w + 0.1, [150 - k * 300 / 24 for k in range(25)]
    else:
        cx, angles = p[0] - w - 0.1, [30 + k * 300 / 24 for k in range(25)]
    pts = [(cx + r * math.cos(math.radians(t)), p[1] + r * math.sin(math.radians(t))) for t in angles]
    c.path(pts, color=color, arrow="->", **kw)


def tree_layout(m, dx=0.32, dy=0.34):
    """The places of the nodes of the tree of a named term: a dict from path (f, a, b as in redexes) to (x, y) in
    inches, leaves one dx apart from the left, each level dy lower, a λ above its body, an application above the
    middle of its two subtrees."""
    pos, leaves = {}, [0]

    def walk(t, path, depth):
        if t[0] == "var":
            pos[path] = (leaves[0] * dx, -depth * dy)
            leaves[0] += 1
        elif t[0] == "lam":
            walk(t[2], path + "b", depth + 1)
            pos[path] = (pos[path + "b"][0], -depth * dy)
        else:
            walk(t[1], path + "f", depth + 1)
            walk(t[2], path + "a", depth + 1)
            pos[path] = ((pos[path + "f"][0] + pos[path + "a"][0]) / 2, -depth * dy)

    walk(m, "", 0)
    return pos


def named_at(m, path):
    for ch in path:
        m = m[2] if ch in "ab" else m[1]
    return m


def binders(m):
    """For each occurrence of a variable in the named term m, the path of the λ that binds it, or None if free."""
    out = {}

    def walk(t, path, env):
        if t[0] == "var":
            out[path] = env.get(t[1])
        elif t[0] == "lam":
            walk(t[2], path + "b", {**env, t[1]: path})
        else:
            walk(t[1], path + "f", env)
            walk(t[2], path + "a", env)

    walk(m, "", {})
    return out


def node_text(t):
    if t[0] == "var":
        return t[1]
    if t[0] == "lam":
        return rf"\lambda {t[1]}"
    return "@"


def draw_tree(c, m, origin, dx=0.32, dy=0.34, text=None, color=None, bind=True, bind_color="series1", free_color="series2",
              bulge=0.16):
    """The tree of the named term m with its root at origin. text(path, node) gives the label of a node (default
    λx, @ or the variable), color(path) its colour. With bind, a dashed arc goes from each bound occurrence of a
    variable up to its λ, and free occurrences take free_color. Returns the places of the nodes."""
    rel = tree_layout(m, dx, dy)
    pos = {p: (origin[0] + x, origin[1] + y) for p, (x, y) in rel.items()}
    bnd = binders(m)
    for p, q in pos.items():
        if p:
            par = pos[p[:-1]]
            c.segment((par[0], par[1] - 0.09), (q[0], q[1] + 0.09), color="muted", width=0.5)
    for p, q in pos.items():
        t = named_at(m, p)
        col = color(p) if color else None
        if col is None:
            col = free_color if (t[0] == "var" and bnd.get(p) is None and bind) else "ink"
        c.label(q, text(p, t) if text else node_text(t), pos="center", color=col, halo=True)
    if bind:
        for p, b in bnd.items():
            if b is None:
                continue
            q, r = pos[p], pos[b]
            # an arc that bulges to the side of the variable: from the variable round to the side of the λ
            side = -1 if q[0] <= r[0] else 1
            a = (q[0] + side * 0.07, q[1] + 0.03)
            z = (r[0] + side * 0.16, r[1] - 0.02)
            far = min(a[0], z[0]) if side < 0 else max(a[0], z[0])
            # go round every node that lies between the two ends in height and in the way of the arc
            lo, hi = min(q[1], r[1]), max(q[1], r[1])
            moved = True
            while moved:
                moved = False
                for o, s in pos.items():
                    if o in (p, b) or not lo < s[1] < hi:
                        continue
                    if side * (s[0] - a[0]) > 0 and side * (s[0] - (far + side * bulge)) > -0.1:
                        far, moved = s[0] + side * 0.06, True
            mid = (far + side * bulge, (a[1] + z[1]) / 2)
            c.path([a, mid, z], color=bind_color, dash="dashed", arrow="->", smooth=True, width=0.5)
    return pos
