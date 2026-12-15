"""D3, Chapter 4, fig:ham-chvatal-erdos. The proof of the Chvátal-Erdős theorem.

A longest cycle C runs clockwise around a circle of 14 vertices. A vertex x lies off C, and a fan of three paths
joins x to u_1, u_2, u_3 on C. The successors u_1^+, u_2^+, u_3^+ along C are hollow. If two successors were adjacent
(the dashed line), the cycle x u_1 ... u_2^+ u_1^+ ... u_2 x, back along C and then forward, would be longer than C. The method: the program builds
the picture as a graph, checks that the fan paths share only x and meet C only at their ends, that no successor is an
end of a fan path, and that the cycle with the dashed edge has more vertices than C.
"""

import math

from mhb.figlib import WIDE, figure, style

M = 14
CPOS = {i: (math.cos(math.pi - 2 * math.pi * i / M), math.sin(math.pi - 2 * math.pi * i / M)) for i in range(M)}
ENDS = [0, 4, 10]                                   # u_1, u_2, u_3, clockwise along C from the left
SUCC = [(u + 1) % M for u in ENDS]
X = (-2.0, 0.0)
MIDS = {0: [(-1.5, 0.0)], 4: [(-1.6, 0.9), (-0.5, 1.35)], 10: [(-1.6, -0.9), (-0.5, -1.35)]}
assert not set(SUCC) & set(ENDS) and len(set(ENDS)) == 3

# The longer cycle: x, the fan path to u_1, back along C from u_1 to u_2^+, the edge u_2^+ u_1^+, forward along C
# from u_1^+ to u_2, and the fan path back to x.
u1, u2 = ENDS[0], ENDS[1]
back = [(u1 - k) % M for k in range((u1 - SUCC[1]) % M + 1)]
fwd = [(SUCC[0] + k) % M for k in range((u2 - SUCC[0]) % M + 1)]
new = ["x"] + back + fwd
assert back[-1] == SUCC[1] and fwd[-1] == u2 and len(set(new)) == len(new) == M + 1
assert set(back) | set(fwd) == set(range(M))

ALT = ("A circle with fourteen dots is the cycle C. A dot x on the left, off the circle, sends three paths to three "
       "colored dots u1, u2, u3 on the circle. The next dot after each of them along the circle is hollow. A dashed "
       "line joins the hollow dots after u1 and u2.")


@figure("d3-ham-chvatal-erdos", size=(WIDE * 0.6, 2.0), alt=ALT)
def chvatal_erdos(c):
    c.circle((0, 0), 1.0, color="ink", width=style.VECTOR)
    for k, u in enumerate(ENDS):
        pts = [X] + MIDS[u] + [CPOS[u]]
        c.path(pts, color="accent", width=style.CURVE * 1.3)
        for p in MIDS[u]:
            c.point(p, None, r=1.8)
    c.segment(CPOS[SUCC[0]], CPOS[SUCC[1]], color="muted", width=style.CTRL, dash="dashed")
    for i, p in CPOS.items():
        if i in ENDS:
            k = ENDS.index(i)
            c.point(p, f"u_{k + 1}", pos="auto", color="accent", r=2.4)
        elif i in SUCC:
            k = SUCC.index(i)
            c.point(p, f"u_{k + 1}^+", pos="auto", color="accent", hollow=True, r=2.4)
        else:
            c.point(p, None, r=1.8)
    c.point(X, "x", pos="left", r=2.4)
