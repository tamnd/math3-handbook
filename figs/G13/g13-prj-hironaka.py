"""G13, Chapter 7, fig:prj-hironaka. Two curves, two orders of blowing up, and two families of lines that break."""

from math import sqrt

from mhb.figlib import FULL, figure

R, D = 1.45, 0.75
TOP = sqrt(R * R - D * D)
assert all(abs((s * D) ** 2 + TOP ** 2 - R * R) < 1e-12 for s in (-1, 1))
X1, X2 = 5.4, 8.9
ROWS = [(1.55, "1", "2"), (-1.55, "2", "1")]
# deg L_1 = deg M_1 + deg L_2 and deg L_2 = deg M_2 + deg L_1 give deg M_1 + deg M_2 = 0
assert all(l1 - l2 + (l2 - l1) == 0 for l1 in range(9) for l2 in range(9))

ALT = ("Left, two closed curves C1 and C2 that cross at p1 above and p2 below. At p1 the order of the blow-ups is C1, C2, and at p2 "
       "it is C2, C1. Right, two rows with arrows. The segment L1 goes to two crossing segments M1 and L2 at p1. "
       "The segment L2 goes to two crossing segments M2 and L1 at p2.")


@figure("g13-prj-hironaka", size=(FULL, 2.9), alt=ALT)
def hironaka(c):
    for s, name, color in ((-1, "C_1", "accent"), (1, "C_2", "ink")):
        c.circle((s * D, 0), R, color=color, width=1.3)
        c.label((s * (D + R), 0), name, pos="left" if s < 0 else "right", gap=6, color=color)
    for y, i, j in ((TOP, "1", "2"), (-TOP, "2", "1")):
        c.point((0, y), color="ink", r=2.6)
        pos = "above" if y > 0 else "below"
        c.label((0, y), f"p_{i} : \\ C_{i} , \\, C_{j}", pos=pos, gap=16)
    tone = {"1": "accent", "2": "ink"}
    for y, i, j in ROWS:
        c.segment((X1, y - 0.95), (X1, y + 0.95), color=tone[i], width=1.4)
        c.label((X1, y), f"L_{i}", pos="left", gap=6, color=tone[i])
        c.arrow((X1 + 0.7, y), (X2 - 1.2, y), color="muted", width=0.9)
        c.label(((X1 + X2 - 0.5) / 2, y), f"p_{i}", pos="above", gap=5)
        c.segment((X2 - 0.35, y - 0.35), (X2 + 0.75, y + 0.95), color="muted", width=1.8)
        c.segment((X2 - 0.35, y + 0.35), (X2 + 0.75, y - 0.95), color=tone[j], width=1.4)
        c.label((X2 + 0.75, y + 0.75), f"M_{i}", pos="right", gap=6)
        c.label((X2 + 0.75, y - 0.75), f"L_{j}", pos="right", gap=6, color=tone[j])
