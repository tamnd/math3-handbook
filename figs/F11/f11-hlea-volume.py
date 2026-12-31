"""F11, Chapter 12, fig:hlea-volume. The main results of the volume by the axioms of their proofs.

Rows are the chapters 1 to 11, columns are: no axiom, function extensionality, univalence. The program checks that each
chapter has an entry, and that function extensionality itself stands in the column of univalence.
"""

from mhb.figlib import figure

ROWS = [                                      # chapter, no axiom, function extensionality, univalence
    (1, ["path induction", "choice of functions"], [], []),
    (2, [r"paths in $\Sigma$-types", "Eckmann-Hilton"], [], []),
    (3, ["contractible fibers", "identity theorem"], [], []),
    (4, [], ["being an equivalence", "is a property"], ["function extensionality", r"$\mathcal{U}$ is no set"]),
    (5, ["Hedberg"], [r"levels of $\Pi$-types"], [r"the type of $n$-types"]),
    (6, [r"$S^1 \simeq \Sigma \mathbf{2}$"], [r"maps out of $S^1$", "and of pushouts"],
     [r"$\mathrm{loop} \neq \mathrm{ref\mkern1mu l}$", "flattening"]),
    (7, [], ["connected joins"], ["images, quotients"]),
    (8, [], [], [r"$\Omega(S^1) \simeq \mathbb{Z}$, bouquets"]),
    (9, [], [], ["coverings, Hopf fibration", "long exact sequence"]),
    (10, [], [], [r"Freudenthal, $\pi_n(S^n) \cong \mathbb{Z}$"]),
    (11, ["structure identity principle"], [], ["isomorphic groups are equal"]),
]
assert [r[0] for r in ROWS] == list(range(1, 12)) and all(any(r[1:]) for r in ROWS)
assert "function extensionality" in ROWS[3][3]

LINE, PADY, HEAD = 0.142, 0.07, 0.26
X = [0.0, 0.4, 2.0, 3.45, 5.2]
HEIGHT = [LINE * max(len(x) for x in r[1:]) + PADY for r in ROWS]
W, H = X[-1], HEAD + sum(HEIGHT)
ALT = ("A table with the chapters 1 to 11 as rows and three columns: no axiom, function extensionality, univalence. "
       "The results of Chapters 1 to 3 stand in the first column. Chapter 4 has entries in the second and the third. "
       "Chapters 5 and 6 have entries in all three. Chapter 7 has entries in the second and the third. The results of "
       "Chapters 8 to 10 stand in the third column. Chapter 11 has the structure identity principle in the first and "
       "the equality of isomorphic groups in the third.")


@figure("f11-hlea-volume", size=(W, H), alt=ALT)
def volume(c):
    c.view(0, W, 0, H)
    for i, w in enumerate(("no axiom", "function extensionality", "univalence")):
        c.text(((X[i + 1] + X[i + 2]) / 2, H - HEAD / 2), w, size="scriptsize", color="muted")
    y1 = H - HEAD
    for r, h in zip(ROWS, HEIGHT):
        y0 = y1 - h
        c.path([(0, y1), (W, y1)], color="light", width=0.4)
        c.text((X[1] / 2, (y0 + y1) / 2), str(r[0]), size="scriptsize")
        for i, words in enumerate(r[1:]):
            if words:
                c.region([(X[i + 1], y0), (X[i + 2], y0), (X[i + 2], y1), (X[i + 1], y1)],
                         color=("muted", "muted", "accent")[i])
            for j, t in enumerate(words):
                y = (y0 + y1) / 2 + ((len(words) - 1) / 2 - j) * LINE
                c.text(((X[i + 1] + X[i + 2]) / 2, y), t, size="scriptsize")
        y1 = y0
    for x in X[1:-1]:
        c.path([(x, 0), (x, H)], color="light", width=0.4)
