"""F8, Chapter 2, fig:cpct-steps. The four steps of a proof by compactness, with the coloring of a graph inside.

The program checks the sentences of the second box on a small case: for the cycle with 5 vertices and k = 3 the
models of the sentences are exactly the 3-colorings, and there are 30 of them.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

CYCLE = [(i, (i + 1) % 5) for i in range(5)]


def sentences_true(sets):
    return all(any(v in s for s in sets) for v in range(5)) and not any(v in s and w in s for s in sets
                                                                       for v, w in CYCLE)


COLORINGS = [col for col in product(range(3), repeat=5) if all(col[v] != col[w] for v, w in CYCLE)]
MODELS = [col for col in product(range(3), repeat=5)
          if sentences_true([{v for v in range(5) if col[v] == i} for i in range(3)])]
assert COLORINGS == MODELS and len(COLORINGS) == 30

ALT = ("Four boxes, one below the other, joined by arrows. 1, new symbols: a constant for each vertex and a predicate "
       "for each color. 2, sentences: each vertex has a color, and the ends of an edge do not share one. 3, a finite "
       "part: only finitely many vertices, the set W. 4, a model of it: a coloring of the finite graph on W.")
ROWS = [
    ("1", "new symbols", r"c_v \ (v \in V), \quad P_1, \dots, P_k"),
    ("2", "sentences", r"P_1(c_v) \vee \dots \vee P_k(c_v), \quad \neg (P_i(c_v) \wedge P_i(c_w))"),
    ("3", "a finite part", r"\text{only } c_v \text{ with } v \in W, \quad W \subseteq V \text{ finite}"),
    ("4", "a model of it", r"\text{a } k\text{-coloring of the finite graph on } W"),
]


@figure("f8-cpct-steps", size=(FULL * 0.95, 2.4), alt=ALT)
def steps(c):
    w, h, dy = 10.0, 0.8, 1.2
    for n, (number, title, body) in enumerate(ROWS):
        y = -dy * n
        c.rounded_rect(0, y - h, w, y, 0.12, color="ink", width=0.8, fill=tint("accent", 0.94 - 0.05 * n))
        c.label((0.15, y - h / 2), number, pos="right", size="small", gap=2, color="accent")
        c.text((0.6, y - h / 2), title, pos="right", size="small", gap=2)
        c.label((3.2, y - h / 2), body, pos="right", size="small", gap=2)
        if n < 3:
            c.arrow((w / 2, y - h), (w / 2, y - dy), color="accent", width=0.9)
