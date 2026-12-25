"""T2, Chapter 11, fig:padl-places. The places of Q(cube root of 2) over 2, 3, 5, 7, 31 and infinity.

For p = 2 and 3 a shift of x^3 - 2 is an Eisenstein polynomial, so there is one place with e = 3. For the other primes
the places come from the roots of x^3 - 2 modulo p. The program checks that the local degrees have the sum 3.
"""

from mhb.figlib import FULL, figure, tint


def eisenstein(p, s):
    """Is (x + s)^3 - 2 an Eisenstein polynomial at p?"""
    low = (s ** 3 - 2, 3 * s * s, 3 * s)
    return all(a % p == 0 for a in low) and low[0] % p ** 2 != 0


def over(p):
    """The places over p as pairs (local degree, label)."""
    if p == "inf":
        return [(1, r"\mathbb{R}"), (2, r"\mathbb{C}")]      # one real embedding, one pair of complex embeddings
    if any(eisenstein(p, s) for s in range(p)):
        return [(3, "e = 3")]
    assert p not in (2, 3)
    roots = sum((x ** 3 - 2) % p == 0 for x in range(p))
    return {0: [(3, "f = 3")], 1: [(1, "1"), (2, "f = 2")], 3: [(1, "1")] * 3}[roots]


COLUMNS = [(p, over(p)) for p in (2, 3, 5, 7, 31, "inf")]
assert all(sum(n for n, _ in v) == 3 for _, v in COLUMNS)
assert [[n for n, _ in v] for _, v in COLUMNS] == [[3], [3], [1, 2], [3], [1, 1, 1], [1, 2]]

ALT = ("Six columns of the same width for the places 2, 3, 5, 7, 31 and infinity. Over 2 and over 3 is one box with "
       "e = 3. Over 5 are a box of width 1 and a box of width 2 with f = 2. Over 7 is one box with f = 3. Over 31 are "
       "three boxes of width 1. Over infinity are a box of width 1 for the real place and a box of width 2 for the "
       "complex place.")


@figure("t2-padl-places", size=(FULL, 1.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.4, 21.1, -1.75, 1.15)
    for i, (p, places) in enumerate(COLUMNS):
        x0 = 3.6 * i
        x = x0
        for n, name in places:
            col = "series2" if name[0] == "e" else "series1"
            c.rounded_rect(x + 0.06, 0, x + n - 0.06, 1, 0.12, color=col, width=0.9, fill=tint(col, 0.8))
            c.label((x + n / 2, 0.5), name, pos="center", size="footnotesize")
            c.segment((x + n / 2, 0), (x0 + 1.5, -1), color="muted", width=0.6)
            x += n
        c.point((x0 + 1.5, -1), r"\infty" if p == "inf" else str(p), pos="below", color="ink")
    c.label((-0.35, 0.5), "K", pos="left", size="footnotesize", color="muted")
    c.label((-0.35, -1), r"\mathbb{Q}", pos="left", size="footnotesize", color="muted")
