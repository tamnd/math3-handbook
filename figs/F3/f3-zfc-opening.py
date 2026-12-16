"""F3, Chapter 1, fig:zfc-opening. The axioms of ZFC as a kit: each axiom that makes sets in a box with an arrow from
what it takes to what it gives, and the three axioms that make no new sets in a lower row.

The program checks that the kit has the nine axioms of the chapter, six that make sets and three that do not.
"""

from mhb.figlib import FULL, figure, tint

MAKERS = [
    ("Separation", "A", r"\{x \in A : \varphi(x)\}"),
    ("Pairing", "a, b", r"\{a, b\}"),
    ("Union", "A", r"\textstyle\bigcup A"),
    ("Power set", "A", r"\mathcal{P}(A)"),
    ("Replacement", "A", r"F[A]"),
    ("Infinity", "", r"\omega"),
]
RULES = [("Extensionality", "equal members, equal sets"), ("Foundation", r"$\in$-minimal elements exist"),
         ("Choice", "choice functions exist")]
assert len(MAKERS) + len(RULES) == 9
assert len({n for n, _, _ in MAKERS} | {n for n, _ in RULES}) == 9

W, H, GX, GY = 5.0, 1.5, 0.4, 0.35
ALT = ("Nine rounded boxes in three rows of three, one for each axiom of ZFC. The six boxes of the two upper rows are "
       "separation, pairing, union, power set, replacement and infinity. Each has an arrow from the sets it takes to "
       "the set it gives: A to the set of x in A with phi of x, a and b to the pair, A to its union, A to its power "
       "set, A to F of A, and nothing to omega. The lower row has extensionality, foundation and choice, in grey, with "
       "a short phrase for the property each one fixes.")


def box(i, row):
    x0 = i * (W + GX)
    y0 = (2 - row) * (H + GY)
    return x0, y0, x0 + W, y0 + H


@figure("f3-zfc-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    for k, (name, src, dst) in enumerate(MAKERS):
        x0, y0, x1, y1 = box(k % 3, k // 3)
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.9))
        c.text(((x0 + x1) / 2, y1 - 0.35), name, color="accent")
        mid = (x0 + x1) / 2
        shift = 0.6 if name == "Separation" else 0.0
        p, q = (mid - 0.75 - shift, y0 + 0.5), (mid + 0.05 - shift, y0 + 0.5)
        c.arrow(p, q, width=0.6)
        if src:
            c.label(p, src, pos="left")
        c.label(q, dst, pos="right")
    for k, (name, words) in enumerate(RULES):
        x0, y0, x1, y1 = box(k, 2)
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="muted", width=0.6, fill="white")
        c.text(((x0 + x1) / 2, y1 - 0.35), name, color="muted")
        c.text(((x0 + x1) / 2, y0 + 0.5), words, size="footnotesize")
