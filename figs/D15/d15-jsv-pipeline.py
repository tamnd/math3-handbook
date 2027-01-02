"""D15, Chapter 12, fig:jsv-pipeline. The algorithm of Jerrum, Sinclair and Vigoda as a chain of steps.

The top row is the annealing of thm:jsv-annealing: the start on K_{n,n} with all activities 1 and the weights n,
the next activities max{r^i, lambda*}, a run of the chain of def:jsv-chain, and the new weights of
prop:jsv-weights-from-samples. The bottom row is thm:jsv-fpras: samples of perfect matchings at each activity,
the product of the T + 1 ratios, and the median. The program checks the facts that the boxes state: w* = n at the
start for n = 2, ..., 6 (by counting permutations), r^n = 2^(-1/2) for r = 2^(-1/(2n)), and T = 16 phases for
the 3 by 3 matrix J - I, where the least target activity is 1/3! = 1/6.
"""

import itertools
import math
from fractions import Fraction

from mhb.figlib import FULL, figure, style

for n in range(2, 7):
    perfect = math.factorial(n)
    near = sum(1 for _ in itertools.permutations(range(n - 1)))
    assert Fraction(perfect, near) == n
    r = 2 ** (-1 / (2 * n))
    assert abs(r ** n - 2 ** -0.5) < 1e-12
T3 = math.ceil(2 * 3 * math.log2(math.factorial(3)))
assert T3 == 16

BOXES = [
    (0.0, 1.5, r"\lambda_0 = 1,\ w_0 = n", r"\text{start on } K_{n,n}"),
    (2.75, 1.5, r"\lambda_i = \max\{r^i, \lambda^*\}", r"\text{lower the activities}"),
    (5.5, 1.5, r"\text{run the chain}", r"\text{law with weights}"),
    (8.25, 1.5, r"w_i \approx w^*_i", r"\text{new weights}"),
    (2.75, 0.0, r"\text{perfect samples}", r"\text{at each phase}"),
    (5.5, 0.0, r"\prod_{i} \frac{Z_i}{Z_{i-1}} \cdot \theta", r"\text{product estimator}"),
    (8.25, 0.0, r"\text{median}", r"\text{of the copies}"),
]
W, H = 2.3, 1.0

ALT = ("Seven rounded boxes joined by arrows, four in a top row and three in a bottom row. Top row from left to "
       "right: start on K_{n,n} with lambda_0 = 1 and w_0 = n; lower the activities to lambda_i = max of r^i and lambda*; "
       "run the chain, the law with weights; new weights w_i close to w*_i. An arrow from the last top box goes "
       "back over the row to the second box, with the label i + 1, for the next phase. A dashed arrow leads from "
       "under the last top box to the first box of the bottom row, which reads from left to right: perfect samples at each phase; "
       "the product of the ratios Z_i over Z_(i-1) times theta, the product estimator; the median of the copies.")


@figure("d15-jsv-pipeline", size=(FULL, 1.9), alt=ALT)
def draw(c):
    for x0, y0, formula, words in BOXES:
        c.rounded_rect(x0, y0, x0 + W, y0 + H, 0.15, color="ink", width=style.VECTOR)
        c.label((x0 + W / 2, y0 + 0.62), formula, pos="center", size="scriptsize")
        c.label((x0 + W / 2, y0 + 0.25), words, pos="center", size="scriptsize", color="muted")
    for k in range(3):
        x1 = BOXES[k][0] + W
        c.arrow((x1 + 0.05, 2.0), (BOXES[k + 1][0] - 0.05, 2.0), color="series1", width=style.VECTOR)
    for k in range(4, 6):
        x1 = BOXES[k][0] + W
        c.arrow((x1 + 0.05, 0.5), (BOXES[k + 1][0] - 0.05, 0.5), color="series1", width=style.VECTOR)
    # the loop over the phases
    c.path([(9.4, 2.5), (9.4, 2.85), (3.9, 2.85), (3.9, 2.55)], color="series2", width=style.VECTOR, arrow="->")
    c.label((6.65, 2.85), r"i + 1", pos="above", size="scriptsize", gap=2.0, color="series2")
    # from the weights to the estimator
    c.path([(8.9, 1.45), (8.9, 1.25), (3.9, 1.25), (3.9, 1.05)], color="series3", width=style.VECTOR,
           dash="dashed", arrow="->")
