"""A4, Chapter 2, fig:rquo-spec-z. The prime ideals of Z.

The prime ideals of Z are (0) and the ideals (p) for the primes p. The ideals (p) are maximal, and (0) lies in all of
them. The program lists the primes below 30, checks that each (p) is maximal (no integer strictly between 1 and p
divides p), and draws (0) above the row of the (p), with a line to each.
"""

from mhb.figlib import FULL, figure

PRIMES = [p for p in range(2, 30) if all(p % k for k in range(2, p))]
assert PRIMES == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
SHOWN = PRIMES[:8]

ALT = ("A row of eight dots labelled (2), (3), (5), (7), (11), (13), (17), (19), followed by dots that trail off, "
       "with the words maximal ideals, quotient a field. Above the middle of the row is one more dot, labelled (0), "
       "joined by a line to each dot of the row, with the words prime, not maximal, quotient Z a domain.")


@figure("a4-rquo-spec-z", size=(FULL, 1.6), alt=ALT)
def spec(c):
    top = (3.5, 1.6)
    for k, p in enumerate(SHOWN):
        c.segment(top, (k, 0), color="muted", width=0.5)
        c.point((k, 0), rf"({p})", pos="below", r=2.6, color="accent")
    c.label((len(SHOWN) - 0.3, 0), r"\cdots", pos="right")
    c.point(top, "(0)", pos="above", r=2.6)
    c.text((len(SHOWN) + 0.6, 0), r"maximal: $\mathbb{Z}/p$ is a field", pos="right", size="footnotesize")
    c.text((top[0] + 0.6, top[1]), r"prime, not maximal: $\mathbb{Z}$ is a domain", pos="right",
           size="footnotesize")
