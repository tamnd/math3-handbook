"""A5, Chapter 12, fig:igal-tree. The inverse system Z/2 <- Z/4 <- Z/8 <- Z/16 as a binary tree.

A residue r modulo 2^k has the two lifts r and r + 2^k modulo 2^(k+1), and each is joined to r. The leaves are put
in the order of their binary digits read from the lowest, so that each residue sits above the middle of its lifts.
Two paths are drawn in colour: -1 = (1, 3, 7, 15) and 1/3 = (1, 3, 3, 11), the inverses of 3 modulo 2, 4, 8 and 16.
They share the residues 1 and 3 and part at the level 8.
"""

from mhb.figlib import figure

K = 4
MINUS_ONE = [2 ** k - 1 for k in range(1, K + 1)]
THIRD = [next(x for x in range(2 ** k) if 3 * x % 2 ** k == 1) for k in range(1, K + 1)]
assert MINUS_ONE == [1, 3, 7, 15] and THIRD == [1, 3, 3, 11]
for path in (MINUS_ONE, THIRD):
    assert all(path[i + 1] % 2 ** (i + 1) == path[i] for i in range(K - 1))


def rev(r, k):
    """The digits of r in k bits, lowest first, read as a number: the place of r among the residues mod 2^k."""
    return int(format(r, f"0{k}b")[::-1], 2)


def pos(r, k):
    """The node of r modulo 2^k: the middle of the 2^(K-k) leaves below it."""
    w = 2 ** (K - k)
    return (0.34 * (rev(r, k) * w + (w - 1) / 2), 0.62 * (K - k))


ALT = ("A binary tree in four rows. The top row has the residues 0 and 1 modulo 2, the next row the residues "
       "modulo 4, then modulo 8, and the bottom row the sixteen residues modulo 16. Each residue is joined to its "
       "two lifts below it. A coloured path runs 1, 3, 7, 15, the 2-adic integer minus 1, and a dashed coloured "
       "path runs 1, 3, 3, 11, the 2-adic integer one third.")


@figure("a5-igal-tree", size=(5.3, 2.3), alt=ALT)
def tree(c):
    for k in range(1, K):
        for r in range(2 ** k):
            for s in (r, r + 2 ** k):
                (x0, y0), (x1, y1) = pos(r, k), pos(s, k + 1)
                on1 = MINUS_ONE[k - 1] == r and MINUS_ONE[k] == s
                on3 = THIRD[k - 1] == r and THIRD[k] == s
                if not on3 or on1:
                    c.segment((x0, y0 - 0.13), (x1, y1 + 0.13), color="series1" if on1 else "muted",
                              width=1.2 if on1 else 0.5)
                if on3:
                    d = -0.05 if on1 else 0.0
                    c.segment((x0 + d, y0 - 0.13), (x1 + d, y1 + 0.13), color="series2", width=1.0, dash="dashed")
    for k in range(1, K + 1):
        for r in range(2 ** k):
            col = "series1" if r == MINUS_ONE[k - 1] else ("series2" if r == THIRD[k - 1] else "ink")
            c.label(pos(r, k), str(r), pos="center", size="footnotesize", color=col)
        c.label((-0.35, pos(0, k)[1]), r"\mathbb{Z}/%d" % 2 ** k, pos="left", size="footnotesize")
    c.view(-1.5, 5.3, -0.25, 2.1)
