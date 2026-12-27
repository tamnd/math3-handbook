"""F2, Chapter 3, fig:pnd-opening. A derivation tree of (p -> q) -> (not q -> not p) beside the same proof written as a
paragraph, in the style of F1.

This file also holds the tools that the other figures of Chapter 3 load: formulas as tuples, derivations as nested
dicts, a checker that follows Algorithm alg:pnd-check, and a layout that draws a derivation as a tree with the
conclusion at the bottom. Each figure checks its derivations with the checker before it draws them.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import text_size

BOT = "⊥"


def imp(a, b):
    return ("→", a, b)


def neg(a):
    return ("→", a, BOT)


def conj(a, b):
    return ("∧", a, b)


def disj(a, b):
    return ("∨", a, b)


def tex(f, outer=True):
    """A formula in LaTeX; φ → ⊥ is written ¬φ, and the outer parentheses are left out."""
    if f == BOT:
        return r"\bot"
    if isinstance(f, str):
        return {"phi": r"\varphi", "psi": r"\psi", "chi": r"\chi"}.get(f, f)
    op, a, b = f
    if op == "→" and b == BOT:
        return r"\neg " + tex(a, False)
    s = tex(a, False) + {"→": r" \to ", "∧": r" \wedge ", "∨": r" \vee "}[op] + tex(b, False)
    return s if outer else "(" + s + ")"


def value(f, v):
    """The value of a formula under the assignment v, a dict from variables to 0 and 1."""
    if f == BOT:
        return 0
    if isinstance(f, str):
        return v[f]
    op, a, b = f
    x, y = value(a, v), value(b, v)
    return {"→": max(1 - x, y), "∧": min(x, y), "∨": max(x, y)}[op]


# derivations: {"rule": name, "f": formula, "label": n or None, "sub": [...]}
def hyp(f, label=0):
    return {"rule": "hyp", "f": f, "label": label, "sub": []}


def rule(name, f, *sub, label=None):
    return {"rule": name, "f": f, "label": label, "sub": list(sub)}


def check(d):
    """The open assumptions of d, as (formula, label) pairs; raises AssertionError on a faulty step. Each hyp node
    gets the key "closed", true when a rule below discharges it."""
    open_ = []

    def walk(d, scope):
        r, f, s = d["rule"], d["f"], [x["f"] for x in d["sub"]]
        if r == "hyp":
            if d["label"] in scope:
                assert scope[d["label"]] == f, ("wrong discharge", d)
                d["closed"] = True
            else:
                d["closed"] = False
                open_.append((f, d["label"]))
            return
        extra = {}
        if r == "andI":
            assert f == conj(s[0], s[1])
        elif r in ("andE1", "andE2"):
            assert s[0][0] == "∧" and f == s[0][1 if r == "andE1" else 2]
        elif r == "impI":
            assert f[0] == "→" and f[2] == s[0]
            extra = {0: (d["label"], f[1])}
        elif r == "impE":
            assert s[0] == imp(s[1], f), d
        elif r in ("orI1", "orI2"):
            assert f[0] == "∨" and s[0] == f[1 if r == "orI1" else 2]
        elif r == "orE":
            assert s[0][0] == "∨" and s[1] == f and s[2] == f
            extra = {1: (d["label"][0], s[0][1]), 2: (d["label"][1], s[0][2])}
        elif r == "botE":
            assert s[0] == BOT
        elif r == "raa":
            assert s[0] == BOT
            extra = {0: (d["label"], neg(f))}
        else:
            raise AssertionError(r)
        for i, x in enumerate(d["sub"]):
            sc = dict(scope)
            if i in extra:
                sc[extra[i][0]] = extra[i][1]
            walk(x, sc)

    walk(d, {})
    return open_


RULE_TEX = {"andI": r"{\wedge}\mathrm{I}", "andE1": r"{\wedge}\mathrm{E}", "andE2": r"{\wedge}\mathrm{E}",
            "impI": r"{\to}\mathrm{I}", "impE": r"{\to}\mathrm{E}", "orI1": r"{\vee}\mathrm{I}",
            "orI2": r"{\vee}\mathrm{I}", "orE": r"{\vee}\mathrm{E}", "botE": r"{\bot}\mathrm{E}",
            "raa": r"\mathrm{RAA}"}


def node_tex(d):
    if d["rule"] == "hyp":
        if d.get("closed"):
            return "[" + tex(d["f"]) + "]^{" + str(d["label"]) + "}"
        return tex(d["f"])
    return tex(d["f"])


def rule_tex(d):
    t = RULE_TEX[d["rule"]]
    if d["label"] is None:
        return t
    if isinstance(d["label"], tuple):
        return t + "^{" + ",".join(map(str, d["label"])) + "}"
    return t + "^{" + str(d["label"]) + "}"


GAP, ROW, SIZE = 0.5, 0.62, "small"


def width(s, size=SIZE):
    return text_size(s, size)[0]


def measure(d, size=SIZE):
    """The layout of d in cm: total width w, the centre cx and width cw of the conclusion, the depth, and the left
    offsets of the subtrees."""
    t = d.get("tex") or node_tex(d)
    cw = width(t, size)
    if not d["sub"]:
        above = d.get("above", [])
        aw = max([cw] + [width(a, size) for a in above])
        return {"d": d, "tex": t, "w": aw, "cx": aw / 2, "cw": cw, "depth": 0.75 * len(above), "kids": [],
                "above": above}
    subs = [measure(x, size) for x in d["sub"]]
    offs, x = [], 0.0
    for m in subs:
        offs.append(x)
        x += m["w"] + GAP
    right_kids = x - GAP
    bl = offs[0] + subs[0]["cx"] - subs[0]["cw"] / 2
    br = offs[-1] + subs[-1]["cx"] + subs[-1]["cw"] / 2
    centre = (bl + br) / 2
    lab = rule_tex(d) if d["rule"] != "none" else ""
    lw = width(lab, "footnotesize") + 0.05 if lab else 0.0
    bar = (min(bl, centre - cw / 2), max(br, centre + cw / 2))
    left = min(0.0, bar[0])
    right = max(right_kids, bar[1] + lw)
    sh = -left
    return {"d": d, "tex": t, "w": right - left, "cx": centre + sh, "cw": cw, "bar": (bar[0] + sh, bar[1] + sh),
            "lab": lab, "depth": 1 + max(m["depth"] for m in subs),
            "kids": [(o + sh, m) for o, m in zip(offs, subs)]}


def draw_tree(c, m, x0, y0, color_of=None, size=SIZE, lab_color="accent"):
    """Draw the measured tree m with its left edge at x0 and its conclusion at height y0 (cm)."""
    col = color_of(m["d"]) if color_of else "ink"
    c.label((x0 + m["cx"], y0), m["tex"], pos="center", color=col, size=size)
    for i, a in enumerate(reversed(m.get("above", []))):
        c.label((x0 + m["cx"], y0 + 0.75 * ROW * (i + 1)), a, pos="center", color=col, size=size)
    if not m["kids"]:
        return
    yb = y0 + ROW / 2
    c.segment((x0 + m["bar"][0], yb), (x0 + m["bar"][1], yb), color="ink", width=0.5)
    if m["lab"]:
        c.label((x0 + m["bar"][1] + 0.03, yb), m["lab"], pos="right", size="footnotesize", gap=0.5,
                color=lab_color)
    for o, k in m["kids"]:
        draw_tree(c, k, x0 + o, y0 + ROW, color_of, size, lab_color)


def tree_height(m):
    return m["depth"] * ROW


p, q = "p", "q"
OPENING = rule("impI", imp(imp(p, q), imp(neg(q), neg(p))),
               rule("impI", imp(neg(q), neg(p)),
                    rule("impI", neg(p),
                         rule("impE", BOT, hyp(neg(q), 2),
                              rule("impE", q, hyp(imp(p, q), 3), hyp(p, 1))), label=1), label=2), label=3)
assert check(OPENING) == []

PROSE = [
    (r"\text{Assume } p \to q.", ""),
    (r"\text{Assume } \neg q.", ""),
    (r"\text{Suppose } p. \text{ Then } q \text{ by modus ponens.}", r"{\to}\mathrm{E}"),
    (r"\text{This contradicts } \neg q.", r"{\to}\mathrm{E}"),
    (r"\text{So } p \text{ is false: } \neg p.", r"{\to}\mathrm{I}^{1}"),
    (r"\text{We showed } \neg q \to \neg p.", r"{\to}\mathrm{I}^{2}"),
    (r"\text{Hence } (p \to q) \to (\neg q \to \neg p).", r"{\to}\mathrm{I}^{3}"),
]

ALT = ("Left: a derivation tree. At the top are the assumptions p implies q, labelled 3, and p, labelled 1. By "
       "implication elimination they give q. With the assumption not q, labelled 2, implication elimination gives "
       "falsum. Implication introduction with label 1 gives not p, with label 2 gives not q implies not p, and with "
       "label 3 gives the conclusion: p implies q implies (not q implies not p). The three assumptions are in "
       "brackets, since they are discharged. Right: the same proof in seven numbered lines, the last five with the "
       "names of the rules that they use.")


@figure("f2-pnd-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (2.2 - 0.12) * 2.54
    c.view(0, W, 0, H)
    m = measure(OPENING)
    y0 = (H - tree_height(m)) / 2
    draw_tree(c, m, 0.1, y0)
    x = m["w"] + 0.9
    for i, (s, r) in enumerate(PROSE):
        y = H - 0.45 - i * 0.68
        c.label((x, y), f"{i + 1}.\\ " + s, pos="right", size="small", gap=0)
        if r:
            c.label((W - 0.05, y), r, pos="left", size="footnotesize", color="accent", gap=0)
