"""D15, Chapter 9, fig:mcmc-c5. The two closed classes of the colouring chain on C_5 with 3 colours.

The program lists the proper 3-colourings of C_5 as words in a, b, c and checks that there are 30 of them. It joins
two colourings when one step of the rule of the section moves between them, and checks that each colouring has
exactly two neighbours, that the graph has two components of 15 colourings, each a cycle, and that the winding
number is 1 on the component of ababc and -1 on the other (ex:mcmc-c5-classes). It checks that ababc and abcbc
are neighbours (ex:mcmc-c5) and that acbac is in the other component.
"""

import itertools
import math

from mhb.figlib import FULL, figure, style

N = 5
WORDS = ["".join(w) for w in itertools.product("abc", repeat=N)
         if all(w[i] != w[(i + 1) % N] for i in range(N))]
assert len(WORDS) == 30


def winding(w):
    s = 0
    for i in range(N):
        d = (ord(w[(i + 1) % N]) - ord(w[i])) % 3
        s += 1 if d == 1 else -1
    assert s in (3, -3)
    return s // 3


def moves(w):
    """The colourings that one step of the rule reaches from w, other than w."""
    out = []
    for v in range(N):
        left, right = w[(v - 1) % N], w[(v + 1) % N]
        for col in "abc":
            if col not in (left, right) and col != w[v]:
                out.append(w[:v] + col + w[v + 1:])
    return out


NB = {w: moves(w) for w in WORDS}
assert all(len(NB[w]) == 2 for w in WORDS)
assert all(w in NB[u] for w in WORDS for u in NB[w])


def ring(start):
    """The colourings of the class of start, in the order of the cycle."""
    order, prev, cur = [start], None, start
    while True:
        nxt = [u for u in NB[cur] if u != prev][0]
        if nxt == start:
            return order
        order.append(nxt)
        prev, cur = cur, nxt


PLUS = ring("ababc")
if PLUS[1] != "abcbc":
    PLUS = [PLUS[0]] + PLUS[1:][::-1]
MINUS = ring("acbac")
assert len(PLUS) == 15 and len(MINUS) == 15 and not set(PLUS) & set(MINUS)
assert all(winding(w) == 1 for w in PLUS) and all(winding(w) == -1 for w in MINUS)
assert PLUS[1] == "abcbc" and "abcbc" in NB["ababc"]

ALT = ("Two rings of 15 points each. Each point carries a word of five letters in a, b and c, a proper colouring of "
       "the cycle with five vertices. Neighbouring points on a ring are joined by a line, since one step of the rule "
       "moves between them. The left ring holds the colourings with the winding number 1 and starts at ababc at "
       "the top. The line from ababc to its neighbour abcbc is drawn thicker and in colour. The right ring holds the "
       "colourings with the winding number -1, and no line joins the two rings.")


def panel(c, words, title, mark):
    k = len(words)
    pos = [(math.cos(math.pi / 2 - 2 * math.pi * i / k), math.sin(math.pi / 2 - 2 * math.pi * i / k))
           for i in range(k)]
    for i in range(k):
        j = (i + 1) % k
        hot = mark and {words[i], words[j]} == {"ababc", "abcbc"}
        c.segment(pos[i], pos[j], color="series1" if hot else "muted",
                  width=style.CURVE if hot else style.CTRL)
    for i, p in enumerate(pos):
        ang = 90 - 360 * i / k
        hot = mark and words[i] in ("ababc", "abcbc")
        c.point(p, r=2.0, color="series1" if hot else "ink")
        c.text(p, words[i], pos=ang, size="footnotesize", gap=4.0)
    c.label((0.0, -1.55), title, pos="center", size="footnotesize")


@figure("d15-mcmc-c5", size=(0.9 * FULL, 2.9), panels=2, alt=ALT)
def draw(a, b):
    panel(a, PLUS, r"\text{winding number } 1", True)
    panel(b, MINUS, r"\text{winding number } {-1}", False)
