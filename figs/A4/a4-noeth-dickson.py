"""A4, Chapter 11, fig:noeth-dickson. A sequence in N^2 and the first moment that a term lies above an earlier one.

The sequence is (1, 6), (2, 4), (4, 3), (5, 1), (0, 7), (7, 0), (3, 5). The program runs the search of DicksonPair
in examples/A4/monomial: for each j it looks for an earlier i with alpha(i) <= alpha(j). The first such pair is
i = 2, j = 7. The first six terms form an antichain, so they are the corners of the shaded staircase.
"""

from _noeth import divides, minimal, staircase_line, staircase_region

from mhb.figlib import figure

SEQ = [(1, 6), (2, 4), (4, 3), (5, 1), (0, 7), (7, 0), (3, 5)]


def first_pair(seq):
    for j in range(len(seq)):
        for i in range(j):
            if divides(seq[i], seq[j]):
                return i, j
    return None


I, J = first_pair(SEQ)
assert (I + 1, J + 1) == (2, 7) and SEQ[I] == (2, 4)
assert first_pair(SEQ[:6]) is None and minimal(SEQ[:6]) == sorted(SEQ[:6])
M = 8

ALT = ("A grid of the points of N^2 with coordinates 0 to 8, without numbers on the axes. Seven points are numbered 1 to 7 in the order of the "
       "sequence: (1, 6), (2, 4), (4, 3), (5, 1), (0, 7), (7, 0), (3, 5). The region above and to the right of the "
       "first six points is shaded, with a staircase as its boundary. The seventh point (3, 5) is the first to fall in "
       "the region, and an arrow goes to it from the second point (2, 4).")

POS = ["above right", "right"] + ["above right"] * 5


@figure("a4-noeth-dickson", size=(3.2, 2.9), alt=ALT)
def dickson(c):
    c.axes(0, M + 0.4, 0, M + 0.4, xlabel="", ylabel="", xticks=[], yticks=[], grid=1.0)
    six = sorted(SEQ[:6])
    c.region(staircase_region(six, M + 0.4, M + 0.4), color="accent")
    c.path(staircase_line(six, M + 0.4, M + 0.4), color="accent", width=0.8)
    c.arrow(SEQ[I], (SEQ[J][0] - 0.12, SEQ[J][1] - 0.12), color="ink", width=0.8)
    for k, p in enumerate(SEQ):
        last = k == J
        c.point(p, color="accent" if last else "ink", r=2.8 if last else 2.0)
        c.label(p, str(k + 1), pos=POS[k], size="footnotesize", gap=3)
