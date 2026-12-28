"""D9, Chapter 4, fig:nstb-groups. The random groups in the proof of Peres's theorem: n = 12 bits, m = 4 groups, a map
pi from the bits to the groups and signs z_i. The bit x_i is z_i w_{pi(i)}.

The program fixes pi and z, checks that every group has a member, and checks that changing the group bit w_3
changes exactly the bits of group 3 and no other bit.
"""

from mhb.figlib import figure, style

PI = (1, 3, 2, 4, 3, 1, 2, 3, 4, 1, 2, 4)
Z = (1, -1, 1, 1, 1, -1, -1, 1, 1, 1, -1, -1)
W = (1, -1, 1, -1)
M = 4
assert sorted(set(PI)) == [1, 2, 3, 4] and len(PI) == len(Z) == 12


def bits(w):
    return tuple(Z[i] * w[PI[i] - 1] for i in range(12))


W2 = tuple(-t if j == 2 else t for j, t in enumerate(W))
CHANGED = [i for i, (a, b) in enumerate(zip(bits(W), bits(W2))) if a != b]
assert CHANGED == [i for i in range(12) if PI[i] == 3] == [1, 4, 7]

XS = [0.36 * i for i in range(12)]
GX = [0.5, 1.5, 2.5, 3.5]

ALT = ("Four group dots w_1 to w_4 in a row at the top and twelve bit dots x_1 to x_12 in a row below. A line joins "
       "each bit to its group. The group w_3 and its three bits x_2, x_5 and x_8 are drawn in the accent colour with "
       "thick lines. Under each bit stands its sign z_i, plus or minus.")


@figure("d9-nstb-groups", size=(4.6, 1.7), alt=ALT)
def groups(c):
    for i, x in enumerate(XS):
        g = PI[i] - 1
        hot = g == 2
        c.segment((x, 0.1), (GX[g], 0.9), color="accent" if hot else "muted",
                  width=style.VECTOR if hot else style.CTRL)
    for j, x in enumerate(GX):
        c.point((x, 1.0), color="accent" if j == 2 else "ink", r=3.0)
        c.label((x, 1.0), f"w_{j + 1}", pos="above", gap=3.0, size="footnotesize")
    for i, x in enumerate(XS):
        hot = PI[i] == 3
        c.point((x, 0.0), color="accent" if hot else "ink", r=2.4)
        c.label((x, 0.0), f"x_{{{i + 1}}}", pos="below", gap=2.5, size="scriptsize")
        c.label((x, -0.42), "+" if Z[i] == 1 else "-", pos="center", size="footnotesize")
    c.label((XS[-1] + 0.3, -0.42), r"z_i", pos="right", gap=1.0)
