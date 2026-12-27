"""F13, Chapter 7, fig:dial-realizability. The evidence for each kind of formula: numbers of programs, typed terms, and
witnesses with challenges.
"""

from mhb.figlib import FULL, figure, tint

HEAD = ["formula", "Kleene: a number", "modified: terms", "Gödel: witness", "challenge"]
ROWS = [
    (r"t = u", "any, if it is true", "none", "none", "none"),
    (r"A \wedge B", r"$\langle a, b \rangle$", r"$s, t$", r"$u, v$", r"$x, y$"),
    (r"A \vee B", r"$\langle 0, a \rangle$ or $\langle 1, b \rangle$", r"side $z$ and $s, t$", r"side $z$ and $u, v$", r"$x, y$"),
    (r"A \rightarrow B", r"program: $a \mapsto b$", r"function: $s \mapsto t$", r"$V \colon u \mapsto v$, $X$", r"$u, y$"),
    (r"\forall z \, A", r"program: $n \mapsto a$", r"function: $z \mapsto s$", r"$U \colon z \mapsto u$", r"$z, x$"),
    (r"\exists z \, A", r"$\langle n, a \rangle$", r"$z, s$", r"$z, u$", r"$x$"),
]
assert all(len(r) == len(HEAD) for r in ROWS)
XS = [0.2, 1.95, 5.05, 8.25, 11.5]

HI = 2.0
ALT = ("A table with five columns: formula, a number in the sense of Kleene, terms in the modified sense, and witness and challenge in the "
       "sense of Gödel. Equation: any number if it is true, no terms, no witness, no challenge. A and B: a pair, two "
       "lists, both witnesses, both challenges. A or B: a pair with 0 or 1 in front, a side with both lists, a side with both "
       "witnesses, both challenges. If A then B: a program, a function, the function V with the function X, and as the challenge a "
       "witness u of A with a challenge y to B. For all z: a program, a function, a function U, and as the challenge z with x. There is "
       "a z: a pair, the term z with a list, z with a witness, a challenge x.")


@figure("f13-dial-realizability", size=(FULL, HI), alt=ALT)
def realizability(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    dy = H / (len(ROWS) + 1)
    c.polygon([(XS[3] - 0.15, 0.02), (W, 0.02), (W, H), (XS[3] - 0.15, H)], fill=tint("accent", 0.9), color=tint("accent", 0.9), width=0.2)
    for x, h in zip(XS, HEAD):
        c.text((x, H - dy / 2), h, pos="right", size="footnotesize", color="accent", gap=0)
    c.segment((0, H - dy), (W, H - dy), width=0.7)
    for i, row in enumerate(ROWS):
        y = H - dy * (i + 1.5)
        c.label((XS[0], y), row[0], pos="right", size="footnotesize", gap=0)
        for x, cell in zip(XS[1:], row[1:]):
            c.text((x, y), cell, pos="right", size="footnotesize", gap=0, color="muted" if cell == "none" else "ink")
        if i:
            c.segment((0, y + dy / 2), (W, y + dy / 2), color="light", width=0.4)
