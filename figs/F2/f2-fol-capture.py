"""F2, Chapter 5, fig:fol-capture. Substitution with and without capture: the free x in there exists y (x < y)
replaced by the term y, first naively and then after renaming the bound y to z.

The program performs both substitutions on the formulas as token lists and checks the results: the naive one gives
there exists y (y < y), false in each strict order, and the safe one gives there exists z (y < z), true at y = a in
the order on {0, 1, 2, 3} exactly when a is not 3.
"""

from mhb.figlib import FULL, figure


def subst_naive(tokens, x, t):
    return [t if tok == x else tok for tok in tokens]


PHI = ["Ey", "(", "x", "<", "y", ")"]
NAIVE = subst_naive(PHI, "x", "y")
RENAMED = ["Ez", "(", "x", "<", "z", ")"]
SAFE = subst_naive(RENAMED, "x", "y")
assert NAIVE == ["Ey", "(", "y", "<", "y", ")"] and SAFE == ["Ez", "(", "y", "<", "z", ")"]
U = range(4)
assert not any(b < b for b in U)                                       # the naive result is false
assert [any(a < z for z in U) for a in U] == [True, True, True, False]  # the safe result: y is not the greatest

ALT = ("Two columns. Left, titled naive: the formula there exists y (x less than y), an arrow labelled replace x by "
       "y, and the result there exists y (y less than y), in which the new y is in the accent colour with an arc to "
       "the quantifier there exists y that captures it; the result is false in each strict order. Right, titled "
       "rename first: there exists y (x less than y), an arrow labelled rename y to z, there exists z (x less than "
       "z), an arrow labelled replace x by y, and there exists z (y less than z), in which the new y stays free.")

H_IN = 2.0
TEX = {"Ey": r"\exists y", "Ez": r"\exists z", "<": "<"}
STEP = {"Ey": 0.55, "Ez": 0.55, "(": 0.2, ")": 0.2, "<": 0.42}


def formula(c, x, y, tokens, hot=None):
    """Write the tokens from x on, and return the centre of each token. hot is the index of a token in accent."""
    xs = []
    for i, tok in enumerate(tokens):
        w = STEP.get(tok, 0.26)
        xs.append(x + w / 2)
        c.label((x + w / 2, y), TEX.get(tok, tok), pos="center", size="small",
                color="accent" if i == hot else "ink")
        x += w
    return xs


@figure("f2-fol-capture", size=(FULL, H_IN), alt=ALT)
def capture(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    c.text((3.1, H - 0.3), "naive", pos="center", size="small", color="muted")
    c.text((9.7, H - 0.3), "rename first", pos="center", size="small", color="muted")
    c.segment((6.4, 0.2), (6.4, H - 0.2), color="light", width=0.5)
    # left
    formula(c, 2.3, 3.6, PHI)
    c.arrow((3.1, 3.25), (3.1, 2.15), color="muted", width=0.5)
    c.label((3.25, 2.7), r"\text{replace } x \text{ by } y", pos="right", size="scriptsize", color="muted", gap=0)
    xs = formula(c, 2.3, 1.7, NAIVE, hot=2)
    m, r = (xs[0] + 0.1 + xs[2]) / 2, (xs[2] - xs[0] - 0.1) / 2
    c.arc((m, 1.95), r, 0, 180, color="accent", width=0.6, arrow="->")
    c.text((3.1, 0.85), "captured: false in each strict order", pos="center", size="scriptsize", color="accent")
    # right
    formula(c, 8.9, 3.95, PHI)
    c.arrow((9.7, 3.65), (9.7, 3.05), color="muted", width=0.5)
    c.label((9.85, 3.35), r"\text{rename } y \text{ to } z", pos="right", size="scriptsize", color="muted", gap=0)
    formula(c, 8.9, 2.7, RENAMED)
    c.arrow((9.7, 2.4), (9.7, 1.8), color="muted", width=0.5)
    c.label((9.85, 2.1), r"\text{replace } x \text{ by } y", pos="right", size="scriptsize", color="muted", gap=0)
    formula(c, 8.9, 1.45, SAFE)
    c.label((9.7, 0.6), r"\text{the new } y \text{ stays free}", pos="center", size="scriptsize", color="muted")
