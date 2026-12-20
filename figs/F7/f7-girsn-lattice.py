"""F7, Chapter 6, fig:girsn-lattice. The candidates between N0 and SN, with sample terms.

Nested boxes: all terms, SN, the candidate N0 → N0 and the least candidate N0. The program checks with f7kit what a
finite reduction can show. Ω reduces to itself. The terms of N0 are in normal form or reduce to one, and their normal
forms are not abstractions. The terms of N0 → N0 send the variable x, a member of N0, to a term whose normal form is
not an abstraction. The term λx.λy.y sends x to λy.y, an abstraction, so it is in SN but not in N0 → N0.
"""

from f7kit import key, parse, reduce

from mhb.figlib import FULL, figure


def nf(s, limit=20):
    trace, normal = reduce("normal", parse(s), limit)
    assert normal, s
    return trace[-1]


OMEGA = parse("(λx.xx)(λx.xx)")
TRACE, NORMAL = reduce("normal", OMEGA, 3)
assert not NORMAL and all(key(t) == key(OMEGA) for t in TRACE)
N0 = ["x", "x(λy.y)", "(λy.y)x"]
ARROW = ["λy.y", "λx.xx"]
SN_ONLY = ["λx.λy.y"]
assert all(nf(s)[0] != "lam" for s in N0)
assert all(nf(f"({s})x")[0] != "lam" for s in ARROW)
assert all(nf(f"({s})x")[0] == "lam" for s in SN_ONLY)

TEX = {"x": "x", "x(λy.y)": r"x\,(\lambda y.y)", "(λy.y)x": r"(\lambda y.y)\,x", "λy.y": r"\lambda y.y",
       "λx.xx": r"\lambda x.x\,x", "λx.λy.y": r"\lambda x.\lambda y.y"}
H = 1.85
ALT = ("Four nested boxes. The outer box holds all terms, with Omega outside SN. Inside it the box SN holds lambda x "
       "dot lambda y dot y. Inside SN the box N0 to N0 holds lambda y dot y and lambda x dot x x. The innermost box "
       "N0 holds x, x applied to lambda y dot y, and lambda y dot y applied to x.")


@figure("f7-girsn-lattice", size=(FULL, H), alt=ALT)
def lattice(c):
    c.view(0, FULL, 0, H)
    boxes = [(0.02, 0.02, FULL - 0.02, H - 0.02, "muted"), (0.25, 0.12, FULL - 0.75, H - 0.12, "series1"),
             (0.5, 0.22, FULL - 1.9, H - 0.36, "series2"), (0.75, 0.32, FULL - 3.05, H - 0.6, "series3")]
    for x0, y0, x1, y1, col in boxes:
        c.rounded_rect(x0, y0, x1, y1, 0.06, color=col, width=0.6)
    c.text((FULL - 0.4, H - 0.2), "all terms", pos="center", size="scriptsize", color="muted")
    c.label((FULL - 0.4, H / 2), r"\Omega", pos="center", size="footnotesize")
    c.label((FULL - 0.95, H - 0.27), r"\mathrm{SN}", pos="center", size="scriptsize", color="series1")
    c.label((FULL - 1.3, H / 2), TEX[SN_ONLY[0]], pos="center", size="footnotesize")
    c.label((FULL - 2.25, H - 0.5), r"\mathrm{N}_0 \to \mathrm{N}_0", pos="center", size="scriptsize",
            color="series2")
    for s, y in zip(ARROW, (H / 2 + 0.15, H / 2 - 0.2)):
        c.label((FULL - 2.47, y), TEX[s], pos="center", size="footnotesize")
    c.label((1.0, H - 0.73), r"\mathrm{N}_0", pos="center", size="scriptsize", color="series3")
    for s, y in zip(N0, (H / 2 + 0.1, H / 2 - 0.15, H / 2 - 0.4)):
        c.label((1.45, y), TEX[s], pos="center", size="footnotesize")
