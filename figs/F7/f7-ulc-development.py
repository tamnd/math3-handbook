"""F7, Chapter 1, fig:ulc-development. The complete development of (λx.x((λy.y)x))((λz.z)w).

The term has three redexes: the whole term, (λy.y)x inside the function, and the argument (λz.z)w. The complete
development M* contracts all three, from the inside out: first (λy.y)x, then (λz.z)w, then the root. No step makes a new
copy of a redex that is still to be contracted, so three steps reach M* = ww. The program finds the redexes with
f7kit.redexes, contracts them in this order, and checks each term, and that the last one is f7kit.develop(M), as
ExampleDevelop and ExampleContract print.
"""

from f7kit import contract, develop, half_width, key, parse, redexes, show, term_node

from mhb.figlib import FULL, figure

M = parse("(λx.x((λy.y)x))((λz.z)w)")
assert redexes(M) == ["", "fba", "a"]
STEPS = [M]
for p in ["fba", "a", ""]:   # inside out: the inner redex, the argument, the root
    STEPS.append(contract(STEPS[-1], p))
TEXT = [show(n) for n in STEPS]
assert TEXT == ["(λx.x((λy.y)x))((λz.z)w)", "(λx.xx)((λz.z)w)", "(λx.xx)w", "ww"]
assert key(STEPS[-1]) == key(develop(M))

LABELS = [r"(\lambda y.y)x", r"(\lambda z.z)w", r"\text{the root}"]
H = 1.15
X = [1.01, 2.925, 4.23, 5.03]   # boxes 1.96, 1.31, 0.74 and 0.30 wide with gaps of 0.28
ALT = ("Four terms in a row joined by three arrows. (λx.x((λy.y)x))((λz.z)w), then (λx.xx)((λz.z)w), then (λx.xx)w, "
       "then ww. Above the arrows are the redexes they contract: (λy.y)x, then (λz.z)w, then the root. The last box, ww, "
       "is marked as M star.")


@figure("f7-ulc-development", size=(FULL, H), alt=ALT)
def development(c):
    c.view(0, FULL, 0, H)
    y = 0.5
    for i, x in enumerate(X):
        term_node(c, (x, y), TEXT[i], color="accent" if i == 3 else "ink")
    for i in range(3):
        a = X[i] + half_width(TEXT[i]) + 0.04
        b = X[i + 1] - half_width(TEXT[i + 1]) - 0.04
        c.arrow((a, y), (b, y), width=0.6)
        if i < 2:
            c.label(((a + b) / 2, y + 0.28), LABELS[i], pos="center", size="scriptsize", color="muted")
        else:
            c.text(((a + b) / 2, y + 0.28), "root", pos="center", size="scriptsize", color="muted")
    c.label((X[3], y - 0.32), "M^*", pos="center", color="accent")
    c.label((X[0], y - 0.32), "M", pos="center")
