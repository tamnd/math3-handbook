"""Shared code for the figures of F7, Chapter 3 (no figure here): formulas, Kripke models and derivations drawn in
natural deduction.

The functions follow the Go package examples/F7/cuho. A formula is ("var", p), ("bot",), ("and", A, B), ("or", A, B)
or ("imp", A, B), and ¬A is A → ⊥, as in the package. A Kripke model is a list of worlds, each a pair (set of
variables, set of the indices of the worlds above it or equal to it). The figures check what they draw with forces(),
which is the function Forces of the package.
"""

from f7stlc import text_width


# ---------------------------------------------------------------------------------------------- formulas
class _Parser:
    def __init__(self, s):
        self.s, self.i = s.replace(" ", ""), 0

    def peek(self):
        return self.s[self.i] if self.i < len(self.s) else ""

    def imp(self):
        a = self.disj()
        if self.peek() == "→":
            self.i += 1
            return ("imp", a, self.imp())
        return a

    def disj(self):
        a = self.conj()
        while self.peek() == "∨":
            self.i += 1
            a = ("or", a, self.conj())
        return a

    def conj(self):
        a = self.unary()
        while self.peek() == "∧":
            self.i += 1
            a = ("and", a, self.unary())
        return a

    def unary(self):
        ch = self.peek()
        self.i += 1
        if ch == "¬":
            return ("imp", self.unary(), ("bot",))
        if ch == "⊥":
            return ("bot",)
        if ch == "(":
            a = self.imp()
            assert self.peek() == ")", self.s
            self.i += 1
            return a
        assert ch.isalpha(), self.s
        return ("var", ch)


def parse(src):
    """A formula with →, ∧, ∨, ¬ and ⊥; → groups to the right and binds less than ∧ and ∨."""
    p = _Parser(src)
    a = p.imp()
    assert p.i == len(p.s), src
    return a


def _prec(a):
    if a[0] == "imp" and a[2] == ("bot",):
        return 4
    return {"imp": 1, "or": 2, "and": 3}.get(a[0], 4)


def show(a):
    """The formula with the fewest brackets, ¬A for A → ⊥, as the package prints it."""
    if a[0] == "var":
        return a[1]
    if a[0] == "bot":
        return "⊥"
    if a[0] == "imp" and a[2] == ("bot",):
        b = show(a[1])
        return "¬" + (b if _prec(a[1]) == 4 else "(" + b + ")")
    op = {"imp": " → ", "or": " ∨ ", "and": " ∧ "}[a[0]]
    left, right = show(a[1]), show(a[2])
    if a[0] == "imp":
        left = left if _prec(a[1]) > 1 else "(" + left + ")"
    else:
        left = left if _prec(a[1]) >= _prec(a) else "(" + left + ")"
        right = right if _prec(a[2]) > _prec(a) else "(" + right + ")"
    return left + op + right


def tex(s):
    """A printed formula, context or term in TeX."""
    for a, b in (("¬", r"\neg "), ("→", r"\to "), ("∧", r"\wedge "), ("∨", r"\vee "), ("⊥", r"\bot "),
                 ("⊢", r"\vdash "), ("λ", r"\lambda "), ("⟨", r"\langle "), ("⟩", r"\rangle ")):
        s = s.replace(a, b)
    return s


def subformulas(a, out=None):
    out = [] if out is None else out
    if a not in out:
        out.append(a)
    for b in a[1:]:
        if isinstance(b, tuple):
            subformulas(b, out)
    return out


# ---------------------------------------------------------------------------------------------- Kripke models
def model(vals, below):
    """A Kripke model from the variables of each world and the pairs (lower, upper) of its covering relation. The
    order is the reflexive and transitive closure of the pairs."""
    n = len(vals)
    up = [{i} for i in range(n)]
    changed = True
    while changed:
        changed = False
        for lo, hi in below:
            new = up[lo] | up[hi]
            if new != up[lo]:
                up[lo], changed = new, True
    for i in range(n):
        for j in up[i]:
            assert set(vals[i]) <= set(vals[j]), "V must grow along the order"
    return [(set(v), up[i]) for i, v in enumerate(vals)]


def forces(k, w, a):
    """Whether the world w of the model k forces the formula a."""
    if a[0] == "var":
        return a[1] in k[w][0]
    if a[0] == "bot":
        return False
    if a[0] == "and":
        return forces(k, w, a[1]) and forces(k, w, a[2])
    if a[0] == "or":
        return forces(k, w, a[1]) or forces(k, w, a[2])
    return all(forces(k, v, a[2]) for v in k[w][1] if forces(k, v, a[1]))


# ---------------------------------------------------------------------------------------------- derivations
def rule(f, name=None, kids=(), color="ink", bold=False):
    """A node of a derivation: the formula f (TeX), the name of its rule (TeX, None for an assumption), the
    derivations of its premises, the colour of the name, and bold for a heavier bar."""
    return {"f": f, "name": name, "kids": list(kids), "color": color, "bold": bold}


def leaf(f, label=None, color="ink"):
    """An assumption [f] with the label of the rule that discharges it."""
    t = rf"[{f}]^{{{label}}}" if label is not None else f
    return {"f": t, "name": None, "kids": [], "color": color, "bold": False}


def layout(d, size="footnotesize", gap=0.2):
    """The layout of the derivation d, in inches, as in f7stlc.proof_layout; an assumption has no bar."""
    cw = text_width(d["f"], size)
    lw = text_width(d["name"], "scriptsize") + 0.04 if d["name"] else 0.0
    kids, x = [], 0.0
    for p in d["kids"]:
        m = layout(p, size, gap)
        kids.append((x, m))
        x += m["w"] + gap
    if kids:
        bl = kids[0][0] + kids[0][1]["cx"] - kids[0][1]["cw"] / 2
        br = kids[-1][0] + kids[-1][1]["cx"] + kids[-1][1]["cw"] / 2
        centre = (bl + br) / 2
        bar = (min(bl, centre - cw / 2), max(br, centre + cw / 2))
        right = max(x - gap, bar[1] + lw)
    else:
        centre, bar = cw / 2, None
        right = cw
    sh = -min(0.0, bar[0]) if bar else 0.0
    return {"d": d, "cw": cw, "cx": centre + sh, "bar": (bar[0] + sh, bar[1] + sh) if bar else None, "w": right + sh,
            "depth": 1 + max([m["depth"] for _, m in kids], default=0), "kids": [(o + sh, m) for o, m in kids]}


def draw_nd(c, m, x0, y0, row=0.3, size="footnotesize"):
    """Draw the laid out derivation m with its left edge at x0 and its conclusion at the height y0 (inches)."""
    d = m["d"]
    c.label((x0 + m["cx"], y0), d["f"], pos="center", size=size)
    if m["bar"]:
        yb = y0 + row / 2
        c.segment((x0 + m["bar"][0], yb), (x0 + m["bar"][1], yb), color=d["color"] if d["bold"] else "ink",
                  width=1.2 if d["bold"] else 0.5)
        c.label((x0 + m["bar"][1] + 0.02, yb), d["name"], pos="right", size="scriptsize", gap=0.5, color=d["color"])
    for o, k in m["kids"]:
        draw_nd(c, k, x0 + o, y0 + row, row, size)
