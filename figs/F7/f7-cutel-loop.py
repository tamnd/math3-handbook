"""F7, Chapter 4, fig:cutel-loop. The search for (p → q) → p ⇒ p in LJ, which loops, and in G4ip, which stops.

Left, the sequents that the rules of LJ give from the bottom up, made here with the rules R→ and L→ of
def:cutel-lj: L→ on (p → q) → p keeps the formula in its left premise, so on (p → q) → p ⇒ p → q it gives the same
sequent (the loop), and R→ followed by L→ gives the sequent again with one more copy of p. Right, the failed branch
that `seq -prove "(p → q) → p ⇒ p"` prints (BRANCH), with the rule between each two sequents: L→→ and then R→, after
which no rule of G4ip applies.
"""

from f7cuho import parse, show
from f7cutel import stex
from f7stlc import text_width

from mhb.figlib import FULL, figure

F = parse("(p → q) → p")
assert show(F) == "(p → q) → p" and F[0] == "imp" and F[2] == ("var", "p")
A, B = show(F[1]), show(F[2])      # L→ on A → B: left premise Γ, A → B ⇒ A, right premise Γ, B ⇒ C


def seq(left, right):
    return ", ".join(left) + " ⇒ " + right


def l_imp(left, right):
    """The premises of L→ on F in the sequent left ⇒ right."""
    rest = list(left)
    rest.remove(show(F))
    return seq(left, A), seq(rest + [B], right)


def r_imp(left, right):
    """The premise of R→ in the sequent left ⇒ right, for right = X → Y."""
    a = parse(right)
    assert a[0] == "imp"
    return seq(list(left) + [show(a[1])], show(a[2]))


S0 = seq([show(F)], "p")
S1, S0R = l_imp([show(F)], "p")
assert S1 == "(p → q) → p ⇒ p → q" and S0R == "p ⇒ p"
assert l_imp([show(F)], "p → q")[0] == S1              # the loop
S2 = r_imp([show(F)], "p → q")
S3, _ = l_imp([show(F), "p"], "q")
S4 = r_imp([show(F), "p"], "p → q")
assert (S2, S3, S4) == ("(p → q) → p, p ⇒ q", "(p → q) → p, p ⇒ p → q", "(p → q) → p, p, p ⇒ q")

BRANCH = """\
no derivation, 3 sequents tried; a failed branch:
0  (p → q) → p ⇒ p
1  q → p ⇒ p → q
2  q → p, p ⇒ q
"""
T = [ln.split(None, 1)[1].strip() for ln in BRANCH.splitlines()[1:]]
assert T[0] == S0 and len(T) == 3

H = 2.55
ALT = ("Left, headed LJ: from the bottom, the sequent p to q to p gives p; the rule left arrow leads up to p to q "
       "to p gives p to q, and to the axiom p gives p. From p to q to p gives p to q, the rule left arrow leads "
       "back to the same sequent, drawn as a loop, and right arrow leads up to p to q to p, p gives q; left arrow "
       "leads to p to q to p, p gives p to q; right arrow leads to p to q to p, p, p gives q, and dots go on. "
       "Right, headed G4ip: from the bottom, p to q to p gives p; the rule left arrow arrow leads to q to p gives "
       "p to q; right arrow leads to q to p, p gives q, where no rule applies and the search stops.")


@figure("f7-cutel-loop", size=(FULL, H), alt=ALT)
def loop(c):
    c.view(0, FULL, 0, H)
    xl, y = 1.7, 0.15
    c.text((xl, H - 0.12), "LJ", pos="center", size="footnotesize", color="muted")
    rows = [S0, S1, S2, S3, S4]
    names = [r"\mathrm{L}{\to}", r"\mathrm{R}{\to}", r"\mathrm{L}{\to}", r"\mathrm{R}{\to}"]
    for i, s in enumerate(rows):
        c.label((xl, y + i * 0.42), stex(s), pos="center", size="footnotesize")
    for i, nm in enumerate(names):
        y0 = y + i * 0.42
        c.arrow((xl, y0 + 0.08), (xl, y0 + 0.42 - 0.1), width=0.5)
        c.label((xl + 0.05, y0 + 0.21), nm, pos="right", size="scriptsize", gap=0.5)
    c.label((xl, y + 4 * 0.42 + 0.2), r"\vdots", pos="center", size="footnotesize")
    # the right premise of the first L→, an axiom
    c.label((xl + 1.05, y + 0.42), stex(S0R), pos="center", size="footnotesize", color="muted")
    c.arrow((xl + 0.55, y + 0.08), (xl + 0.95, y + 0.42 - 0.1), width=0.5, color="muted")
    # the loop of L→ on S1
    yl = y + 0.42
    x1 = xl - text_width(stex(S1), "footnotesize") / 2 - 0.06
    c.path([(x1, yl + 0.05), (x1 - 0.25, yl + 0.18), (x1 - 0.35, yl), (x1 - 0.25, yl - 0.18), (x1, yl - 0.05)],
           color="series1", width=0.7, arrow="->", smooth=True)
    c.label((x1 - 0.37, yl), r"\mathrm{L}{\to}", pos="left", size="scriptsize", gap=0.5, color="series1")
    xr = 4.35
    c.text((xr, H - 0.12), "G4ip", pos="center", size="footnotesize", color="muted")
    for i, s in enumerate(T):
        c.label((xr, y + i * 0.42), stex(s), pos="center", size="footnotesize")
    for i, nm in enumerate([r"\mathrm{L}{\to}{\to}", r"\mathrm{R}{\to}"]):
        y0 = y + i * 0.42
        c.arrow((xr, y0 + 0.08), (xr, y0 + 0.42 - 0.1), width=0.5)
        c.label((xr + 0.05, y0 + 0.21), nm, pos="right", size="scriptsize", gap=0.5)
    c.text((xr, y + 2 * 0.42 + 0.25), "no rule applies", pos="center", size="footnotesize", color="muted")
