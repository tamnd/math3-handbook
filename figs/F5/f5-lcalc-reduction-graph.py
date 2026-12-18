"""F5, Chapter 5, fig:lcalc-reduction-graph. All the reductions of one term, and a term with no normal form.

Left: the reduction graph of (λx. x x)((λy. y) z), every term it reduces to and every one-step reduction between them:
6 terms and 7 steps, all ending in z z. The normal-order path, which contracts the outer redex first and so copies the
inner one, takes 3 steps; the applicative-order path takes 2. Right: Omega = (λx. x x)(λx. x x) reduces only to
itself, and (λx. y) Omega reduces to y in one step by normal order and to itself by applicative order. The program
builds the graph with l_reducts (f5kit, after examples/F5/lambda) and checks the counts and the strategies, as
TestGraph and TestOmega of the Go package do.
"""

from f5kit import l_equal, l_normalize, l_parse, l_reducts, l_std, l_step, l_str

from mhb.figlib import FULL, figure

M = l_parse("(λx. x x) ((λy. y) z)")
terms, edges, todo = [M], [], [M]
while todo:
    t = todo.pop(0)
    i = next(k for k, u in enumerate(terms) if l_equal(u, t))
    for u in l_reducts(t):
        js = [k for k, v in enumerate(terms) if l_equal(v, u)]
        if not js:
            terms.append(u)
            todo.append(u)
            js = [len(terms) - 1]
        edges.append((i, js[0]))
assert len(terms) == 6 and len(edges) == 7
assert l_normalize(M)[1] == 3 and l_normalize(M, applicative=True)[1] == 2

OMEGA = l_std("Omega")
assert l_reducts(OMEGA) == [OMEGA] or all(l_equal(u, OMEGA) for u in l_reducts(OMEGA))
KO = l_std("(λx. y) Omega")
assert l_normalize(KO, limit=1)[1] == 1 and l_normalize(KO, limit=1000, applicative=True) is None
assert l_equal(l_step(KO, applicative=True)[0], KO)

POS = {"(λx. x x) ((λy. y) z)": (3.0, 0.0), "(λy. y) z ((λy. y) z)": (1.2, -1.1),
       "(λx. x x) z": (4.8, -1.65), "z ((λy. y) z)": (0.2, -2.2), "(λy. y) z z": (2.2, -2.2), "z z": (3.0, -3.3)}
NAME = {l_str(t): i for i, t in enumerate(terms)}
assert set(NAME) == set(POS)
NORMAL = [M]
while (r := l_step(NORMAL[-1])):
    NORMAL.append(r[0])
APPL = [M]
while (r := l_step(APPL[-1], applicative=True)):
    APPL.append(r[0])
NE = {(l_str(a), l_str(b)) for a, b in zip(NORMAL, NORMAL[1:])}
AE = {(l_str(a), l_str(b)) for a, b in zip(APPL, APPL[1:])}

ALT = ("Left: six terms joined by seven arrows. From the top term, lambda x. x x applied to (lambda y. y) z, one arrow "
       "goes left to the term with the argument copied, and one right to (lambda x. x x) z. The copied term has two "
       "arrows down, one for each copy of the inner redex, and all paths end at z z at the bottom. The left path is "
       "marked normal order, three steps; the right path applicative order, two steps. Right: Omega with an arrow "
       "back to itself, and (lambda x. y) Omega with an arrow to y, marked normal, and a loop back to itself, "
       "marked applicative.")


def tex(s):
    return l_str(l_parse(s), tex=True)


@figure("f5-lcalc-reduction-graph", size=(FULL, 2.6), alt=ALT)
def graph(c):
    c.view(-1.4, 10.4, -3.6, 0.35)
    for a, b in edges:
        sa, sb = l_str(terms[a]), l_str(terms[b])
        (xa, ya), (xb, yb) = POS[sa], POS[sb]
        normal, appl = (sa, sb) in NE, (sa, sb) in AE
        color = "accent" if normal else ("ink" if appl else "muted")
        c.arrow((xa + 0.12 * (xb - xa), ya - 0.2), (xb - 0.12 * (xb - xa), yb + 0.2), color=color,
                width=0.8 if normal or appl else 0.5, dash="dashed" if appl and not normal else "solid")
    for s, (x, y) in POS.items():
        c.label((x, y), tex(s), pos="center", size="footnotesize")
    c.text((-0.2, -1.05), "normal order, 3 steps", pos="left", size="scriptsize", color="accent")
    c.text((4.1, -0.72), "applicative order, 2 steps", pos="right", size="scriptsize", color="ink")
    # Omega and (λx. y) Omega
    c.label((8.3, -0.3), r"\Omega", pos="center", size="footnotesize")
    c.arc((8.62, -0.3), 0.17, 200, 160, color="muted", width=0.5, arrow="->")
    c.label((8.3, -1.6), r"(\lambda x.\,y)\,\Omega", pos="center", size="footnotesize")
    c.arc((9.05, -1.6), 0.17, 200, 160, color="ink", width=0.5, arrow="->", dash="dashed")
    c.text((9.25, -1.6), "applicative", pos="right", size="scriptsize", color="ink")
    c.arrow((8.3, -1.8), (8.3, -2.95), color="accent", width=0.8)
    c.label((8.3, -3.2), "y", pos="center", size="footnotesize")
    c.text((8.4, -2.4), "normal", pos="right", size="scriptsize", color="accent")
