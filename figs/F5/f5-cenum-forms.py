"""F5, Chapter 8, fig:cenum-forms. The four forms of a c.e. set and the proofs of thm:cenum-equivalent-forms.

The program draws four boxes in a square and the cycle of implications 1 => 4 => 3 => 2 => 1 of the proof. It checks
the construction of 4 => 3 on the even numbers, with R(x, y) the relation x = 2y and a = 0: the function
f(z) = pi_1(z) if R(pi_1(z), pi_2(z)) and a otherwise takes only even values and takes each even value below 40.
"""

from f5kit import box, unpair

from mhb.figlib import FULL, figure


def f(z):
    x, y = unpair(z)
    return x if x == 2 * y else 0


VALUES = {f(z) for z in range(2000)}
assert all(v % 2 == 0 for v in VALUES) and set(range(0, 40, 2)) <= VALUES

ALT = ("Four boxes in a square. Top left: 1, the domain of a partial computable function. Top right: 4, the set of x "
       "with some y such that R(x, y), R decidable. Bottom right: 3, empty or the range of a total computable "
       "function. Bottom left: 2, the range of a partial computable function. Arrows go around the square: from 1 to "
       "4 by Kleene's T predicate, from 4 to 3 by f(pi(x, y)) = x, from 3 to 2 since a total function is partial, "
       "and from 2 to 1 by a search over the pairs (u, t).")


@figure("f5-cenum-forms", size=(FULL * 0.9, 1.9), alt=ALT)
def forms(c):
    c.view(-0.2, 9.6, -2.55, 0.55)
    box(c, 0.0, -0.3, 2.8, 0.45, r"1.\ A = W_e = \operatorname{dom} \varphi_e", size="footnotesize", math=True)
    box(c, 5.4, -0.3, 9.4, 0.45, r"4.\ A = \{ x : \exists y \, R(x, y) \}", size="footnotesize", math=True)
    box(c, 5.4, -2.45, 9.4, -1.7, r"3.\ A = \emptyset \text{ or } A = \operatorname{ran} f, \ f \text{ total}",
        size="footnotesize", math=True)
    box(c, 0.0, -2.45, 2.8, -1.7, r"2.\ A = \operatorname{ran} \varphi_e", size="footnotesize", math=True)
    c.arrow((2.85, 0.075), (5.35, 0.075), width=0.5)
    c.label((4.1, 0.075), r"\text{Kleene's } T", pos="above", size="scriptsize")
    c.arrow((7.4, -0.35), (7.4, -1.65), width=0.5)
    c.label((7.35, -1.0), r"f(\pi(x, y)) = x", pos="left", size="scriptsize")
    c.arrow((5.35, -2.075), (2.85, -2.075), width=0.5)
    c.label((4.1, -2.075), r"\text{total is partial}", pos="above", size="scriptsize")
    c.arrow((1.4, -1.65), (1.4, -0.35), width=0.5)
    c.label((1.45, -1.0), r"\text{search over } (u, t)", pos="right", size="scriptsize")
