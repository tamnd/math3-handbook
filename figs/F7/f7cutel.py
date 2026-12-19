"""Shared code for the figures of F7, Chapter 4 (no figure here): derivations of the sequent calculus, read from the
output of the command seq of examples/F7/seq and drawn as trees.

The command prints a derivation one rule to a line, the conclusion first and each premise two spaces further in:
the name of the rule, then the sequent, then for a cut the words "cut formula" and the formula. parse_show reads
these lines back into nodes of f7cuho.rule. Unlike natural deduction, every rule of the sequent calculus has a bar,
the axioms too, so layout_sc and draw_sc draw a bar over a leaf that has a rule name. A node made by sub() stands
for a derivation that the figure does not show: its sequent with the name of the derivation above it and no bar.
"""

from f7cuho import rule, tex
from f7stlc import text_width

RULES = {"Ax": r"\mathrm{Ax}", "Cut": r"\mathrm{Cut}", "L⊥": r"\mathrm{L}{\bot}", "R∧": r"\mathrm{R}{\wedge}",
         "L∧": r"\mathrm{L}{\wedge}", "R∨1": r"\mathrm{R}{\vee}_1", "R∨2": r"\mathrm{R}{\vee}_2",
         "L∨": r"\mathrm{L}{\vee}", "R→": r"\mathrm{R}{\to}", "L→": r"\mathrm{L}{\to}", "L0→": r"\mathrm{L}0{\to}",
         "L∧→": r"\mathrm{L}{\wedge}{\to}", "L∨→": r"\mathrm{L}{\vee}{\to}", "L→→": r"\mathrm{L}{\to}{\to}"}


def stex(s):
    """A printed sequent in TeX."""
    return tex(s).replace("⇒", r"\Rightarrow ").replace(" ,", ",")


def parse_show(text):
    """The tree of nodes for the derivation that the command prints, one rule to a line. Each node keeps its
    printed sequent as "seq" and the rule as "rule", and for a cut the cut formula as "cut"."""
    lines = [ln for ln in text.splitlines() if ln.strip()]

    def node(i, depth):
        ln = lines[i]
        ind = len(ln) - len(ln.lstrip(" "))
        assert ind == 2 * depth, ln
        name, rest = ln.strip().split(None, 1)
        assert name in RULES, name
        seq, cut = rest.strip(), None
        if "cut formula" in seq:
            seq, cut = (x.strip() for x in seq.split("cut formula"))
        kids, j = [], i + 1
        while j < len(lines) and len(lines[j]) - len(lines[j].lstrip(" ")) > ind:
            k, j = node(j, depth + 1)
            kids.append(k)
        n = rule(stex(seq), RULES[name], kids)
        n.update(seq=seq, rule=name, cut=cut)
        return n, j

    root, j = node(0, 0)
    assert j == len(lines)
    return root


def size(d):
    """The number of rules of a derivation, as the command counts them."""
    return 1 + sum(size(k) for k in d["kids"])


def sub(f, name):
    """A derivation of the sequent f (TeX) that the figure shows only by its name (TeX)."""
    return {"f": f, "name": None, "sub": name, "kids": [], "color": "ink", "bold": False}


def layout_sc(d, size="footnotesize", gap=0.22):
    """The layout of the derivation d, in inches, as f7cuho.layout, with a bar over each leaf that has a rule."""
    cw = text_width(d["f"], size)
    lw = text_width(d["name"], "scriptsize") + 0.04 if d["name"] else 0.0
    kids, x = [], 0.0
    for p in d["kids"]:
        m = layout_sc(p, size, gap)
        kids.append((x, m))
        x += m["w"] + gap
    if kids:
        bl = kids[0][0] + kids[0][1]["cx"] - kids[0][1]["cw"] / 2
        br = kids[-1][0] + kids[-1][1]["cx"] + kids[-1][1]["cw"] / 2
        centre = (bl + br) / 2
        bar = (min(bl, centre - cw / 2), max(br, centre + cw / 2))
        right = max(x - gap, bar[1] + lw)
    else:
        centre = cw / 2
        bar = (0.0, cw) if d["name"] else None
        right = cw + lw
        if d.get("sub"):
            right = max(cw, text_width(d["sub"], "scriptsize"))
            centre = right / 2
    sh = -min(0.0, bar[0]) if bar else 0.0
    return {"d": d, "cw": cw, "cx": centre + sh, "bar": (bar[0] + sh, bar[1] + sh) if bar else None, "w": right + sh,
            "depth": 1 + max([m["depth"] for _, m in kids], default=0), "kids": [(o + sh, m) for o, m in kids]}


def draw_sc(c, m, x0, y0, row=0.3, size="footnotesize"):
    """Draw the laid out derivation m with its left edge at x0 and its conclusion at the height y0 (inches)."""
    d = m["d"]
    c.label((x0 + m["cx"], y0), d["f"], pos="center", size=size)
    if d.get("sub"):
        c.label((x0 + m["cx"], y0 + 0.55 * row), r"\vdots\ " + d["sub"], pos="center", size="scriptsize",
                color="muted")
    if m["bar"]:
        yb = y0 + row / 2
        c.segment((x0 + m["bar"][0], yb), (x0 + m["bar"][1], yb), color=d["color"] if d["bold"] else "ink",
                  width=1.2 if d["bold"] else 0.5)
        c.label((x0 + m["bar"][1] + 0.02, yb), d["name"], pos="right", size="scriptsize", gap=0.5, color=d["color"])
    for o, k in m["kids"]:
        draw_sc(c, k, x0 + o, y0 + row, row, size)
