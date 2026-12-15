"""F2, Chapter 4, fig:psc-lindenbaum. The first six steps of the proof of Lindenbaum's lemma for Gamma = {p or q, not
p} and the list p, not p, q, not q, q -> p, r. A formula is added when the set stays consistent and skipped otherwise.

The program decides each step by satisfiability over the variables p, q, r (a finite set of formulas is consistent
exactly when it is satisfiable, by soundness and completeness) and checks the outcome given in the text.
"""

import itertools

from mhb.figlib import FULL, figure

VARS = ["p", "q", "r"]
ASSIGN = [dict(zip(VARS, r)) for r in itertools.product((0, 1), repeat=3)]


def sat(fs):
    return any(all(f(v) for f in fs) for v in ASSIGN)


FORM = {
    r"p \vee q": lambda v: v["p"] | v["q"],
    r"\neg p": lambda v: 1 - v["p"],
    "p": lambda v: v["p"],
    "q": lambda v: v["q"],
    r"\neg q": lambda v: 1 - v["q"],
    r"q \to p": lambda v: (1 - v["q"]) | v["p"],
    "r": lambda v: v["r"],
}
GAMMA = [r"p \vee q", r"\neg p"]
LIST = ["p", r"\neg p", "q", r"\neg q", r"q \to p", "r"]
REASON = {
    "p": r"\text{with } \neg p\text{: } \bot",
    r"\neg p": r"\text{in } \Gamma_1 \text{ already}",
    "q": r"p = 0, \ q = 1",
    r"\neg q": r"\text{with } q\text{: } \bot",
    r"q \to p": r"\text{with } q, \neg p\text{: } \bot",
    "r": r"p = 0, \ q = r = 1",
}
cur = list(GAMMA)
ADDED = []
for f in LIST:
    ok = sat([FORM[g] for g in cur + [f]])
    ADDED.append(ok)
    if ok and f not in cur:
        cur.append(f)
assert ADDED == [False, True, True, False, False, True]
assert cur == [r"p \vee q", r"\neg p", "q", "r"]

ALT = ("Six columns, one for each formula of the list: p, not p, q, not q, q implies p, r. Under each formula is its "
       "fate. p is crossed out, since with not p it gives falsum. Not p is added, as it is already in the set. q is "
       "added, with the assignment p equal to 0, q equal to 1. Not q is crossed out, since with q it gives falsum. q "
       "implies p is crossed out, since with q and not p it gives falsum. r is added, with p equal to 0 and q and r "
       "equal to 1. A bar at the bottom shows Gamma 0 up to Gamma 6, from p or q, not p to p or q, not p, q, r.")


@figure("f2-psc-lindenbaum", size=(FULL, 1.45), alt=ALT)
def lindenbaum(c):
    W, H = (FULL - 0.12) * 2.54, (1.45 - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx = 1.25, 2.0
    yf, ys, yr, yb = H - 0.35, H - 0.95, H - 1.5, 0.95
    c.text((0.05, yf), "list", pos="right", size="footnotesize", color="muted", gap=0)
    c.text((0.05, ys), "step", pos="right", size="footnotesize", color="muted", gap=0)
    for n, (f, ok) in enumerate(zip(LIST, ADDED)):
        x = x0 + (n + 0.5) * dx
        col = "accent" if ok else "muted"
        c.label((x, yf), rf"\varphi_{n} = {f}", pos="center", size="small", color="ink")
        if ok:
            c.rounded_rect(x - 0.55, ys - 0.22, x + 0.55, ys + 0.22, 0.1, color="accent", width=0.5)
            c.text((x, ys), "added", size="footnotesize", color="accent")
        else:
            c.text((x, ys), "skipped", size="footnotesize", color="muted")
            c.segment((x - 0.5, yf - 0.05), (x + 0.5, yf + 0.05), color="muted", width=0.6)
        c.label((x, yr), REASON[f], pos="center", size="footnotesize", color=col)
        c.segment((x0 + n * dx, yb - 0.25), (x0 + n * dx, yb + 0.25), color="ink", width=0.4)
        if ok:
            c.region([(x0 + n * dx, yb - 0.2), (x0 + (n + 1) * dx, yb - 0.2), (x0 + (n + 1) * dx, yb + 0.2),
                      (x0 + n * dx, yb + 0.2)], color="accent")
        c.label((x, yb), rf"\Gamma_{n + 1}", pos="center", size="footnotesize")
    c.segment((x0 + 6 * dx, yb - 0.25), (x0 + 6 * dx, yb + 0.25), color="ink", width=0.4)
    c.segment((x0, yb - 0.2), (x0 + 6 * dx, yb - 0.2), color="ink", width=0.4)
    c.segment((x0, yb + 0.2), (x0 + 6 * dx, yb + 0.2), color="ink", width=0.4)
    c.label((0.05, yb), r"\Gamma_0 \subseteq", pos="right", size="footnotesize", gap=0)
    c.label((x0, 0.3), r"\Gamma_0 = \{p \vee q, \neg p\}", pos="right", size="small", gap=0)
    c.label((x0 + 6 * dx, 0.3), r"\Gamma_6 = \{p \vee q, \neg p, q, r\}", pos="left", size="small", gap=0,
            color="accent")
