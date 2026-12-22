"""C9, Chapter 2, fig:owfn-map. The implications of the chapter as a graph.

The nodes are the four assumptions: one-way functions, secure generators, pseudorandom functions and pseudorandom
permutations exist. One-way permutations stand outside. The program asserts that each of the four reaches each other
one, that this fails without the stated arrow from one-way functions to generators, and that no arrow of the chapter
leads back to one-way permutations.
"""

from mhb.figlib import FULL, figure, style, tint

STATED = ("owf", "prg")
PROVED = {("prg", "owf"), ("prg", "prf"), ("prf", "prg"), ("prf", "prp"), ("prp", "prf"), ("owp", "owf"),
          ("owp", "prg")}
FOUR = ("owf", "prg", "prf", "prp")


def reach(a, edges):
    seen, todo = {a}, [a]
    while todo:
        u = todo.pop()
        for p, q in edges:
            if p == u and q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


assert all(set(FOUR) <= reach(a, PROVED | {STATED}) for a in FOUR)
assert reach("owf", PROVED) == {"owf"}
assert all("owp" not in reach(a, PROVED | {STATED}) for a in FOUR)

NAME = {"owp": ("one-way", "permutation"), "owf": ("one-way", "function"), "prg": ("secure", "generator"),
        "prf": ("pseudorandom", "function"), "prp": ("pseudorandom", "permutation")}
AT = {"owf": (0, 0), "prg": (6.2, 0), "prf": (12.4, 0), "prp": (18.6, 0), "owp": (3.1, 4.6)}

ALT = ("Four boxes in a row: one-way function, secure generator, pseudorandom function, pseudorandom permutation. "
       "Arrows run between neighbours in both directions. The arrow from one-way function to secure generator is "
       "dashed, since it is stated without proof. A box for one-way permutation stands above, with arrows down to "
       "the first two boxes and none back.")


@figure("c9-owfn-map", size=(FULL, 1.9), aspect="auto", alt=ALT)
def graph(c):
    c.view(-2.1, 20.7, -1.3, 5.9)
    for k, (x, y) in AT.items():
        main = k in FOUR
        c.rounded_rect(x - 2.0, y - 1.1, x + 2.0, y + 1.1, 0.25, fill=tint("accent", 0.85) if main else "white",
                       color="accent" if main else "ink")
        c.text((x, y + 0.36), NAME[k][0], size="footnotesize")
        c.text((x, y - 0.36), NAME[k][1], size="footnotesize")
    for a, b in (("owf", "prg"), ("prg", "prf"), ("prf", "prp")):
        x0, x1 = AT[a][0] + 2.0, AT[b][0] - 2.0
        dash = "dashed" if (a, b) == STATED else "solid"
        assert (a, b) == STATED or (a, b) in PROVED
        c.arrow((x0, 0.5), (x1, 0.5), dash=dash)
        assert (b, a) in PROVED
        c.arrow((x1, -0.5), (x0, -0.5))
    c.arrow((2.3, 3.5), (0.8, 1.1))
    c.arrow((3.9, 3.5), (5.4, 1.1))
