"""D7, Chapter 4, fig:szrl-quasirandom. The five properties of quasirandom graphs and the implications of the proof.

The program checks that the arrows connect every property with every other one, in both directions.
"""

from mhb.figlib import WIDE, figure, style

POS = {"a": (0, 1.5), "b": (3.4, 1.5), "c": (3.4, 0), "d": (0, 0), "e": (6.8, 0)}
WORD = {"a": "large sets", "b": "all subgraphs", "c": "4-cycles", "d": "common neighbors", "e": "eigenvalues"}
ARROWS = [("a", "b"), ("b", "c"), ("c", "d"), ("d", "a"), ("c", "e"), ("e", "c")]
W, H = 1.12, 0.36


def reach(s):
    seen, todo = {s}, [s]
    while todo:
        x = todo.pop()
        for p, q in ARROWS:
            if p == x and q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


assert all(reach(s) == set("abcde") for s in POS)

ALT = ("Five boxes: (a) large sets at the upper left, (b) all subgraphs to its right, (c) 4-cycles below (b), (d) common "
       "neighbors below (a), and (e) eigenvalues to the right of (c). Arrows go from (a) to (b), (c), (d) and back to (a), "
       "and two arrows connect (c) and (e) in both directions.")


@figure("d7-szrl-quasirandom", size=(WIDE, 1.9), alt=ALT)
def draw(c):
    for s, (x, y) in POS.items():
        c.rounded_rect(x - W, y - H, x + W, y + H, 0.12, width=style.VECTOR)
        c.text((x, y), f"({s}) {WORD[s]}", size="footnotesize")
    for p, q in ARROWS:
        (x0, y0), (x1, y1) = POS[p], POS[q]
        t = 0.13 if {p, q} == {"c", "e"} else 0.0
        if y0 == y1:
            u = 1 if x1 > x0 else -1
            c.arrow((x0 + u * (W + 0.06), y0 + u * t), (x1 - u * (W + 0.06), y1 + u * t), color="accent", width=style.CURVE)
        else:
            u = 1 if y1 > y0 else -1
            c.arrow((x0, y0 + u * (H + 0.06)), (x1, y1 - u * (H + 0.06)), color="accent", width=style.CURVE)
