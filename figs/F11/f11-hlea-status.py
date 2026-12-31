"""F11, Chapter 12, fig:hlea-status. Ten statements of the book, read in Lean.

A table with ten rows in the order of the list in Section 12.2. The first column has the chapter, the second the
statement, the third its status in Lean. The rows form three groups: five false, three trivial, two useful. The program
checks the numbers of the groups and that the rows of a group stand together.
"""

from mhb.figlib import figure

ROWS = [
    ("4", r"$(A = B) \simeq (A \simeq B)$", "false"),
    ("4", r"$(\mathbf{2} = \mathbf{2}) \simeq \mathbf{2}$", "false"),
    ("6", r"$\mathrm{loop} \neq \mathrm{ref\mkern1mu l}$", "false"),
    ("8", r"$\Omega(S^1) \simeq \mathbb{Z}$", "false"),
    ("11", r"$(G = G') \simeq (G \cong G')$", "false"),
    ("2", r"$\alpha \bullet \beta = \beta \bullet \alpha$ on $\Omega^2(A, a)$", "trivial"),
    ("5", r"a type with decidable equality is a set", "trivial"),
    ("10", r"$\sigma : X \to \Omega \Sigma X$ is $2n$-connected", "trivial"),
    ("4", r"$(f \sim g) \to (f = g)$", "useful"),
    ("3", r"$f$ is an equivalence when its fibers are contractible", "useful"),
]
STATUS = [r[2] for r in ROWS]
GROUPS = [("false", "series2"), ("trivial", "muted"), ("useful", "series1")]
assert [STATUS.count(g) for g, _ in GROUPS] == [5, 3, 2]
assert STATUS == sorted(STATUS, key=[g for g, _ in GROUPS].index)

ROWH, HEAD = 0.235, 0.27
X = [0.0, 0.7, 4.1, 5.0]
W, H = X[-1], HEAD + ROWH * len(ROWS)
ALT = ("A table with the columns chapter, statement and in Lean. False: univalence from Chapter 4, two elements in "
       "2 = 2 from Chapter 4, loop is not refl from Chapter 6, the loops of the circle are the integers from Chapter 8, "
       "equality of groups is isomorphism from Chapter 11. Trivial: Eckmann-Hilton from Chapter 2, a type with "
       "decidable equality is a set from Chapter 5, sigma is 2n-connected from Chapter 10. Useful: function "
       "extensionality from Chapter 4, equivalences by contractible fibers from Chapter 3.")


@figure("f11-hlea-status", size=(W, H), alt=ALT)
def status(c):
    c.view(0, W, 0, H)
    y = H - HEAD / 2
    for x, w in ((X[0] + 0.35, "chapter"), (X[1] + 0.1, "statement"), ((X[2] + X[3]) / 2, "in Lean")):
        c.text((x, y), w, pos="right" if w == "statement" else "center", size="scriptsize", color="muted")
    top = H - HEAD
    for i, (ch, st, _) in enumerate(ROWS):
        ym = top - (i + 0.5) * ROWH
        c.text(((X[0] + X[1]) / 2, ym), ch, size="scriptsize")
        c.text((X[1] + 0.1, ym), st, pos="right", size="scriptsize")
    for g, col in GROUPS:
        i, n = STATUS.index(g), STATUS.count(g)
        y1, y0 = top - i * ROWH, top - (i + n) * ROWH
        c.region([(X[2], y0), (X[3], y0), (X[3], y1), (X[2], y1)], color=col)
        c.text(((X[2] + X[3]) / 2, (y0 + y1) / 2), g, size="footnotesize")
        c.path([(0, y1), (W, y1)], color="muted", width=0.5)
