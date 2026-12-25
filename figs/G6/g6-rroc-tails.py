"""G6, Chapter 6, fig:rroc-tails. The terms that a Laurent tail divisor for D = 2 p_1 - p_2 records.

One row for each of the points p_1, p_2, p_3, with a dot for each exponent j from -5 to 3. The term z^j is recorded,
and its dot is filled, if j < -D(p). The short vertical line stands between the recorded and the dropped terms.
"""

from mhb.figlib import FULL, figure

D = {1: 2, 2: -1, 3: 0}
J = range(-5, 4)
RECORDED = {p: [j for j in J if j < -D[p]] for p in D}
assert RECORDED == {1: [-5, -4, -3], 2: [-5, -4, -3, -2, -1, 0], 3: [-5, -4, -3, -2, -1]}
# D <= E records fewer terms for E: the first row has two fewer than the last, the second one more
assert len(RECORDED[3]) - len(RECORDED[1]) == D[1] and len(RECORDED[2]) - len(RECORDED[3]) == -D[2]

ALT = ("Three rows of dots under the exponents minus 5 to 3. In the row of p 1 the dots for minus 5 to minus 3 are "
       "filled, in the row of p 2 those for minus 5 to 0, and in the row of p 3 those for minus 5 to minus 1. The "
       "other dots are hollow. A short vertical line in each row separates the two kinds.")


@figure("g6-rroc-tails", size=(FULL * 0.95, 1.5), aspect="auto", alt=ALT)
def plot(c):
    for j in J:
        c.label((j, 3.75), f"z^{{{j}}}", pos="center", size="footnotesize")
    for p, d in D.items():
        y = 4 - p
        c.segment((-5.4, y), (3.4, y), color="light", width=0.8)
        c.label((-5.9, y), f"p_{p}", pos="left", size="footnotesize")
        c.label((3.9, y), f"D(p_{p}) = {d}", pos="right", size="footnotesize")
        c.segment((-d - 0.5, y - 0.36), (-d - 0.5, y + 0.36), color="ink", width=1.2)
        for j in J:
            c.point((j, y), r=2.4, color="accent" if j in RECORDED[p] else "ink", hollow=j not in RECORDED[p])
