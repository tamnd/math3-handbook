"""F6, Chapter 9, fig:abc-five. The five lemma, and the diagram chase that proves that the middle map is a monomorphism.

(a) Two exact rows of five objects and four commuting squares. If a_1 is an epimorphism, a_2 and a_4 are isomorphisms
and a_5 is a monomorphism, then a_3 is an isomorphism. (b) The chase for a_3 mono, from x in A_3 with a_3(x) = 0.
Step 1 is a_3(x) = 0. Step 2: a_4(f_3(x)) = g_3(a_3(x)) = 0, so f_3(x) = 0 as a_4 is mono. Step 3: x = f_2(y) by
exactness at A_3. Step 4: g_2(a_2(y)) = a_3(x) = 0, so a_2(y) = g_1(z') by exactness at B_2. Step 5: z' = a_1(z) as
a_1 is epi. Step 6: a_2(f_1(z)) = g_1(z') = a_2(y), so y = f_1(z) as a_2 is mono, and x = f_2(f_1(z)) = 0. The
program checks the lemma on all 73728 diagrams that meet the hypotheses when each object is Z/12 and each map is
multiplication by an element of Z/12.
"""

from itertools import product
from math import gcd

from mhb.figlib import FULL, figure

from _f6 import Diagram

N = 12
# im(m) = gcd(m, 12) Z/12 and ker(n) = (12 / gcd(n, 12)) Z/12, so m, n is exact when the gcds multiply to 12
rows = [r for r in product(range(N), repeat=4) if all(gcd(r[k], N) * gcd(r[k + 1], N) == N for k in range(3))]
assert len(rows) == 72
for r in rows:                                    # the test agrees with the sets im and ker
    for k in range(3):
        assert {r[k] * x % N for x in range(N)} == {x for x in range(N) if r[k + 1] * x % N == 0}
units = [u for u in range(N) if gcd(u, N) == 1]   # on Z/12: epi = mono = iso = multiplication by a unit
assert units == [1, 5, 7, 11]
met = 0
for f, g in product(rows, repeat=2):
    for a1, a2 in product(units, repeat=2):
        if (a2 * f[0] - g[0] * a1) % N:
            continue
        for a3 in range(N):
            if (a3 * f[1] - g[1] * a2) % N:
                continue
            for a4, a5 in product(units, repeat=2):
                if (a4 * f[2] - g[2] * a3) % N or (a5 * f[3] - g[3] * a4) % N:
                    continue
                met += 1
                assert a3 in units                # the five lemma
assert met == 73728

ALT = ("Left: two rows A_1 to A_5 and B_1 to B_5 with vertical arrows a_1 to a_5, marked epi, iso, iso, iso and mono, "
       "and the middle one marked iso with a question mark. Right: the elements z, y, x, f_3(x) on the top row and z', "
       "a_2(y), a_3(x), 0 on the bottom row, joined by arrows numbered 1 to 6 for the six steps of the chase.")


@figure("f6-abc-five", size=(FULL, 1.9), panels=2, alt=ALT)
def five(a, b):
    d = Diagram(a, size="footnotesize", label_size="scriptsize")
    for k in range(5):
        d.obj(f"A{k}", (1.0 * k, 1.0), f"A_{k + 1}")
        d.obj(f"B{k}", (1.0 * k, 0.0), f"B_{k + 1}")
        d.arr(f"A{k}", f"B{k}", f"a_{k + 1}", side="right", color="accent" if k == 2 else "ink")
    for k in range(4):
        d.arr(f"A{k}", f"A{k + 1}", f"f_{k + 1}")
        d.arr(f"B{k}", f"B{k + 1}", f"g_{k + 1}", side="right")
    for k, w in enumerate(("epi", "iso", "iso?", "iso", "mono")):
        a.text((1.0 * k, -0.45), w, size="scriptsize", color="accent" if k == 2 else "muted")
    a.caption = "the five lemma"
    e = Diagram(b, size="footnotesize", label_size="scriptsize")
    top = ("z", "y", "x", "f_3(x)")
    bot = ("z'", "a_2(y)", "a_3(x)", "0")
    for k in range(4):
        e.obj(f"T{k}", (1.25 * k, 1.0), top[k])
        e.obj(f"U{k}", (1.25 * k, 0.0), bot[k])
    e.arr("T2", "U2", "1", side="right", color="accent")
    e.arr("T2", "T3", "2", color="accent")
    e.arr("T3", "U3", "2", side="left", color="accent")
    e.arr("T2", "T1", "3", side="right", color="accent", dash="dashed")
    e.arr("T1", "U1", "4", side="right", color="accent")
    e.arr("U1", "U0", "4", side="left", color="accent", dash="dashed")
    e.arr("U0", "T0", "5", side="left", color="accent", dash="dashed")
    e.arr("T0", "T1", "6", color="accent")
    b.caption = "the chase for $a_3$ mono"
