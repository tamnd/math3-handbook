"""F7, Chapter 6, fig:girsn-opening. The plan of the proof of Girard's theorem in five boxes.

The boxes follow the sections of the chapter: the candidates (6.2), the interpretation of the types (6.3), adequacy
and strong normalization (6.4), consistency (6.5) and the price of the proof (6.5). The arrows give the order in which
each result uses the one before it. The program checks that the five boxes are spread evenly across the text block.
"""

from mhb.figlib import FULL, figure

BOXES = [
    ("candidates", r"\mathrm{CR}1, \mathrm{CR}2, \mathrm{CR}3", "6.2"),
    ("interpretation", r"\lBrack A\rBrack \rho \in \mathcal{C}", "6.3"),
    ("adequacy", r"M \in \lBrack B\rBrack \rho \subseteq \mathrm{SN}", "6.4"),
    ("consistency", r"\text{no } M : \forall X.X", "6.5"),
    ("the price", r"\text{not in } \mathsf{PA}_2", "6.5"),
]
H = 1.05
GAP = 0.16
# the box widths follow their text: the fourth box has the longest formula, the second the shortest
WEIGHTS = [1.0, 0.85, 1.05, 1.15, 0.95]
assert abs(sum(WEIGHTS) - len(BOXES)) < 1e-9
BW0 = (FULL - 0.04 - GAP * (len(BOXES) - 1)) / len(BOXES)
BWS = [w * BW0 for w in WEIGHTS]
XS = [0.02 + sum(BWS[:i]) + i * GAP for i in range(len(BOXES))]
assert abs(XS[-1] + BWS[-1] - (FULL - 0.02)) < 1e-9
ALT = ("Five boxes in a row joined by arrows. First, candidates, with the conditions CR1, CR2 and CR3. Second, "
       "interpretation: the reading of a type A under rho is a candidate. Third, adequacy: a typed term M is in the "
       "reading of its type B, which is inside SN. Fourth, consistency: no term has the type for all X, X. Fifth, "
       "the price: the proof is not in second-order arithmetic. Under the boxes, the sections 6.2, 6.3, 6.4, 6.5 "
       "and 6.5.")


@figure("f7-girsn-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    y0, y1 = 0.3, H - 0.05
    for i, ((name, formula, sec), x, bw) in enumerate(zip(BOXES, XS, BWS)):
        last = i == len(BOXES) - 1
        c.rounded_rect(x, y0, x + bw, y1, 0.06, color="muted" if last else "ink", width=0.6)
        c.text((x + bw / 2, y1 - 0.2), name, pos="center", size="footnotesize",
               color="series1" if last else "ink")
        c.label((x + bw / 2, y0 + 0.24), formula, pos="center", size="scriptsize")
        c.text((x + bw / 2, 0.12), sec, pos="center", size="scriptsize", color="muted")
        if not last:
            ym = (y0 + y1) / 2
            c.arrow((x + bw + 0.02, ym), (x + bw + GAP - 0.02, ym), width=0.6)
