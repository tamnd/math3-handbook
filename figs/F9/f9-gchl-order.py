"""F9, Chapter 3, fig:gchl-order. Two sets x and y are compared by the stage, then by the formula, then by the parameters."""

from mhb.figlib import FULL, figure, tint

FORMULAS = 6
PHI_X, PHI_Y = 2, 4                            # the places of the first formulas of x and y in the list, panel 2
PLACES = {"p": 0, "q": 1, "r": 2, "s": 3}      # the order of four elements of the stage L_alpha, panel 3
A_X, A_Y = ("p", "q", "s"), ("p", "r", "q")
assert PHI_X < PHI_Y < FORMULAS
FIRST = next(k for k in range(3) if A_X[k] != A_Y[k])
assert FIRST == 1 and PLACES[A_X[FIRST]] < PLACES[A_Y[FIRST]]

ALT = ("Three panels with the titles 1 stage, 2 formula, 3 parameters. In the first, three nested boxes stand for stages. "
       "The dot x is in the second box, and the dot y is only in the third. In the second panel x and y are new in the "
       "same stage. Arrows lead from them to a list of formulas, x to an earlier one than y. In the third panel both "
       "have the same formula, and the parameters are p, q, s for x and p, r, q for y. The second entries are framed, "
       "since they are the first ones that differ.")


@figure("f9-gchl-order", size=(FULL * 0.95, 2.1), alt=ALT)
def order(c):
    top = 3.35
    for x, words in ((1.45, "1. the stage"), (5.05, "2. the formula"), (8.6, "3. the parameters")):
        c.text((x, top), words, pos="center", size="footnotesize")
    # Panel 1: nested stages, drawn from one corner.
    for k, fill in ((3, 0.93), (2, 0.86), (1, 0.75)):
        c.polygon([(0, 0), (0.97 * k, 0), (0.97 * k, 0.93 * k), (0, 0.93 * k)], fill=tint("accent", fill), color="ink",
                  width=0.6)
    c.point((1.45, 0.95), r=2.0)
    c.label((1.45, 0.95), "x", pos="above", size="footnotesize", gap=4)
    c.point((2.42, 1.75), r=2.0)
    c.label((2.42, 1.75), "y", pos="above", size="footnotesize", gap=4)
    # Panel 2: one list of formulas.
    for k in range(FORMULAS):
        y = 2.62 - 0.5 * k
        hit = k in (PHI_X, PHI_Y)
        c.label((5.95, y), r"\varphi_{%d}" % k, pos="center", size="footnotesize", color="accent" if hit else "ink")
    c.label((5.95, 2.62 - 0.5 * FORMULAS), r"\vdots", pos="center", size="footnotesize")
    for name, k, y in (("x", PHI_X, 2.0), ("y", PHI_Y, 0.8)):
        c.point((4.2, y), r=2.0)
        c.label((4.2, y), name, pos="left", size="footnotesize", gap=4)
        c.arrow((4.36, y + (2.62 - 0.5 * k - y) * 0.1), (5.66, 2.62 - 0.5 * k), color="accent", width=0.7)
    # Panel 3: the same formula, two sequences of parameters.
    for name, a, y in (("x", A_X, 2.05), ("y", A_Y, 0.95)):
        c.label((7.35, y), name, pos="center", size="footnotesize")
        c.label((7.85, y), r"\varphi", pos="center", size="footnotesize", color="accent")
        for k, e in enumerate(a):
            c.label((8.55 + 0.55 * k, y), e, pos="center", size="footnotesize")
    u = 8.55 + 0.55 * FIRST
    c.polygon([(u - 0.24, 0.62), (u + 0.24, 0.62), (u + 0.24, 2.38), (u - 0.24, 2.38)], color="accent", width=0.8)
    c.label((8.6, 0.12), r"p <_\alpha q <_\alpha r <_\alpha s", pos="center", size="scriptsize")
