"""C9, Chapter 8, fig:dsig-line. Two Schnorr answers with one commitment lie on one line modulo 1019.

The secret key is x = 123 and the nonce is k = 77 in the group of order q = 1019. The challenges 5 and 9 give the
answers s = k + e x mod q, which are 692 and 165. The program draws all points (e, k + e x mod q) of the line, marks
the two answers, and asserts that the slope (692 - 165)/(5 - 9) modulo 1019 is 123.
"""

from mhb.figlib import figure

Q, X, K = 1019, 123, 77
RUNS = [(5, (K + 5 * X) % Q), (9, (K + 9 * X) % Q)]
assert RUNS == [(5, 692), (9, 165)]
(E1, S1), (E2, S2) = RUNS
SLOPE = (S1 - S2) * pow(E1 - E2, -1, Q) % Q
assert SLOPE == X and (S1 - SLOPE * E1) % Q == K
EMAX = 24
LINE = [(e, (K + e * X) % Q) for e in range(EMAX + 1)]
# The pieces of the real line s = K + X e - Q j that cross the window 0 <= e <= EMAX, 0 <= s < Q.
PIECES = []
for j in range((K + X * EMAX) // Q + 1):
    e0 = max(0.0, (Q * j - K) / X)
    e1 = min(float(EMAX), (Q * (j + 1) - K) / X)
    PIECES.append(((e0, K + X * e0 - Q * j), (e1, K + X * e1 - Q * j)))
assert len(PIECES) == 3 and all(0 <= a[1] <= Q and 0 <= b[1] <= Q for a, b in PIECES)

ALT = ("Axes with e from 0 to 24 and s from 0 to 1019. Three parallel steep grey segments are the pieces of the line "
       "s = 77 + 123 e after reduction modulo 1019. Small dots mark the points with whole e. Two of them are in the "
       "accent and labelled (5, 692) and (9, 165); they lie on the first and the second piece.")


@figure("c9-dsig-line", size=(3.6, 2.8), aspect="auto", alt=ALT)
def line(c):
    c.axes(0, 25.5, 0, 1100, xlabel="e", ylabel="s", xticks=(5, 9, 15, 20), yticks=(165, 500, 692, 1019),
           zero="0", over=0.0)
    for a, b in PIECES:
        c.segment(a, b, color="muted", width=0.6)
    for e, s in LINE:
        if e not in (E1, E2):
            c.point((e, s), color="ink", r=1.2)
    for (e, s), pos in ((RUNS[0], "left"), (RUNS[1], "right")):
        c.point((e, s), f"({e}, {s})", pos=pos, color="accent", size="footnotesize", gap=4)
