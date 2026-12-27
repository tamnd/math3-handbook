"""D14, Chapter 7, fig:shrp-toda. Toda's polynomial applied to the counts of eight coin words.

The program computes all residues and the sum.
"""

from mhb.figlib import FULL, figure, tint

F = [5, 3, 4, 7, 1, 9, 2, 3]


def g(t):
    return 4 * t ** 3 + 3 * t ** 4


ONE = [g(t) % 4 for t in F]
TWO = [g(g(t)) % 16 for t in F]
N = sum(t % 2 for t in F)
assert ONE == [3 if t % 2 else 0 for t in F]
assert TWO == [15 if t % 2 else 0 for t in F]
assert N == 6 and sum(TWO) == 90 and -sum(TWO) % 16 == N

ALT = ("Three rows with eight boxes, one box for each coin word 000 to 111. The first row has the counts 5, 3, 4, 7, "
       "1, 9, 2, 3. Six of them are odd, and their boxes are shaded. At the right of this row stands N = 6. Arrows "
       "with the letter g lead down to the second row, with 3 in the shaded boxes and 0 in the others, modulo 4. "
       "Arrows lead to the third row, with 15 in the shaded boxes and 0 in the others, modulo 16. A note at the "
       "right of the third row says that the sum is congruent to minus 6.")


@figure("d14-shrp-toda", size=(FULL, 2.3), alt=ALT)
def toda(c):
    rows = [(8.0, F, r"f(\langle x, w \rangle)", r"6 \text{ odd values}"),
            (4.4, ONE, r"\text{modulo } 4", r"g(f)"),
            (0.8, TWO, r"\text{modulo } 16", r"\equiv 10 \equiv -6")]
    for i in range(8):
        c.label((2.4 * i, 10.2), format(i, "03b"), pos="center", size="footnotesize", color="muted")
    c.label((-2.2, 10.2), "w", pos="left", size="footnotesize", color="muted")
    for y, values, left, _ in rows:
        c.label((-1.5, y), left, pos="left", size="footnotesize")
        for i, v in enumerate(values):
            odd = F[i] % 2 == 1
            c.rounded_rect(2.4 * i - 0.95, y - 0.85, 2.4 * i + 0.95, y + 0.85, 0.3,
                           fill=tint("accent", 0.75) if odd else "white", color="accent" if odd else "muted", width=0.9)
            c.label((2.4 * i, y), str(v), pos="center", size="small")
    for y in (8.0, 4.4):
        for i in range(8):
            c.arrow((2.4 * i, y - 1.0), (2.4 * i, y - 2.6), color="muted", width=0.8)
        c.label((18.0, y - 1.8), "g", pos="right", size="footnotesize")
    c.label((18.1, 8.0), r"N = 6", pos="right", size="footnotesize")
    c.label((18.1, 0.8), r"\text{sum } \equiv -6", pos="right", size="footnotesize")
    c.view(-7.0, 23.0, -0.4, 10.8)
