"""D12, Chapter 7, fig:grd-huffman. The Huffman tree of the word abracadabra.

The letter counts are a 5, b 2, r 2, c 1, d 1. The program runs alg:grd-huffman with ties broken by the order in
which the trees were made, draws the tree with each node's weight, labels each edge 0 (left) or 1 (right), and
writes each leaf's letter and code word, and the number of the merge above each inner node. It checks that the code is prefix free, that its cost is 23 bits, against
33 for a fixed 3-bit code, and that no lengths that satisfy the Kraft inequality cost less.
"""

import heapq
import math
from itertools import product

from mhb.figlib import FULL, figure, style, tint

F = {"a": 5, "b": 2, "r": 2, "c": 1, "d": 1}

heap, made, MERGE = [], 0, {}
for ch, w in F.items():
    heapq.heappush(heap, (w, made, ch))
    made += 1
while len(heap) > 1:
    w1, _, t1 = heapq.heappop(heap)
    w2, _, t2 = heapq.heappop(heap)
    t = (t1, t2)
    MERGE[id(t)] = len(MERGE) + 1
    heapq.heappush(heap, (w1 + w2, made, t))
    made += 1
ROOT = heap[0][2]
assert sorted(MERGE.values()) == [1, 2, 3, 4]

CODE = {}


def walk(t, word):
    if isinstance(t, str):
        CODE[t] = word
    else:
        walk(t[0], word + "0")
        walk(t[1], word + "1")


walk(ROOT, "")
COST = sum(F[ch] * len(w) for ch, w in CODE.items())
assert COST == 23 and 3 * sum(F.values()) == 33
assert not any(u != v and v.startswith(u) for u in CODE.values() for v in CODE.values())
best = min(sum(F[ch] * l for ch, l in zip(F, ls)) for ls in product(range(1, 6), repeat=5)
           if sum(2.0 ** -l for l in ls) <= 1)
assert best == 23

ALT = ("A binary tree with root weight 11. Each node shows its weight, the left edges are labelled 0 and the right "
       "edges 1. The inner nodes are marked merge 1 for the weight 2, merge 2 for the weight 4, merge 3 for the "
       "weight 6 and merge 4 for the root. The leaves show the letters with their counts and code words: " +
       ", ".join(f"{ch} {F[ch]} with {CODE[ch]}" for ch in sorted(CODE, key=lambda k: CODE[k])) + ".")


def weight(t):
    return F[t] if isinstance(t, str) else weight(t[0]) + weight(t[1])


def leaves(t):
    return [t] if isinstance(t, str) else leaves(t[0]) + leaves(t[1])


ORDER = leaves(ROOT)


def place(t, depth, out):
    if isinstance(t, str):
        x = ORDER.index(t) * 1.4
    else:
        x = (place(t[0], depth + 1, out) + place(t[1], depth + 1, out)) / 2
    out.append((t, x, -depth * 0.8))
    return x


@figure("d12-grd-huffman", size=(FULL, 2.4), alt=ALT)
def huffman(c):
    pos = []
    place(ROOT, 0, pos)
    at = {id(t): (x, y) for t, x, y in pos}
    for t, x, y in pos:
        if not isinstance(t, str):
            for bit, child in enumerate(t):
                cx, cy = at[id(child)]
                c.segment((x, y), (cx, cy), color="ink", width=style.VECTOR)
                # the bit goes square to its edge, on the upper (outer) side
                nx, ny = (cy - y, x - cx) if bit == 0 else (y - cy, cx - x)
                c.label(((x + cx) / 2, (y + cy) / 2), str(bit), pos=round(math.degrees(math.atan2(ny, nx))),
                        gap=3.0, size="scriptsize", color="muted")
    for t, x, y in pos:
        leaf = isinstance(t, str)
        c.circle((x, y), 0.22, color="accent" if leaf else "ink", width=style.CTRL,
                 fill=tint("accent", 0.8) if leaf else "white")
        c.label((x, y), str(weight(t)), pos="center", size="footnotesize")
        if not leaf:
            c.text((x, y + 0.24), f"merge {MERGE[id(t)]}", pos="above", size="scriptsize", color="muted")
        if leaf:
            c.text((x, y - 0.3), f"{t}: {CODE[t]}", pos="below", size="footnotesize")
