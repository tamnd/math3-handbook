"""A5, Chapter 12, fig:igal-cosets. The cosets of 2^k Z_2 in Z_2 for k = 0, ..., 4, as nested bars.

The coset r + 2^k Z_2 splits into r + 2^(k+1) Z_2 and r + 2^k + 2^(k+1) Z_2. Row k has 2^k bars, ordered by the
binary digits of r read from the lowest, so that each bar lies under the bar it came from. The highlighted bars are
the residues 0, 1, 3, 3, 11 of 1/3 modulo 1, 2, 4, 8, 16: the cosets that contain 1/3 shrink to it.
"""

from mhb.figlib import figure, tint

K = 4
THIRD = [next(x for x in range(2 ** k) if 3 * x % 2 ** k == 1 % 2 ** k) for k in range(K + 1)]
assert THIRD == [0, 1, 3, 3, 11]
assert all(THIRD[k + 1] % 2 ** k == THIRD[k] for k in range(K))
W = 4.8          # the width of Z_2 on the canvas
H = 0.36         # the height of a row


def rev(r, k):
    return int(format(r, f"0{k}b")[::-1], 2) if k else 0


ALT = ("Five rows of bars. The top row is one bar, all of Z 2. Each lower row splits every bar of the row above in "
       "two, so the rows have 1, 2, 4, 8 and 16 bars, labelled by the residues modulo 1, 2, 4, 8 and 16, with Z mod 2 to the k written at the left of each row. One bar "
       "in each row is shaded: 0, then 1, 3, 3 and 11, each inside the one above, shrinking to the 2-adic integer "
       "one third.")


@figure("a5-igal-cosets", size=(5.3, 2.0), alt=ALT)
def cosets(c):
    for k in range(K + 1):
        n = 2 ** k
        w = W / n
        y = -k * (H + 0.08)
        for r in range(n):
            x0 = rev(r, k) * w
            hit = r == THIRD[k]
            c.rounded_rect(x0 + 0.02, y, x0 + w - 0.02, y + H, 0.05, color="ink", width=0.5,
                           fill=tint("accent", 0.75) if hit else "white")
            c.label((x0 + w / 2, y + H / 2), str(r), pos="center", size="footnotesize",
                    color="accent" if hit else "ink")
        c.label((-0.1, y + H / 2), r"\mathbb{Z}/%d" % n, pos="left", size="footnotesize")
    c.view(-1.0, W + 0.05, -K * (H + 0.08) - 0.08, H + 0.08)
