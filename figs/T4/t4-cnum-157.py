"""T4, Chapter 11, fig:cnum-157.

The sizes of the smallest known triangles of area 5, 6, 7 and 157, measured by the number of decimal digits of the
numerator and the denominator of each side. The sides of the first three have at most 3 digits; the triangle of
area 157 found by Zagier has sides with 25 and 24, 24 and 23, and 48 and 46 digits.

The method: the program checks with exact fractions that each triple is a right triangle of the stated area, then
counts the digits of the numerators and denominators in lowest terms.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

TRI = {
    5: (Fr(3, 2), Fr(20, 3), Fr(41, 6)),
    6: (Fr(3), Fr(4), Fr(5)),
    7: (Fr(35, 12), Fr(24, 5), Fr(337, 60)),
    157: (Fr(6803298487826435051217540, 411340519227716149383203),
          Fr(411340519227716149383203, 21666555693714761309610),
          Fr(224403517704336969924557513090674863160948472041, 8912332268928859588025535178967163570016480830)),
}
for n, (a, b, c) in TRI.items():
    assert a * a + b * b == c * c and a * b / 2 == n


def digits(q):
    return (len(str(q.numerator)), len(str(q.denominator)))


SIZE = {n: [digits(s) for s in t] for n, t in TRI.items()}
assert SIZE[157] == [(25, 24), (24, 23), (48, 46)]
assert max(d for n in (5, 6, 7) for s in SIZE[n] for d in s) == 3

ALT = ("A bar chart of digit counts. For each of the triangles of area 5, 6, 7 and 157 there are three pairs of "
       "bars, for the sides a, b and c; in each pair the left bar is the numerator and the right bar the "
       "denominator. The bars for areas 5, 6 and 7 are at most 3 high. For area 157 the pairs are 25 and 24, "
       "24 and 23, and 48 and 46.")

W = 0.42


@figure("t4-cnum-157", size=(FULL, 2.5), aspect="auto", alt=ALT)
def sizes(c):
    c.view(-2.6, 22.4, -7.5, 54.0)
    c.axes(0, 21.8, 0, 50.0, xlabel="", ylabel=r"\text{digits}", xticks=(), yticks=(10, 20, 30, 40), zero="",
           over=0.4)
    pos = 0.7
    for n in (5, 6, 7, 157):
        start = pos
        for name, (dn, dd) in zip("abc", SIZE[n]):
            c.polygon([(pos, 0), (pos + W, 0), (pos + W, dn), (pos, dn)], fill="series1", color="series1",
                      width=0.4)
            c.polygon([(pos + W, 0), (pos + 2 * W, 0), (pos + 2 * W, dd), (pos + W, dd)], fill="series2",
                      color="series2", width=0.4)
            if n == 157:
                c.label((pos + W / 2, dn), str(dn), pos="above", size="scriptsize")
                c.label((pos + 1.5 * W, dd), str(dd), pos="above", size="scriptsize")
            c.label((pos + W, 0), name, pos="below", size="footnotesize")
            pos += 2 * W + 0.55
        c.text(((start + pos - 0.55) / 2, -4.6), f"area {n}", size="footnotesize")
        pos += 0.9 if n != 7 else 2.2
    c.text((14.5, 44.0), "numerator", pos="right", size="footnotesize", color="series1")
    c.text((14.5, 38.5), "denominator", pos="right", size="footnotesize", color="series2")
