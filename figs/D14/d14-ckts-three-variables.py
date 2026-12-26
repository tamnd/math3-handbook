"""D14, Chapter 6, fig:ckts-three-variables. The functions of three variables by their number of gates.

The program finds the numbers again: it tries all circuits with at most four gates.
"""

from mhb.figlib import WIDE, figure, tint

A, B, C, ALL = 0xF0, 0xCC, 0xAA, 255


def least(limit):
    """The least number of gates for each table with eight bits."""
    size = {t: 0 for t in (0, ALL, A, B, C)}

    def extend(known, s):
        new = set()
        for i, u in enumerate(known):
            for v in known[i + 1:]:
                for p in (u & v, u & ~v & ALL, ~u & v & ALL, ~(u | v) & ALL, u ^ v):
                    new |= {p, p ^ ALL}
        for t in new - set(known):
            size[t] = min(size.get(t, limit), s)
            if s < limit:
                extend([*known, t], s + 1)

    extend([0, ALL, A, B, C], 1)
    return size


def closure():
    """The numbers of functions with 0, 1, 2, 3 and 4 gates."""
    size = least(3)
    counts = [sum(s == k for s in size.values()) for k in range(4)]
    return [*counts, 256 - sum(counts)]


COUNTS = [5, 33, 114, 80, 24]
assert closure() == COUNTS and sum(COUNTS) == 256

ALT = ("A bar chart. The horizontal axis is the least number of gates, from 0 to 4. The bars have the heights 5, 33, "
       "114, 80 and 24, written above them. A text at the last bar says that the majority is one of these functions. "
       "The last bar is darker than the others.")


@figure("d14-ckts-three-variables", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def three(c):
    c.segment((-0.6, 0), (4.6, 0), width=0.8)
    for k, n in enumerate(COUNTS):
        c.polygon([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, n), (k - 0.35, n)], color=None,
                  fill="accent" if k == 4 else tint("accent", 0.7))
        c.label((k, n), str(n), pos="above")
        c.label((k, 0), str(k), pos="below", size="footnotesize")
    c.text((4, 42), "with the majority", pos="above", size="footnotesize", color="muted")
    c.text((2, -15), "least number of gates", pos="below", size="footnotesize", color="muted")
    c.view(-0.7, 4.9, -27, 128)
