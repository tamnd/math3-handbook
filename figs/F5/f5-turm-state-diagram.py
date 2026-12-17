"""F5, Chapter 2, fig:turm-state-diagram. The state diagram of the machine Pal that decides the palindromes.

A circle for each state and an arrow for each transition, labelled a/b,D: read a, write b, move D. The machine erases
the first symbol and remembers it in r0 or r1, walks to the last symbol, and compares in t0 or t1; on a match it
erases that symbol too and walks back in b, and on a mismatch it erases the rest in x and writes 0. When the word runs
out it writes 1, and f moves the head onto the answer. The program checks that the arrows drawn are the transitions
of the machine PAL of f5kit, and that the machine answers correctly on every word of length at most 8.
"""

import math
from itertools import product

from f5kit import PAL, tm_output, tm_run

from mhb.figlib import FULL, figure, tint

for n in range(9):
    for w in product("01", repeat=n):
        w = "".join(w)
        want = "1" if w == w[::-1] else "0"
        assert tm_output(tm_run(PAL, "q0", w)[-1]) == (want, True), w

POS = {"q0": (0, 0), "r0": (1.4, 1.0), "t0": (3.2, 1.0), "r1": (1.4, -1.0), "t1": (3.2, -1.0), "b": (2.3, 0),
       "x": (4.6, 0), "f": (5.9, 0), "h": (7.0, 0)}
RAD = 0.2


def sym(a):
    return r"\sqcup" if a == "_" else a


def lab(*keys):
    """The label of the transitions with the given (state, symbol) keys, which go to the same state."""
    parts = []
    for k in keys:
        b, d, _ = PAL[k]
        parts.append(rf"{sym(k[1])}/{sym(b)},{'L' if d < 0 else 'R'}")
    return r",\ ".join(parts) if len(parts) == 1 else r"\;\ ".join(parts)


DRAWN = set()

ALT = ("A state diagram with nine circles. q0 on the left has arrows to r0 above (0/blank,R) and r1 below "
       "(1/blank,R), and a long arrow over the top to f (blank/1,L). r0 and r1 loop on 0 and 1 moving right and go "
       "on a blank to t0 and t1. t0 on 0 and t1 on 1 erase and go to b in the middle, which loops left and returns to "
       "q0 on a blank. t0 on 1 and t1 on 0 go to x, which erases leftwards and writes 0 on a blank, going to f. t0 "
       "and t1 on a blank write 1 and go to f. f moves right into the halting state h.")


@figure("f5-turm-state-diagram", size=(FULL, 2.6), alt=ALT)
def diagram(c):
    def node(q):
        p = POS[q]
        c.circle(p, RAD, color="accent" if q in ("q0", "h") else "ink", width=0.6,
                 fill=tint("accent", 0.85) if q == "h" else "white")
        if q == "h":
            c.circle(p, RAD - 0.04, color="accent", width=0.4)
        c.label(p, q[0] + ("_" + q[1] if len(q) == 2 else ""), pos="center", size="small")

    def edge(p, q, keys, pos="auto", at=0.5, bend=None):
        for k in keys:
            DRAWN.add(k)
            assert PAL[k][2] == q, k
        a, b = POS[p], POS[q]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy)
        s = (a[0] + RAD * dx / d, a[1] + RAD * dy / d)
        e = (b[0] - RAD * dx / d, b[1] - RAD * dy / d)
        c.path([s, e], arrow="->", color="ink", width=0.5)
        c.label((s[0] + at * (e[0] - s[0]), s[1] + at * (e[1] - s[1])), lab(*keys), pos=pos, size="scriptsize")

    def loop(q, keys, up=True, side=None):
        for k in keys:
            DRAWN.add(k)
            assert PAL[k][2] == q, k
        x, y = POS[q]
        sg = 1 if up else -1
        cy = y + sg * (RAD + 0.12)
        c.arc((x, cy), 0.14, -40 if up else 140, 220 if up else 400, color="ink", width=0.5)
        c.label((x, cy + sg * 0.16), lab(*keys), pos=side or ("above" if up else "below"), size="scriptsize")

    for q in POS:
        node(q)
    edge("q0", "r0", [("q0", "0")], pos="above left")
    edge("q0", "r1", [("q0", "1")], pos="below left")
    loop("r0", [("r0", "0"), ("r0", "1")])
    loop("r1", [("r1", "0"), ("r1", "1")], up=False)
    edge("r0", "t0", [("r0", "_")], pos="above")
    edge("r1", "t1", [("r1", "_")], pos="below")
    edge("t0", "b", [("t0", "0")], pos="left", at=0.45)
    edge("t1", "b", [("t1", "1")], pos="right", at=0.3)
    edge("t0", "x", [("t0", "1")], pos="below left", at=0.55)
    edge("t1", "x", [("t1", "0")], pos="below right", at=0.5)
    loop("b", [("b", "0"), ("b", "1")], up=False, side="below left")
    edge("b", "q0", [("b", "_")], pos="above")
    loop("x", [("x", "0"), ("x", "1")])
    edge("x", "f", [("x", "_")], pos="above")
    edge("f", "h", [("f", "_")], pos="above")
    # q0, t0 and t1 on a blank write 1 and go to f: one arrow over the top and one under the bottom.
    for k in (("q0", "_"), ("t0", "_"), ("t1", "_")):
        DRAWN.add(k)
        assert PAL[k][2] == "f"
    top, bot = 1.75, -1.75
    q0, t0, t1, f = POS["q0"], POS["t0"], POS["t1"], POS["f"]
    c.path([(q0[0], q0[1] + RAD), (q0[0], top), (f[0], top), (f[0], f[1] + RAD)], arrow="->", width=0.5)
    c.path([(t0[0] + 0.1, t0[1] + RAD - 0.03), (t0[0] + 0.1, top)], width=0.5)
    c.label(((q0[0] + f[0]) / 2, top), lab(("q0", "_")) + r"\quad\text{(and } t_0 \text{ on } \sqcup)",
            pos="above", size="scriptsize")
    c.path([(t1[0], t1[1] - RAD), (t1[0], bot), (f[0], bot), (f[0], f[1] - RAD)], arrow="->", width=0.5)
    c.label(((t1[0] + f[0]) / 2, bot), lab(("t1", "_")), pos="below", size="scriptsize")
    assert DRAWN == set(PAL), set(PAL) - DRAWN
