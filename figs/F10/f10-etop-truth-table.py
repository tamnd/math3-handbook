"""F10, Chapter 5, fig:etop-truth-table. Implication on the five sieves on E in the topos of graphs.

The category has the objects V and E and the arrows 1_V, 1_E and s, t: V -> E. The arrows into E are 1_E, s and t,
and a sieve on E is a set of them that holds s and t when it holds 1_E. The program computes S => T as the sieve of
the arrows f into E such that f g in S gives f g in T for each g, checks the table of the chapter, and checks that
R <= (S => T) holds exactly when R and S meet below T, for all 125 triples.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

INTO_E = ["1", "s", "t"]
INTO_DOM = {"1": ["1", "s", "t"], "s": ["1"], "t": ["1"]}   # arrows g into the domain of f


def comp(f, g):
    return f if g == "1" else g if f == "1" else None


SIEVES = {"1": frozenset(INTO_E), "st": frozenset("st"), "s": frozenset("s"), "t": frozenset("t"),
          "0": frozenset()}
NAMES = {v: k for k, v in SIEVES.items()}
for S in SIEVES.values():
    assert all(comp(f, g) in S for f in S for g in INTO_DOM[f])
assert len({frozenset(s) for n in range(4) for s in product(INTO_E, repeat=n)
            if all(comp(f, g) in s for f in s for g in INTO_DOM[f])}) == 5


def implies(S, T):
    return frozenset(f for f in INTO_E if all(comp(f, g) not in S or comp(f, g) in T for g in INTO_DOM[f]))


ORDER = ["1", "st", "s", "t", "0"]
TABLE = [[NAMES[implies(SIEVES[a], SIEVES[b])] for b in ORDER] for a in ORDER]
assert TABLE == [["1", "st", "s", "t", "0"], ["1", "1", "s", "t", "0"], ["1", "1", "1", "t", "t"],
                 ["1", "1", "s", "1", "s"], ["1", "1", "1", "1", "1"]]
for R, S, T in product(SIEVES.values(), repeat=3):
    assert (R <= implies(S, T)) == ((R & S) <= T)

HASSE = {"0": (1.0, 0.0), "s": (0.3, 1.0), "t": (1.7, 1.0), "st": (1.0, 2.0), "1": (1.0, 3.0)}
COVERS = [("0", "s"), ("0", "t"), ("s", "st"), ("t", "st"), ("st", "1")]
assert all(SIEVES[a] < SIEVES[b] for a, b in COVERS)

ALT = ("Two panels. In the first, a diagram of the five sieves ordered by inclusion: 0 at the bottom, s and t side "
       "by side above it, st above them and 1 at the top. In the second, a five by five table of S implies T, with "
       "rows and columns labeled 1, st, s, t, 0. Each cell holds a sieve name and is shaded darker for larger "
       "sieves. The last row is all 1, and the diagonal is all 1.")


def tex(n):
    return "st" if n == "st" else n


@figure("f10-etop-truth-table", size=(FULL * 0.95, 2.2), panels=2, share=False, ratios=(0.6, 1.4), alt=ALT)
def table(a, b):
    a.view(-0.2, 2.2, -0.4, 3.4)
    for u, v in COVERS:
        a.segment(HASSE[u], HASSE[v], color="muted", width=0.6)
    for n, p in HASSE.items():
        a.label(p, tex(n), pos="center", halo=True)
    a.caption = "the sieves on $E$"
    b.view(-1.0, 5.2, -0.3, 5.8)
    for i, row in enumerate(ORDER):
        b.label((-0.5, 4.5 - i), tex(row), pos="center", size="footnotesize")
        b.label((0.5 + i, 5.5), tex(row), pos="center", size="footnotesize")
        for j, col in enumerate(ORDER):
            val = TABLE[i][j]
            k = len(SIEVES[val])
            x0, y0 = j, 4 - i
            b.path([(x0, y0), (x0 + 1, y0), (x0 + 1, y0 + 1), (x0, y0 + 1)], closed=True, color="muted",
                   width=0.4, fill=tint("accent", 0.92 - 0.2 * k))
            b.label((x0 + 0.5, y0 + 0.5), tex(val), pos="center", size="footnotesize")
    b.label((-0.5, 5.5), "\\Rightarrow", pos="center", size="footnotesize")
    b.caption = "$S \\Rightarrow T$, row $S$, column $T$"
