"""D14, Chapter 10, fig:ipsp-operators. The row eq:ipsp-row for n = 3 with the bounds of the degrees.

The program follows the degrees from the right to the left and compares the sum with lem:ipsp-row.
"""

from mhb.figlib import FULL, figure, tint

N = 3
ROW = [step for k in range(1, N + 1) for step in [("Q", k)] + [("L", i) for i in range(1, k + 1)]]


def bounds(big):
    """The degree that each operator meets, for a polynomial of degree big in each variable."""
    degree, met = {i: big for i in range(1, N + 1)}, []
    for op, i in reversed(ROW):
        met.append(degree[i])
        if op == "L":
            degree[i] = 1
        else:
            degree = {j: 2 * d for j, d in degree.items() if j != i}
    return met[::-1]


BIG = 50
assert len(ROW) == N + N * (N + 1) // 2 == 9
assert bounds(BIG) == [1, 2, 1, 2, 2, 1, BIG, BIG, BIG] and sum(bounds(BIG)) == N * (N + BIG)

ALT = ("Nine boxes in a row and the polynomial of phi at the right end. From left to right the boxes have the operators Q 1, Lambda 1, a gap, Q 2, Lambda 1, Lambda 2, a gap, Q 3, Lambda 1, Lambda 2, Lambda 3. "
       "The boxes of the quantifiers are shaded. Below the boxes stand the degrees 1, 2, then 1, 2, 2, then 1, D, D, D. An arrow above the row goes from right to left with the words applied first at its start.")


@figure("d14-ipsp-operators", size=(FULL, 1.3), alt=ALT)
def draw(c):
    x = 0.0
    for (op, i), d in zip(ROW, bounds(BIG)):
        if op == "Q" and i > 1:
            x += 0.45
        c.rounded_rect(x, 0, x + 1.0, 0.75, 0.1, width=0.8, fill=tint("accent", 0.75) if op == "Q" else "white")
        c.label((x + 0.5, 0.375), f"Q_{i}" if op == "Q" else rf"\Lambda_{i}", pos="center", size="small")
        c.label((x + 0.5, -0.15), "D" if d == BIG else str(d), pos="below", size="small", color="accent" if d == BIG else "ink")
        x += 1.15
    c.label((x + 0.35, 0.375), r"\hat\varphi", pos="center")
    c.text((-0.15, -0.15), "degree", pos="below left", size="footnotesize")
    c.arrow((x - 2.0, 1.15), (0.2, 1.15), width=1.0, color="muted")
    c.text((x - 1.9, 1.15), "applied first", pos="right", size="footnotesize")
    c.view(-1.5, x + 0.9, -0.7, 1.45)
