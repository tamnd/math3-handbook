"""F5, Chapter 10, fig:ahier-truth. True sentences sorted by the level of their prefix.

Each sentence is a prefix of unbounded quantifiers in front of a bounded formula; alg:ahier-classify reads its
level from the prefix. The band below spans all the columns: Tr meets every level. The program checks each level,
the witness of the Sigma_1 sentence, and each sentence on its numbers below 30 as a sanity check.
"""

from f5ahier import classify

from mhb.figlib import FULL, figure, tint

N = 30
SENTENCES = [
    (r"\exists x \, (x \cdot x = 4)", "E", ("Sigma", 1), any(x * x == 4 for x in range(N))),
    (r"\forall x \, (0 + x = x)", "A", ("Pi", 1), all(0 + x == x for x in range(N))),
    (r"\exists x \, \forall y \, (x \le y)", "EA", ("Sigma", 2), all(0 <= y for y in range(N))),
    (r"\forall x \, \exists y \, (x < y)", "AE", ("Pi", 2), all(x < x + 1 for x in range(N))),
    (r"\exists x \, \forall y \, \exists z \, (x + y < z)", "EAE", ("Sigma", 3),
     all(any(0 + y < z for z in range(2 * N)) for y in range(N))),
]
for _, prefix, level, true in SENTENCES:
    assert classify(prefix) == level and true

ALT = ("Three columns, for levels 1, 2 and 3. Level 1: exists x with x times x equal to 4, a Sigma_1 sentence, and "
       "for all x, 0 plus x equals x, a Pi_1 sentence. Level 2: exists x for all y, x at most y, Sigma_2, and for "
       "all x exists y, x less than y, Pi_2. Level 3: exists x for all y exists z with x plus y less than z, "
       "Sigma_3. A band below all three columns is marked Tr.")

CX = [0.0, 3.9, 7.8]


@figure("f5-ahier-truth", size=(FULL, 1.7), alt=ALT)
def truth(c):
    c.view(-1.9, 9.8, -1.75, 1.35)
    for n in (1, 2, 3):
        c.label((CX[n - 1], 1.15), rf"\text{{level }} {n}", pos="center", size="footnotesize", color="muted")
    row = {1: 0, 2: 0, 3: 0}
    for tex, _, (kind, n), _ in SENTENCES:
        y = 0.55 - 0.65 * row[n]
        row[n] += 1
        c.rounded_rect(CX[n - 1] - 1.75, y - 0.25, CX[n - 1] + 1.75, y + 0.25, 0.1, color="ink", width=0.4,
                       fill=tint("accent", 0.9) if kind == "Sigma" else "white")
        c.label((CX[n - 1] + 0.15, y), tex, pos="center", size="scriptsize")
        c.label((CX[n - 1] - 1.65, y), rf"\{kind}_{n}", pos="right", size="scriptsize", color="accent")
    c.rounded_rect(-1.8, -1.6, 9.7, -1.05, 0.12, color="accent", width=0.5, dash="dashed")
    c.label((3.95, -1.33), r"\mathrm{Tr} \text{ meets every level and lies in none}", pos="center",
            size="scriptsize", color="accent")
