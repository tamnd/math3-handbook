"""P4, Chapter 6, fig:ctq-construction. A path of the minimal chain from its jump chain and holding times.

The states and the holding times are chosen by hand: Y = (1, 3, 2, 4, 2) and S = (1.6, 0.9, 1.9, 0.7, ...). The program
checks that the jump times are the sums of the holding times and that neighbouring states differ.
"""

from mhb.figlib import FULL, figure

Y = [1, 3, 2, 4, 2]
S = [1.6, 0.9, 1.9, 0.7]
J = [0.0]
for s in S:
    J.append(J[-1] + s)
END = 6.4
assert all(a != b for a, b in zip(Y, Y[1:])) and abs(J[4] - 5.1) < 1e-12 and J[4] < END

if __name__ == "__main__":
    print("jump times", J)

ALT = ("A step path with five horizontal pieces at the heights Y_0 = 1, Y_1 = 3, Y_2 = 2, Y_3 = 4 and Y_4 = 2. Each "
       "piece has a filled dot at its left end, and each piece but the last has an open dot at its right end. Below "
       "the time axis double arrows mark the lengths S_1 to S_4 between the jump times J_1 to J_4.")


@figure("p4-ctq-construction", size=(FULL, 2.3), aspect="auto", alt=ALT)
def construction(c):
    c.axes(0, END, 0, 4.4, xlabel="t", ylabel="X_t", xticks=J[1:], xticklabels=["J_1", "J_2", "J_3", "J_4"],
           yticks=[1, 2, 3, 4], over=0.2, origin=(0, 0))
    for k, y in enumerate(Y):
        a, b = J[k], J[k + 1] if k < 4 else END
        c.curve([(a, y), (b, y)], color="series1", width=1.2)
        c.label(((a + b) / 2, y), f"Y_{k}", pos="above", size="footnotesize", color="series1")
        if k:
            c.path([(a, 0), (a, max(y, Y[k - 1]))], color="muted", width=0.4, dash="dotted")
            c.point((a, Y[k - 1]), color="series1", hollow=True, r=1.7)
        c.point((a, y), color="series1", r=1.7)
        if k < 4:
            c.path([(a + 0.04, -1.0), (b - 0.04, -1.0)], color="ink", width=0.5, arrow="<->")
            c.label(((a + b) / 2, -1.0), f"S_{k + 1}", pos="below", size="footnotesize")
