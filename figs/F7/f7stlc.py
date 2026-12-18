"""Shared code for the figures of F7 (no figure here): the simply typed λ-calculus of Chapter 2.

The functions follow the Go package examples/F7/stlc: simple types built from base types and type variables with the
arrow, terms in the style of Church for the → fragment, the checker that builds a typing derivation, the type equations
of an untyped term and their unification by Robinson's method, and the degree of a redex. The figures compute what
they draw with these functions, and check it against the outputs that the tests of the Go package print.

A type is ("base", o), ("tv", α) or ("->", A, B). A typed term is ("var", x), ("lam", x, body, A) or ("app", f, a),
so that the tree functions of f7kit, which read t[1] and t[2], draw it as an untyped term.
"""

from f7kit import parse_named


# ---------------------------------------------------------------------------------------------- types
def base(x):
    return ("base", x)


def arrow(a, b):
    return ("->", a, b)


def ty_show(a):
    """The type with the fewest brackets: → goes to the right, as the Go method Type.String prints it."""
    if a[0] != "->":
        return a[1]
    left = ty_show(a[1])
    if a[1][0] == "->":
        left = "(" + left + ")"
    return left + " → " + ty_show(a[2])


def ty_tex(a):
    return ty_show(a).replace("→", r"\to").replace("α", r"\alpha ").replace("β", r"\beta ").replace("γ", r"\gamma ")


class _TypeParser:
    def __init__(self, s):
        self.s, self.i = s.replace(" ", ""), 0

    def arrow(self):
        a = self.atom()
        if self.s.startswith("→", self.i):
            self.i += 1
            return ("->", a, self.arrow())
        return a

    def atom(self):
        c = self.s[self.i]
        if c == "(":
            self.i += 1
            a = self.arrow()
            assert self.s[self.i] == ")", self.s
            self.i += 1
            return a
        self.i += 1
        if c == "N":
            return parse_type("(o→o)→o→o")
        return ("tv", c) if "α" <= c <= "ω" else ("base", c)


def parse_type(src):
    p = _TypeParser(src)
    a = p.arrow()
    assert p.i == len(p.s), src
    return a


def degree(a):
    """The height of a type: 1 for an atom, one more than the larger part for A → B (Go: Degree)."""
    return 1 if a[0] != "->" else 1 + max(degree(a[1]), degree(a[2]))


# ---------------------------------------------------------------------------------------------- typed terms
class _TermParser:
    def __init__(self, s):
        self.s, self.i = s.replace(" ", ""), 0

    def term(self):
        m = None
        while self.i < len(self.s) and self.s[self.i] != ")":
            if self.s[self.i] == "λ":
                a = self.lam()
            elif self.s[self.i] == "(":
                self.i += 1
                a = self.term()
                assert self.s[self.i] == ")", self.s
                self.i += 1
            else:
                a = ("var", self.s[self.i])
                self.i += 1
            m = a if m is None else ("app", m, a)
        return m

    def lam(self):
        x = self.s[self.i + 1]
        assert self.s[self.i + 2] == ":", self.s
        j = self.s.index(".", self.i)
        a = parse_type(self.s[self.i + 3:j])
        self.i = j + 1
        return ("lam", x, self.term(), a)


def parse_typed(src):
    """A term in the style of Church with one-letter variables: λx:A.M, application, brackets."""
    p = _TermParser(src)
    m = p.term()
    assert p.i == len(p.s), src
    return m


def show_typed(m, types=True):
    """The term with the fewest brackets; with types=False the types of the bound variables are left out."""
    if m[0] == "var":
        return m[1]
    if m[0] == "lam":
        head = f"λ{m[1]}:{ty_show(m[3])}." if types else f"λ{m[1]}."
        return head + show_typed(m[2], types)
    f = show_typed(m[1], types)
    if m[1][0] == "lam":
        f = "(" + f + ")"
    a = show_typed(m[2], types)
    if m[2][0] != "var":
        a = "(" + a + ")"
    return f + a


def check(ctx, m):
    """The typing derivation of m in the context ctx (a tuple of (x, A), the last entry first to be looked up), as a
    dict with the rule, the context, the term, the type and the premises (Go: Check)."""
    if m[0] == "var":
        a = next(b for x, b in reversed(ctx) if x == m[1])
        return {"rule": "var", "ctx": ctx, "term": m, "type": a, "prem": []}
    if m[0] == "lam":
        p = check(ctx + ((m[1], m[3]),), m[2])
        return {"rule": "→I", "ctx": ctx, "term": m, "type": arrow(m[3], p["type"]), "prem": [p]}
    p, q = check(ctx, m[1]), check(ctx, m[2])
    assert p["type"][0] == "->" and p["type"][1] == q["type"], (m, p["type"], q["type"])
    return {"rule": "→E", "ctx": ctx, "term": m, "type": p["type"][2], "prem": [p, q]}


def typed_redexes(m):
    """The redexes of m from left to right as (path, degree), the degree being that of the type A → B of the
    abstraction (Go: Redexes)."""
    out = []

    def walk(t, ctx, path):
        if t[0] == "lam":
            walk(t[2], ctx + ((t[1], t[3]),), path + "b")
        elif t[0] == "app":
            if t[1][0] == "lam":
                out.append((path, degree(check(ctx, t[1])["type"])))
            walk(t[1], ctx, path + "f")
            walk(t[2], ctx, path + "a")

    walk(m, (), "")
    return out


# ---------------------------------------------------------------------------------------------- unification
def equations(src):
    """The type variable of the untyped term src and its type equations, with the names t1, t2, ... given in the
    order of the Go function Equations: the variable of a λ before its body, the result of an application after
    its two parts."""
    eqs, k = [], [0]

    def fresh():
        k[0] += 1
        return ("tv", f"t{k[0]}")

    def walk(t, env):
        if t[0] == "var":
            return env[t[1]]
        if t[0] == "lam":
            a = fresh()
            return arrow(a, walk(t[2], {**env, t[1]: a}))
        f = walk(t[1], env)
        a = walk(t[2], env)
        r = fresh()
        eqs.append((f, arrow(a, r)))
        return r

    return walk(parse_named(src), {}), eqs


def _apply(s, a):
    if a[0] == "tv":
        return _apply(s, s[a[1]]) if a[1] in s else a
    if a[0] == "base":
        return a
    return arrow(_apply(s, a[1]), _apply(s, a[2]))


def _occurs(x, a):
    if a[0] == "->":
        return _occurs(x, a[1]) or _occurs(x, a[2])
    return a == ("tv", x)


def unify(eqs):
    """Robinson's method as the Go function Unify runs it: the substitution (or None) and the log of the steps."""
    s, log, todo = {}, [], list(eqs)
    while todo:
        (l, r), todo = todo[0], todo[1:]
        if l == r:
            log.append("drop " + ty_show(l) + " = " + ty_show(r))
        elif l[0] == "tv" or r[0] == "tv":
            if l[0] != "tv":
                l, r = r, l
            if _occurs(l[1], r):
                log.append(f"fail {ty_show(l)} = {ty_show(r)}")
                return None, log
            log.append(f"put {ty_show(r)} for {l[1]}")
            one = {l[1]: r}
            s = {x: _apply(one, b) for x, b in s.items()}
            s[l[1]] = r
            todo = [(_apply(one, a), _apply(one, b)) for a, b in todo]
        elif l[0] == r[0] == "->":
            log.append(f"split {ty_show(l)} = {ty_show(r)}")
            todo = [(l[1], r[1]), (l[2], r[2])] + todo
        else:
            log.append(f"fail {ty_show(l)} = {ty_show(r)}")
            return None, log
    return s, log


def rename(a):
    """The type variables of a renamed α, β, γ, ... in the order in which they first occur (Go: Rename)."""
    names = {}

    def walk(t):
        if t[0] == "tv":
            names.setdefault(t[1], "αβγδε"[len(names)])
            return ("tv", names[t[1]])
        if t[0] == "base":
            return t
        return arrow(walk(t[1]), walk(t[2]))

    return walk(a)


# ---------------------------------------------------------------------------------------------- drawing
def stex(s):
    """A printed type, term or judgement in TeX: λ, →, ⊢, Γ and the Greek type variables as macros, t3 as t_3, and
    the colon of a binder λx:A as {:}."""
    import re

    s = re.sub(r"λ(\w'*):", r"λ\1{:}", s)
    s = re.sub(r"\bt(\d+)", r"t_{\1}", s)
    for a, b in (("λ", r"\lambda "), ("→", r"\to "), ("⊢", r"\vdash "), ("Γ", r"\Gamma "), ("α", r"\alpha "),
                 ("β", r"\beta "), ("γ", r"\gamma "), ("δ", r"\delta "), ("Ω", r"\Omega "), ("ω", r"\omega ")):
        s = s.replace(a, b)
    return s


def paths(d, path=""):
    """The derivation d of check() as a dict from the path of each subterm (f, a, b as in typed_redexes) to the
    type that the derivation gives it."""
    out = {path: d["type"]}
    if d["rule"] == "→I":
        out.update(paths(d["prem"][0], path + "b"))
    elif d["rule"] == "→E":
        out.update(paths(d["prem"][0], path + "f"))
        out.update(paths(d["prem"][1], path + "a"))
    return out


RULE_TEX = {"var": r"\mathrm{var}", "→I": r"{\to}\mathrm{I}", "→E": r"{\to}\mathrm{E}"}
RULE_COLOR = {"var": "series2", "→I": "series3", "→E": "series1"}


def ctx_show(ctx):
    return ", ".join(f"{x} : {ty_show(a)}" for x, a in ctx)


def judgement(d, gamma=None):
    """The judgement Γ ⊢ M : A that d concludes, as a string; the context gamma, if given, is printed as Γ."""
    ctx = "Γ" if gamma is not None and d["ctx"] == gamma else ctx_show(d["ctx"])
    return (ctx + " ⊢ " if ctx else "⊢ ") + show_typed(d["term"]) + " : " + ty_show(d["type"])


def text_width(s, size="footnotesize"):
    """The width in inches that the figure library expects for the label s."""
    from mhb.figlib.tikz import text_size

    return text_size(s, size)[0] / 2.54


def proof_layout(d, gamma=None, size="footnotesize", gap=0.18):
    """The layout of the derivation d as a proof tree, in inches: the width w, the centre cx of the conclusion, the
    bar (left, right) and the subtrees with their left offsets. Every rule, var as well, has a bar with its name at
    the right end."""
    t = stex(judgement(d, gamma))
    cw = text_width(t, size)
    lab = RULE_TEX[d["rule"]]
    lw = text_width(lab, "scriptsize") + 0.02
    kids, x = [], 0.0
    for p in d["prem"]:
        m = proof_layout(p, gamma, size, gap)
        kids.append((x, m))
        x += m["w"] + gap
    if kids:
        bl = kids[0][0] + kids[0][1]["cx"] - kids[0][1]["cw"] / 2
        br = kids[-1][0] + kids[-1][1]["cx"] + kids[-1][1]["cw"] / 2
        centre = (bl + br) / 2
        bar = (min(bl, centre - cw / 2), max(br, centre + cw / 2))
        right = max(x - gap, bar[1] + lw)
    else:
        centre, bar = cw / 2, (0.0, cw)
        right = cw + lw
    sh = -min(0.0, bar[0])
    return {"d": d, "tex": t, "cw": cw, "cx": centre + sh, "bar": (bar[0] + sh, bar[1] + sh), "lab": lab,
            "w": right + sh, "depth": 1 + max([m["depth"] for _, m in kids], default=0),
            "kids": [(o + sh, m) for o, m in kids]}


def draw_proof(c, m, x0, y0, row=0.3, size="footnotesize"):
    """Draw the laid out derivation m with its left edge at x0 and its conclusion at the height y0 (inches)."""
    c.label((x0 + m["cx"], y0), m["tex"], pos="center", size=size)
    yb = y0 + row / 2
    c.segment((x0 + m["bar"][0], yb), (x0 + m["bar"][1], yb), color="ink", width=0.5)
    c.label((x0 + m["bar"][1] + 0.02, yb), m["lab"], pos="right", size="scriptsize", gap=0.5,
            color=RULE_COLOR[m["d"]["rule"]])
    for o, k in m["kids"]:
        draw_proof(c, k, x0 + o, y0 + row, row, size)


def rule_count(d, out=None):
    out = {} if out is None else out
    out[d["rule"]] = out.get(d["rule"], 0) + 1
    for p in d["prem"]:
        rule_count(p, out)
    return out
