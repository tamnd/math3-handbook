"""F2, Chapter 5, fig:fol-prenex-steps. The prenex form of for all x R(x, y) implies not there exists x R(y, x), one
move per line, with the rule of Lemma lem:fol-prenex-rules named at the right.

The program checks that the five lines are logically equivalent: it evaluates each line under every relation R on a
universe of two elements and every value of y, and also on three elements for a sample of relations.
"""

import itertools

from mhb.figlib import FULL, figure


def lines(U, R, y):
    def r(a, b):
        return (a, b) in R
    return [
        (not all(r(x, y) for x in U)) or not any(r(y, x) for x in U),
        (not all(r(x, y) for x in U)) or all(not r(y, x) for x in U),
        any((not r(x, y)) or all(not r(y, x2) for x2 in U) for x in U),
        any((not r(x, y)) or all(not r(y, z) for z in U) for x in U),
        any(all((not r(x, y)) or not r(y, z) for z in U) for x in U),
    ]


for n in (1, 2, 3):
    U = range(n)
    pairs = list(itertools.product(U, U))
    for bits in itertools.product([0, 1], repeat=len(pairs)):
        R = {p for p, b in zip(pairs, bits) if b}
        for y in U:
            v = lines(U, R, y)
            assert len(set(v)) == 1

STEPS = [
    (r"\forall x \, R(x, y) \to \neg \exists x \, R(y, x)", "given"),
    (r"\forall x \, R(x, y) \to \forall x \, \neg R(y, x)", "push the negation inward (part 1)"),
    (r"\exists x \, (R(x, y) \to \forall x \, \neg R(y, x))", "pull the first quantifier out (part 3)"),
    (r"\exists x \, (R(x, y) \to \forall z \, \neg R(y, z))", r"rename the bound $x$ to $z$"),
    (r"\exists x \, \forall z \, (R(x, y) \to \neg R(y, z))", "pull the second quantifier out (part 4)"),
]

ALT = ("Five formulas, one per line, each equivalent to the one above, with the rule at the right. Line 1: for all x "
       "R(x, y) implies not there exists x R(y, x), given. Line 2: for all x R(x, y) implies for all x not R(y, x), "
       "push the negation inward. Line 3: there exists x (R(x, y) implies for all x not R(y, x)), pull the first "
       "quantifier out. Line 4: there exists x (R(x, y) implies for all z not R(y, z)), rename the bound x to z. "
       "Line 5: there exists x for all z (R(x, y) implies not R(y, z)), pull the second quantifier out; this line is "
       "in prenex form.")

H_IN = 1.55


@figure("f2-fol-prenex-steps", size=(FULL, H_IN), alt=ALT)
def prenex(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    dy = (H - 0.6) / 4
    for k, (tex, rule) in enumerate(STEPS):
        y = H - 0.3 - k * dy
        last = k == len(STEPS) - 1
        c.label((0.2, y), str(k + 1), pos="right", size="scriptsize", color="muted", gap=0)
        c.label((0.8, y), tex, pos="right", size="small", gap=0, color="accent" if last else "ink")
        c.text((8.2, y), rule, pos="right", size="scriptsize", color="muted", gap=0)
