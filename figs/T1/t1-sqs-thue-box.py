"""T1, Chapter 6, fig:sqs-thue-box. The box of Thue's lemma for p = 13 and a = 5.

Here 5^2 = 25 = -1 (mod 13). The 16 pairs (x, y) with 0 <= x, y <= 3 give 16 residues 5x - y modulo 13, so two
pairs share a residue. The pairs (0, 0) and (3, 2) both give 0, and their difference (3, 2) has 5 * 3 = 2 (mod 13),
so 3^2 + 2^2 = 13. The program checks the collisions.
"""

from mhb.figlib import figure

P, A, M = 13, 5, 3
RES = {(x, y): (A * x - y) % P for x in range(M + 1) for y in range(M + 1)}
COLL = {}
for k, v in RES.items():
    COLL.setdefault(v, []).append(k)
COLL = {v: ks for v, ks in COLL.items() if len(ks) > 1}
assert len(RES) == 16 and len(set(RES.values())) == 12 and COLL[0] == [(0, 0), (3, 2)]
assert 3 ** 2 + 2 ** 2 == P and (A * 3 - 2) % P == 0

ALT = ("A 4 by 4 grid of points (x, y) with x and y from 0 to 3, each labelled with 5x minus y modulo 13. The 16 "
       "labels take only 12 values. The points (0, 0) and (3, 2) both have label 0 and are drawn in orange, joined "
       "by an arrow; their difference (3, 2) gives 3 squared plus 2 squared equal to 13.")


@figure("t1-sqs-thue-box", size=(2.4, 2.3), alt=ALT)
def box(c):
    c.axes(-0.4, 3.6, -0.4, 3.6, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[1, 2, 3], over=0.2)
    c.arrow((0, 0), (3, 2), color="series2", width=0.8)
    for (x, y), r in RES.items():
        hot = (x, y) in COLL[0]
        c.point((x, y), color="series2" if hot else "series1", r=1.8 if hot else 1.4)
        pos = "above left" if (x, y) == (0, 0) else "above right"
        c.label((x, y), str(r), pos=pos, size="scriptsize", math=False, gap=1.0, color="series2" if hot else "ink")
