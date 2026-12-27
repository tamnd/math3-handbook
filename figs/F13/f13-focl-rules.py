"""F13, Chapter 2, fig:focl-rules. The six rules of the one-sided calculus as small trees.

This file also holds the tool that the other figures of Chapter 2 load: a derivation as a nested dict of labels, and a
layout that draws it with the last sequent at the bottom.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import text_size

GAP, ROW = 0.45, 0.66


def step(seq, rule="", *kids, col="ink", dots=False, lab="accent"):
    """A sequent, the rule that infers it and the derivations of its premises. A leaf with a rule is an axiom that
    gets a bar; a leaf with dots stands for a derivation that is not drawn."""
    return {"seq": seq, "rule": rule, "kids": list(kids), "col": col, "dots": dots, "lab": lab}


def width(s, size):
    return text_size(s, size)[0] if s else 0.0


def height(d):
    """The number of steps on the longest branch, where an axiom counts 0."""
    return 1 + max(height(k) for k in d["kids"]) if d["kids"] else 0


def sequents(d):
    return 1 + sum(sequents(k) for k in d["kids"])


def measure(d, size="small", gap=GAP):
    """The layout of d in cm: total width w, centre cx and width cw of the last sequent, bar, and offsets."""
    cw, lw = width(d["seq"], size), width(d["rule"], "footnotesize") + (0.12 if d["rule"] else 0)
    if not d["kids"]:
        bar = (0.0, cw) if d["rule"] or d["dots"] else None
        return {"d": d, "w": cw + lw, "cx": cw / 2, "cw": cw, "bar": bar, "kids": [], "size": size,
                "rows": 1 if d["dots"] else 0.5 if d["rule"] else 0}
    subs = [measure(k, size, gap) for k in d["kids"]]
    offs, x = [], 0.0
    for m in subs:
        offs.append(x)
        x += m["w"] + gap
    left = offs[0] + subs[0]["cx"] - subs[0]["cw"] / 2
    right = offs[-1] + subs[-1]["cx"] + subs[-1]["cw"] / 2
    mid = (left + right) / 2
    bar = (min(left, mid - cw / 2), max(right, mid + cw / 2))
    sh = -min(0.0, bar[0])
    return {"d": d, "w": max(x - gap, bar[1] + lw) + sh, "cx": mid + sh, "cw": cw,
            "bar": (bar[0] + sh, bar[1] + sh), "kids": [(o + sh, m) for o, m in zip(offs, subs)], "size": size,
            "rows": 1 + max(m["rows"] for m in subs)}


def draw(c, m, x, y):
    """Draw the measured derivation m with its left edge at x and its last sequent at height y."""
    d = m["d"]
    c.label((x + m["cx"], y), d["seq"], pos="center", size=m["size"], color=d["col"])
    if d["dots"]:
        c.label((x + m["cx"], y + 0.62 * ROW), r"\vdots", pos="center", size="small", color="muted")
    elif m["bar"]:
        c.segment((x + m["bar"][0], y + ROW / 2), (x + m["bar"][1], y + ROW / 2), width=0.5)
        if d["rule"]:
            c.label((x + m["bar"][1] + 0.06, y + ROW / 2), d["rule"], pos="right", size="footnotesize", gap=0,
                    color=d["lab"])
    for o, k in m["kids"]:
        draw(c, k, x + o, y + ROW)


G = r"\Gamma"
RULES = [
    [("axiom", step(G, r"\mathrm{ax}")),
     ("and", step(G + r", A \wedge B", r"\wedge", step(G + ", A"), step(G + ", B"))),
     ("or, first part", step(G + r", A \vee B", r"\vee", step(G + ", A"))),
     ("or, second part", step(G + r", A \vee B", r"\vee", step(G + ", B")))],
    [("for all", step(G + r", \forall x \, A", r"\forall", step(G + ", A[y/x]"))),
     ("exists", step(G + r", \exists x \, A", r"\exists", step(G + ", A[t/x]"))),
     ("cut", step(G, r"\mathrm{cut}", step(G + ", C"), step(G + r", \neg C")))],
]
NOTE = {"axiom": "literals valid together", "for all": r"$y$ not free in $\Gamma, \forall x \, A$",
        "exists": r"for each term $t$", "cut": r"cut formula $C$"}

ALT = ("Seven small trees in two rows. First row: the axiom Gamma with nothing above the bar, allowed if the literals of "
       "Gamma are valid together; the rule for and, with the premises Gamma, A and Gamma, B and the conclusion Gamma, "
       "A and B; the rule for or, once with the premise Gamma, A and once with the premise Gamma, B, both with the "
       "conclusion Gamma, A or B. Second row: the rule for all, from Gamma, A with y for x to Gamma, for all x A, "
       "where y is not free in the conclusion; the rule exists, from Gamma, A with t for x to Gamma, exists x A, for "
       "each term t; the cut, from Gamma, C and Gamma, not C to Gamma.")


@figure("f13-focl-rules", size=(FULL, 2.05), alt=ALT)
def rules(c):
    W, H = (FULL - 0.12) * 2.54, (2.05 - 0.12) * 2.54
    c.view(0, W, 0, H)
    for r, row in enumerate(RULES):
        y = H - 1.62 if r == 0 else 0.55
        n = len(row)
        ms = [measure(d) for _, d in row]
        free = (W - 0.4 - sum(m["w"] for m in ms)) / n
        x = 0.2 + free / 2
        for (name, _), m in zip(row, ms):
            draw(c, m, x, y)
            c.text((x + m["cx"], y + 1.75 * ROW), name, size="footnotesize", color="muted")
            if name in NOTE:
                c.text((x + m["cx"], y - 0.45), NOTE[name], size="footnotesize", color="muted")
            x += m["w"] + free
