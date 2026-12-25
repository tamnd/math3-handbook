"""A10, Chapter 13, fig:tdrf-summands. The three summands of the tilting module over the row 3 -> 2 -> 1.

The program finds the maps between the modules [i, j]: such a map is not 0 only if i <= i' <= j <= j'.
"""

from mhb.figlib import FULL, figure

T = {"P_1": (1, 1), "P_3": (1, 3), "S_3": (3, 3)}


def hom(m, n):
    return m[0] <= n[0] <= m[1] <= n[1]


MAPS = [(a, b) for a in T for b in T if a != b and hom(T[a], T[b])]
assert MAPS == [("P_1", "P_3"), ("P_3", "S_3")]                       # so the dimension of End(T) is 5

ALT = ("Three columns with the names P_1, P_3 and S_3, and three levels for the vertices 3, 2 and 1 from above. P_1 "
       "has one dot at level 1. P_3 has a dot at each level and arrows down between them, and its two lower dots are "
       "in a dashed frame with the name P_2. S_3 has one dot at level 3. A colored arrow goes from P_1 to P_3 at "
       "level 1, and one goes from P_3 to S_3 at level 3.")
AT = {"P_1": 0, "P_3": 3.6, "S_3": 7.2}
H = 0.85


@figure("a10-tdrf-summands", size=(0.8 * FULL, 1.85), alt=ALT)
def summands(c):
    c.rounded_rect(AT["P_3"] - 0.38, 0.62, AT["P_3"] + 0.38, 2 * H + 0.38, 0.25, color="muted", width=0.7,
                   dash="dashed")
    c.label((AT["P_3"] + 0.38, 1.5 * H), "P_2", pos="right", color="muted", size="small", gap=4)
    for v in (1, 2, 3):
        c.label((-1.6, v * H), str(v), pos="center", color="muted", size="small")
        c.segment((-1.3, v * H), (8.0, v * H), color="light", width=0.5)
    for name, x in AT.items():
        i, j = T[name]
        for v in range(i, j + 1):
            c.point((x, v * H), r=2.4)
            if v > i:
                c.arrow((x, v * H - 0.14), (x, (v - 1) * H + 0.14), width=1.0)
        c.label((x, 0.35), name, pos="below")
    for a, b in MAPS:
        v = T[a][1]
        c.arrow((AT[a] + 0.2, v * H), (AT[b] - 0.2, v * H), color="accent", width=1.2)
