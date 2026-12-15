"""P1, Chapter 12, fig:chain-diagram. A chain on three states as a weighted directed graph, beside its matrix.

The chain of ex:markov-three: from state 1 the chain goes to 2; from 2 it goes to 1 or 3 with probability 1/2 each;
from 3 it goes to each state with probability 1/3. The arrow from i to j carries P(i, j), and an entry 0 has no arrow.
The method: the program draws one arrow for each positive entry of P, writes its label from P as a fraction, and
checks (in c12kit.chain) that each row of P adds up to 1.
"""

from fractions import Fraction as F

from c12kit import chain

from mhb.figlib import figure

P = [[F(0), F(1), F(0)], [F(1, 2), F(0), F(1, 2)], [F(1, 3), F(1, 3), F(1, 3)]]
assert all(sum(r) == 1 for r in P)
POS = [(0.0, 0.0), (1.6, 1.2), (3.2, 0.0)]
ALT = ("Three circles labelled 1, 2 and 3. Arrows go from 1 to 2, from 2 to 1 and 3, and from 3 to 1 and 2, with a "
       "loop at 3. Each arrow carries a probability. The three by three matrix of the probabilities is at the right.")


def frac(x):
    f = F(x).limit_denominator(12)
    return str(f.numerator) if f.denominator == 1 else rf"{f.numerator}/{f.denominator}"


@figure("p1-chain-diagram", size=(4.6, 2.0), aspect="equal", alt=ALT)
def chain_diagram(c):
    chain(c, [[float(x) for x in r] for r in P], POS, ["1", "2", "3"], [0, 90, 0], rad=0.3, fmt=frac)
    m = r"P = \begin{pmatrix} 0 & 1 & 0 \\ 1/2 & 0 & 1/2 \\ 1/3 & 1/3 & 1/3 \end{pmatrix}"
    c.label((5.7, 0.5), m, pos="center", box=(2.3, 1.0))
