"""D11, Chapter 11, fig:cons-de-bruijn. The de Bruijn graph for words of 3 bits, and the sequence it gives.

Left: the vertices are the four words of 2 bits. Each word of 3 bits is an arrow, from its first two bits to its
last two bits, so every vertex has two arrows out and two arrows in. Right: the cyclic sequence 00010111. Reading
three bits from each of the eight places, clockwise, gives the eight words of 3 bits once each (written outside).
The method: the program builds the graph, checks the degrees, walks an Eulerian circuit by Hierholzer's method as
examples/D11/debruijn does, and checks that the sequence is a rotation of the circuit's bits and that its windows
are all different.
"""

import math

from mhb.figlib import FULL, figure

K = 3
VERTS = ["00", "01", "10", "11"]
EDGES = [format(w, "03b") for w in range(8)]
assert all(sum(e[:2] == v for e in EDGES) == 2 and sum(e[1:] == v for e in EDGES) == 2 for v in VERTS)


def circuit():
    used = {v: 0 for v in VERTS}
    stack, out = [("00", "")], []
    while stack:
        v, b = stack[-1]
        if used[v] < 2:
            bit = str(used[v])
            used[v] += 1
            stack.append((v[1:] + bit, bit))
        else:
            stack.pop()
            if stack:
                out.append(b)
    return "".join(reversed(out))


C = circuit()
assert C == "01011100"
SEQ = "00010111"
assert SEQ in C + C
WINDOWS = [(SEQ + SEQ)[i:i + K] for i in range(8)]
assert sorted(WINDOWS) == EDGES

POS = {"00": (0.0, 0.0), "01": (1.6, 1.05), "10": (1.6, -1.05), "11": (3.2, 0.0)}
R = 0.26

ALT = ("Left: four circles labelled 00, 01, 10 and 11, joined by eight arrows, each labelled by a word of three bits; "
       "00 and 11 each have a loop. Right: the eight bits 0 0 0 1 0 1 1 1 placed clockwise around a circle, and "
       "outside each bit the word of three bits that starts there.")


def shrink(p, q, a=R + 0.04, b=R + 0.04):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    return (p[0] + a * dx / d, p[1] + a * dy / d), (q[0] - b * dx / d, q[1] - b * dy / d)


@figure("d11-cons-de-bruijn", size=(FULL, 2.4), panels=2, alt=ALT, ratios=(1.25, 1.0), share=False)
def debruijn(left, right):
    for v, p in POS.items():
        left.circle(p, R, color="ink", width=0.7)
        left.label(p, rf"\mathtt{{{v}}}", pos="center", size="footnotesize")
    straight = {"001": ("00", "01", "above left"), "100": ("10", "00", "below left"),
                "011": ("01", "11", "above right"), "110": ("11", "10", "below right")}
    for e, (u, v, where) in straight.items():
        p, q = shrink(POS[u], POS[v])
        left.arrow(p, q, width=0.6)
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        left.label(m, rf"\mathtt{{{e}}}", pos=where, size="scriptsize")
    for e, (u, v, dx, where) in {"010": ("01", "10", -0.32, "left"), "101": ("10", "01", 0.32, "right")}.items():
        p, q = POS[u], POS[v]
        sgn = 1 if q[1] > p[1] else -1
        mid = (p[0] + dx, 0.0)
        left.path([(p[0] + dx * 0.4, p[1] + sgn * (R + 0.02)), mid, (q[0] + dx * 0.4, q[1] - sgn * (R + 0.06))], width=0.6,
                  arrow="->", smooth=True)
        left.label(mid, rf"\mathtt{{{e}}}", pos=where, size="scriptsize")
    for v, cx, a0, a1, where in (("00", -0.5, 35, 325, "left"), ("11", 3.7, 215, 505, "right")):
        left.arc((cx, 0.0), 0.3, a0, a1, width=0.6, arrow="->")
        e = "000" if v == "00" else "111"
        left.label((cx + (-0.3 if v == "00" else 0.3), 0.0), rf"\mathtt{{{e}}}", pos=where, size="scriptsize")
    right.circle((0, 0), 1.0, color="light", width=0.6)
    for i, b in enumerate(SEQ):
        t = math.radians(90 - 45 * i)
        right.point((math.cos(t), math.sin(t)), r=1.6)
        right.label((0.72 * math.cos(t), 0.72 * math.sin(t)), rf"\mathtt{{{b}}}", pos="center", size="footnotesize")
        right.label((1.42 * math.cos(t), 1.42 * math.sin(t)), rf"\mathtt{{{WINDOWS[i]}}}", pos="center",
                    size="scriptsize", color="muted")
    right.arc((0, 0), 0.4, 100, 160, width=0.5, arrow="<-", color="muted")
