"""F1, Chapter 1, fig:stmt-equivalence-chain. The proof that p => q is equivalent to its contrapositive, as a chain.

Five formulas, each one equivalent to the one before by one law, which labels the arrow. The program checks each link
with truth tables, so the picture has no wrong step.
"""

from itertools import product

from mhb.figlib import WIDE, figure, tint


def imp(a, b):
    return (not a) or b


CHAIN = [
    (r"p \Rightarrow q", lambda p, q: imp(p, q)),
    (r"\neg p \vee q", lambda p, q: (not p) or q),
    (r"q \vee \neg p", lambda p, q: q or (not p)),
    (r"\neg\neg q \vee \neg p", lambda p, q: (not (not q)) or (not p)),
    (r"\neg q \Rightarrow \neg p", lambda p, q: imp(not q, not p)),
]
LAWS = [r"\text{implication as an or}", r"\text{commutative law}", r"\text{double negation}",
        r"\text{implication as an or}"]
for (_, f), (_, g) in zip(CHAIN, CHAIN[1:]):
    assert all(f(p, q) == g(p, q) for p, q in product([True, False], repeat=2))

ALT = ("Five boxes one under the other, joined by arrows: p implies q; not p or q; q or not p; not not q or not p; "
       "not q implies not p. The arrows are labelled with the laws: implication as an or, commutative law, double "
       "negation, implication as an or. The first and the last box are highlighted.")


@figure("f1-equivalence-chain", size=(WIDE, 2.9), alt=ALT)
def chain(c):
    dy, w, h = 0.85, 1.5, 0.42
    for i, (tex, _) in enumerate(CHAIN):
        y = -i * dy
        end = i in (0, len(CHAIN) - 1)
        c.rounded_rect(-w / 2, y - h / 2, w / 2, y + h / 2, 0.1, color="accent" if end else "ink",
                       width=1.0 if end else 0.6, fill=tint("accent", 0.85) if end else "white")
        c.label((0, y), tex, pos="center")
        if i:
            c.arrow((0, y + dy - h / 2 - 0.03), (0, y + h / 2 + 0.03), both=True)
            c.text((0.15, y + dy / 2), "$\\equiv$\\ " + LAWS[i - 1].replace(r"\text{", "").rstrip("}"), pos="right")
