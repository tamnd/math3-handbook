"""D9, Chapter 2, fig:infl-committees. Nine voters in three committees of three. Each committee votes by majority,
and the majority of the three results decides.

The program fixes one profile of votes, computes the results of the committees and the final result, and finds
the pivotal coordinates: the voters whose change of vote changes the final result. It checks that they are the
voters 1, 2, 4 and 5, and that the influence of each voter over all 512 profiles is 1/4.
"""

from itertools import product

from mhb.figlib import figure, style, tint


def maj(v):
    return 1 if sum(v) > 0 else -1


def vote(x):
    return maj([maj(x[0:3]), maj(x[3:6]), maj(x[6:9])])


# -1 is "true" (a vote for the candidate T), 1 is "false"
X = (-1, -1, 1, -1, -1, 1, 1, 1, -1)
COMM = [maj(X[3 * c:3 * c + 3]) for c in range(3)]
RES = vote(X)
PIV = [i for i in range(9) if vote(X[:i] + (-X[i],) + X[i + 1:]) != RES]
assert COMM == [-1, -1, 1] and RES == -1
assert PIV == [0, 1, 3, 4]
for i in range(9):
    flips = sum(1 for x in product([1, -1], repeat=9) if vote(x) != vote(x[:i] + (-x[i],) + x[i + 1:]))
    assert flips == 128          # 128 of 512 profiles: the influence 1/4

XS = [-2.0, -1.55, -1.1, -0.45, 0.0, 0.45, 1.1, 1.55, 2.0]
CX = [XS[1], XS[4], XS[7]]
Y0, Y1, Y2 = 0.0, 1.0, 1.85

ALT = ("Nine dots in a row in three boxes of three, labelled x_1 to x_9. Filled dots are votes true, "
       "hollow dots votes false: x_1, x_2, x_4, x_5 and x_9 are filled. Lines go from the three voters "
       "of each box to a dot above it for the result of the committee: the first two results are filled, "
       "the third is hollow. Lines go from these three dots to one filled dot at the top for the final "
       "result. The dots x_1, x_2, x_4 and x_5 have a ring.")


@figure("d9-infl-committees", size=(4.25, 2.1), alt=ALT)
def committees(c):
    for k in range(3):
        c.rounded_rect(XS[3 * k] - 0.28, Y0 - 0.25, XS[3 * k + 2] + 0.28, Y0 + 0.25, 0.12, color=None,
                       fill=tint("series1", 0.88), layer=0)
        for j in range(3):
            c.segment((XS[3 * k + j], Y0 + 0.08), (CX[k], Y1 - 0.08), color="muted", width=style.CTRL)
        c.segment((CX[k], Y1 + 0.08), (0.0, Y2 - 0.08), color="muted", width=style.CTRL)
        c.point((CX[k], Y1), color="ink", hollow=COMM[k] == 1, r=2.6)
    for i, x in enumerate(XS):
        if i in PIV:
            c.circle((x, Y0), 0.13, color="series2", width=1.2)
        c.point((x, Y0), color="ink", hollow=X[i] == 1, r=2.6)
        c.label((x, Y0 - 0.25), f"x_{i + 1}", pos="below", gap=2.0)
    c.point((0.0, Y2), color="ink", hollow=RES == 1, r=3.2)
    c.text((0.18, Y2), "result", pos="right")
    c.text((XS[8] + 0.35, Y1), "committees", pos="right")
