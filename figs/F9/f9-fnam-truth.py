"""F9, Chapter 5, fig:fnam-truth. The conditions that force a statement, and a generic path that meets them."""

from itertools import product

from mhb.figlib import FULL, figure, tint

DEPTH = 5
NODES = ["".join(s) for n in range(DEPTH + 1) for s in product("01", repeat=n)]
ROOTS = ["000", "011", "10"]                 # the weakest conditions that force the statement
PATH = "01101"
P = "011"


def forces(s):
    return any(s.startswith(r) for r in ROOTS)


for s in NODES:
    if len(s) < DEPTH:                       # the rule: forced by s if and only if forced by both next conditions
        assert forces(s) == (forces(s + "0") and forces(s + "1"))
assert forces(P) and PATH.startswith(P) and not forces(P[:-1])

ALT = ("The binary tree of the sequences of 0 and 1 down to length 5, with the condition 1 at the top. Three subtrees are "
       "shaded. A thick coloured path G goes from the top to the bottom. It enters the middle shaded subtree at its top "
       "node p and stays in it. The shaded subtree of p has the label: p forces phi.")


def place(s):
    x = sum((1 if b == "1" else -1) * 2.0 / 2 ** k for k, b in enumerate(s))
    return x, -0.62 * len(s)


@figure("f9-fnam-truth", size=(FULL * 0.72, 2.1), alt=ALT)
def truth(c):
    for r in ROOTS:
        x, y = place(r)
        l, b = place(r + "0" * (DEPTH - len(r)))
        c.polygon([(x, y + 0.2), (2 * x - l + 0.14, b - 0.2), (l - 0.14, b - 0.2)], color="accent", width=0.5,
                  fill=tint("accent", 0.85))
    for s in NODES[1:]:
        on = PATH.startswith(s)
        c.segment(place(s[:-1]), place(s), color="accent" if on else "muted", width=1.8 if on else 0.5)
    for s in NODES:
        on = PATH.startswith(s)
        c.point(place(s), r=1.9 if on else 1.0, color="accent" if on else "muted")
    c.label(place(""), r"\mathbb{1}", pos="above", size="footnotesize", gap=4)
    x, y = place(P)
    c.point((x, y), r=2.8, color="accent")
    c.label((x, y), "p", pos="right", size="footnotesize", gap=6)
    c.label(place(PATH), "G", pos="below", size="footnotesize", color="accent", gap=9)
    x, y = place("10")
    c.label((x + 0.25, y + 0.1), r"\text{forces } \varphi", pos="above right", size="footnotesize", gap=3)
